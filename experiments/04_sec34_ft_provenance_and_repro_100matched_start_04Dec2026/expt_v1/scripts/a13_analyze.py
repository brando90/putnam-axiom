#!/usr/bin/env python3
"""A13 (+A14 d) analysis: wide LR grid + knob arms. Reads only files on disk. Two-level paired bootstrap (10,000 draws, seed 0):
each draw resamples the 100 problem slots (shared by fine-tuned and base, and by originals and variations) and, independently per model, the eval seeds.
Originals and variations are reported in separate tables, every cell 'X% → Y% (Δ +Z pts [lo, hi])'."""
import glob, gzip, json, math, os, sys, warnings
import numpy as np
warnings.filterwarnings("ignore")
W = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026"
X = W + "/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
sys.path.insert(0, X + "/scripts")
from leak import LEAK_PSHA, LEAK_ID
EV, SE, PR, A10D, OUTD = X + "/results/a13_eval", X + "/results/snap_eval_04Dec2026", X + "/results/a13_probe", X + "/results/a10", X + "/results/a13"
NB = 10000
rng = np.random.default_rng(0)
SUM = json.load(open(OUTD + "/a13_points_summary.json"))["arms"]
GRID = ["lr1e-6", "lr3e-6", "lr1e-5", "lr3e-5", "lr1e-4", "lr3e-4", "lr1e-3"]
KNOB = ["lr1e-3-b8w50", "lr1e-3-b32w0", "lr1e-3-b8w0"]
LAB = {"lr1e-6": "LR 1e-6", "lr3e-6": "LR 3e-6", "lr1e-5": "LR 1e-5", "lr3e-5": "LR 3e-5", "lr1e-4": "LR 1e-4", "lr3e-4": "LR 3e-4", "lr1e-3": "LR 1e-3 (batch 32, warmup 50)",
       "lr1e-3-b8w50": "LR 1e-3, batch 8, warmup 50", "lr1e-3-b32w0": "LR 1e-3, batch 32, warmup 0", "lr1e-3-b8w0": "LR 1e-3, batch 8, warmup 0"}

# ---------- loaders ----------
def tt_rows(d, cell, sets):
    O, V, rows = {}, {}, []
    for k in sets:
        fs = sorted(glob.glob(f"{d}/{cell}T-v{k}_seed*.jsonl")) if d == EV else sorted(glob.glob(f"{d}/A11T-base7B-v{k}_seed*.jsonl"))
        for f in fs:
            for l in open(f):
                r = json.loads(l); rows.append(r)
                if r["split"] == "original":
                    if k == 1: O.setdefault(r["seed"], {})[r["id"]] = r["exact_match"]
                else:
                    V.setdefault(r["seed"], {}).setdefault(r["id"], {})[k] = (np.nan if (k, r["id"]) in LEAK_ID else r["exact_match"], r["exact_match"])
    return O, V, rows

def tt_mats(d, cell, sets, need):
    O, V, rows = tt_rows(d, cell, sets)
    seeds = sorted(set(O) & set(V))
    if len(seeds) < 5 or not rows: return None
    nsets = len({k for s in V for i in V[s] for k in V[s][i]})
    if nsets < len(sets): return None
    ids = sorted(O[seeds[0]])
    MO = np.array([[O[s].get(i, np.nan) for i in ids] for s in seeds], float)
    MV = np.array([[np.nanmean([x[1] for x in V[s].get(i, {}).values()] or [np.nan]) for i in ids] for s in seeds], float)
    MX = np.array([[np.nanmean([x[0] for x in V[s].get(i, {}).values()] or [np.nan]) for i in ids] for s in seeds], float)
    return dict(ids=ids, O=MO, V=MV, X=MX, cap=100 * np.mean([r["finish_reason"] == "length" for r in rows]), med=float(np.median([r["n_tokens"] for r in rows])), ns=len(seeds))

def a10_mats(path, need_sets=5):
    if not os.path.exists(path): return None
    try: rows = [json.loads(l) for l in gzip.open(path, "rt")]
    except Exception: return None
    seeds = sorted({r["seed"] for r in rows})
    o, v, x = {}, {}, {}
    vs = set()
    for r in rows:
        s, i = r["seed"], r["doc_id"]
        if r["split"] == "org": o.setdefault(s, {})[i] = r["em"]
        else:
            vs.add(r["vset"]); v.setdefault(s, {}).setdefault(i, []).append(r["em"])
            x.setdefault(s, {}).setdefault(i, []).append(np.nan if (r["vset"], r["psha"]) in LEAK_PSHA else r["em"])
    if len(vs) < need_sets or len(seeds) < 3: return None
    MO = np.array([[o[s].get(i, np.nan) for i in range(100)] for s in seeds], float)
    MV = np.array([[np.nanmean(v[s].get(i, [np.nan])) for i in range(100)] for s in seeds], float)
    MX = np.array([[np.nanmean(x[s].get(i, [np.nan])) for i in range(100)] for s in seeds], float)
    return dict(O=MO, V=MV, X=MX, cap=100 * np.mean([r["finish"] == "length" for r in rows]), med=float(np.median([r.get("ntok") or 0 for r in rows])), ns=len(seeds))

def joint(FT, BS):
    """O gain, V gain (all items), V gain (leak-excluded), gap, gap leak-excluded, each (point, lo, hi) in pts."""
    keep = np.isfinite(FT["O"]).any(0) & np.isfinite(BS["O"]).any(0) & np.isfinite(FT["V"]).any(0) & np.isfinite(BS["V"]).any(0)
    A = {k: FT[k][:, keep] for k in "OVX"}; B = {k: BS[k][:, keep] for k in "OVX"}
    n = keep.sum(); nf, nb = A["O"].shape[0], B["O"].shape[0]
    pt = {k: np.nanmean(A[k]) - np.nanmean(B[k]) for k in "OVX"}
    st = {k: np.empty(NB) for k in "OVX"}
    for t in range(NB):
        sl = rng.integers(0, n, n); sa = rng.integers(0, nf, nf); sb = rng.integers(0, nb, nb)
        for k in "OVX": st[k][t] = np.nanmean(A[k][np.ix_(sa, sl)]) - np.nanmean(B[k][np.ix_(sb, sl)])
    q = lambda a, b=None: (np.percentile(a if b is None else a - b, 2.5) * 100, np.percentile(a if b is None else a - b, 97.5) * 100)
    out = {"O": (pt["O"] * 100,) + q(st["O"]), "V": (pt["V"] * 100,) + q(st["V"]), "X": (pt["X"] * 100,) + q(st["X"]),
           "gap": ((pt["O"] - pt["V"]) * 100,) + q(st["O"], st["V"]), "gapX": ((pt["O"] - pt["X"]) * 100,) + q(st["O"], st["X"])}
    out["pct"] = dict(Ob=np.nanmean(B["O"]) * 100, Of=np.nanmean(A["O"]) * 100, Vb=np.nanmean(B["V"]) * 100, Vf=np.nanmean(A["V"]) * 100, Xb=np.nanmean(B["X"]) * 100, Xf=np.nanmean(A["X"]) * 100)
    return out

def cell(b, f, g): return f"{b:.1f}% → {f:.1f}% (Δ {g[0]:+.1f} pts [{g[1]:+.1f}, {g[2]:+.1f}])"
def gcell(g): return f"{g[0]:+.1f} pts [{g[1]:+.1f}, {g[2]:+.1f}]"

def probe(path):
    if not os.path.exists(path): return None
    r = {}
    for l in open(path):
        d = json.loads(l); r[d["id"]] = d["exact_match"]
    return r
PB = probe(X + "/results/a09_probe/A09-base_probe.jsonl")
def probe_diff(cellname):
    f = probe(f"{PR}/{cellname}_probe.jsonl")
    if f is None or PB is None: return None
    ids = sorted(set(f) & set(PB)); a = np.array([f[i] for i in ids], float); b = np.array([PB[i] for i in ids], float)
    d = a - b; s = d[rng.integers(0, len(d), (NB, len(d)))].mean(1)
    n10 = int(((a == 1) & (b == 0)).sum()); n01 = int(((a == 0) & (b == 1)).sum()); m = n10 + n01
    p = 1.0 if m == 0 else min(1.0, 2 * sum(math.comb(m, j) for j in range(0, min(n10, n01) + 1)) / 2 ** m)
    return dict(b=b.mean() * 100, f=a.mean() * 100, d=d.mean() * 100, lo=np.percentile(s, 2.5) * 100, hi=np.percentile(s, 97.5) * 100, n10=n10, n01=n01, p=p, n=len(ids))

# ---------- arm info ----------
def arm_info(arm):
    sd = json.load(open(f"{W}/runs/train_A13_{arm}/stop_decision.json")); em = sd["epoch_means"]; dec = sd["decision"]
    vc = json.load(open(f"{W}/runs/train_A13_{arm}/val_curve_fixed.json"))["epoch_eval_loss"]
    s = SUM[arm]
    return dict(conv=dec["converged_epoch"], reason=dec["reason"], train_conv=em[dec["converged_epoch"] - 1] if len(em) >= dec["converged_epoch"] else em[-1], vmin=s["val_min"], vopt=s["valopt_saved"], vfin=s["val_final"], diverged=s["diverged"], vc=vc, em=em)

# ---------- score every point ----------
def conv_epoch(arm):
    for k, (ck, t) in SUM[arm]["points"].items():
        if any(x in t for x in ("conv", "cap", "div")): return int(k)
def valopt_epoch(arm):
    for k, (ck, t) in SUM[arm]["points"].items():
        if "valopt" in t: return int(k)
R = {}   # (arm, k) -> dict
BASE_TT = {}
def base_tt(sets):
    key = tuple(sets)
    if key not in BASE_TT: BASE_TT[key] = tt_mats(SE, "A11T-base7B", sets, True)
    return BASE_TT[key]
BP = a10_mats(A10D + "/base7B-rs__P.jsonl.gz"); BH = a10_mats(A10D + "/base7B__Hpre.jsonl.gz")
for arm in GRID + KNOB:
    AI = arm_info(arm)
    for ks, (ck, tag) in SUM[arm]["points"].items():
        k = int(ks); N = f"A13-{arm}-e{k}"
        full = any(x in tag for x in ("conv", "valopt", "div", "cap")); mid = (not full) and ("fixed" not in tag)
        sets = [1] if mid else [1, 2, 3, 4, 5]
        d = dict(arm=arm, k=k, tag=tag, kind="full" if full else ("mid" if mid else "fixed"), train=AI["em"][k - 1] if k - 1 < len(AI["em"]) else float("nan"), val=AI["vc"].get(str(k), float("nan")))
        T = tt_mats(EV, N, sets, True); b = base_tt(sets)
        d["TT"] = joint(T, b) if (T and b) else None
        if T: d["TT_cap"], d["TT_med"] = T["cap"], T["med"]
        P = a10_mats(f"{OUTD}/{N}__P.jsonl.gz"); d["P"] = joint(P, BP) if (P and BP) else None
        if P: d["P_cap"], d["P_med"] = P["cap"], P["med"]
        H = a10_mats(f"{OUTD}/{N}__Hpre.jsonl.gz") if full else None; d["H"] = joint(H, BH) if (H and BH) else None
        if H: d["H_cap"], d["H_med"] = H["cap"], H["med"]
        d["probe"] = probe_diff(N) if (full or True) else None
        R[(arm, k)] = d
        print("scored", N, d["kind"], {x: bool(d[x]) for x in ("TT", "P", "H", "probe")}, flush=True)

L = []; p = lambda *a: L.append(" ".join(str(x) for x in a))
FM = [("TT", "training template (5 seeds)", "TT"), ("P", "Eric's 0-shot P pipeline (3 seeds)", "P"), ("H", "4-shot harness Hpre (3 seeds)", "H")]
def ptlabel(d):
    t = d["tag"].replace("+", " and ").replace("fixed", "fixed epoch").replace("mid", "intermediate epoch")
    return f"{LAB[d['arm']]}, epoch {d['k']} ({t})"
def sel(arm, which):
    k = conv_epoch(arm) if which == "conv" else valopt_epoch(arm)
    return R.get((arm, k)) if k else None

# ---- sensible region + verdict ----
def sensible(arm):
    ai = arm_info(arm)
    if ai["diverged"]: return False, "diverged"
    notes = []
    for w in ("conv", "valopt"):
        d = sel(arm, w)
        if not d or not d["probe"]: return None, "probe pending"
        if d["probe"]["hi"] < 0: return False, f"probe drop at {w} (Δ {d['probe']['d']:+.1f} pts [{d['probe']['lo']:+.1f}, {d['probe']['hi']:+.1f}])"
    return True, "stop rule fired, no divergence, no detectable probe drop at conv or valopt"
SEN = {a: sensible(a) for a in GRID}
SENK = {a: sensible(a) for a in KNOB}
def verdict(fmtkey, arms, lk="V", gk="gap", sen=SEN):
    sa = [a for a in arms if sen[a][0]]
    if any(sen[a][0] is None for a in arms): pend = True
    else: pend = False
    if not sa: return "NO SENSIBLE ARM", []
    rows = []
    for a in sa:
        d = sel(a, "conv"); g = d[fmtkey] if d else None
        if not g: rows.append((a, None)); continue
        ok = g["O"][1] > 0 and g[gk][1] > 0
        flat = (g[lk][1] <= 0 <= g[lk][2]) or abs(g[lk][0]) <= 3
        rows.append((a, (ok, flat)))
    if any(r[1] is None for r in rows): return "PENDING", rows
    n_ok = sum(r[1][0] for r in rows)
    v = "SUPPORTED" if n_ok == len(rows) else ("PARTIAL" if n_ok else "NOT SUPPORTED")
    return v + (" (some probe checks pending)" if pend else ""), rows

p("# A13 wide learning-rate grid and knob arms: final analysis (7B, DeepSeek-R1-Distill-Qwen-7B LoRA)")
p()
import time; p(f"Generated from files on disk by `scripts/a13_analyze.py` at {time.strftime('%Y-%m-%d %H:%M')} PT. No GPU used by this script.")
p()
p("## Terms")
p()
p("- Arm: one training run. Seven grid arms use learning rates 1e-6, 3e-6, 1e-5, 3e-5, 1e-4, 3e-4, 1e-3 with the reference settings (LoRA r8, alpha 32 on q and v, full-text loss, seed 42, effective batch 32, warmup 50 steps, cosine schedule over a 50-epoch cap). Three knob arms repeat the best-behaved learning rate (1e-3, chosen by lowest minimum validation loss, curves only) with batch 8 or batch 32 and warmup 50 or 0.")
p("- Stop rule: training stops when the epoch-mean loss is at most 0.03, or the relative improvement is under 1 percent for 2 consecutive epochs, with a cap of 50 epochs. Divergence rule: a non-finite loss, or epoch-mean loss above twice the epoch-1 value for 2 consecutive epochs.")
p("- Conv checkpoint: the checkpoint at the stop-rule epoch (or the cap). Valopt checkpoint: the saved epoch with the lowest loss on the 52-row Putnam-Axiom validation slice (never an evaluation problem). Fixed epochs 1, 3, 10, 20, 50 and intermediate epochs 10, 15, ..., 45 are scored only when saved. No checkpoint was chosen by a test score.")
p("- Originals: the 100 matched evaluation originals, which sit inside the 522-item training set on purpose (the treatment). Variations: the preregistered all-items reading pools variation sets 1 to 5 (set 1 only for intermediate epochs); the leak-excluded reading drops the three items that are byte-identical to their own original (D3).")
p("- Gain: fine-tuned accuracy minus base 7B accuracy in the same prompt format. Gap: originals gain minus variations gain. A positive gap means originals improved more than variations.")
p("- Every cell reads `base % → fine-tuned % (Δ points [95% CI low, 95% CI high])`. The interval is a two-level paired bootstrap (10,000 draws, seed 0): each draw resamples the 100 problem slots (paired across fine-tuned and base, and across originals and variations) and, independently per model, the eval seeds.")
p("- Prompt formats: the training template (`eric_train`, 5 per-request seeds, base cell A11T-base7B); Eric's 0-shot P pipeline and the 4-shot harness Hpre (A10 pipeline on merged fp16 weights, 3 seeds, 5 variation sets; bases `base7B-rs` for P and `base7B` for Hpre). Hpre and Hpost give identical outputs (A10 R4), so Hpost was not re-run.")
p("- Probe: MATH-500, 200 problems, greedy. The base is A09-base (68.0 percent). The probe difference has a paired bootstrap 95% CI and an exact McNemar test (n10 = fine-tuned right and base wrong, n01 = the reverse).")
p("- Sensible region (named in advance): an arm whose stop rule fired without divergence AND whose conv and valopt checkpoints show no detectable probe drop (probe CI not entirely below 0). Grid verdict for a prompt format: SUPPORTED if in every sensible grid arm the conv checkpoint has an originals-gain CI lower bound above 0 AND a gap CI lower bound above 0; PARTIAL if that holds in some but not all; NOT SUPPORTED if in none. Variations flat means the variations-gain CI includes 0 or the gain is within 3 points. Knob arms are reported separately and do not enter the grid verdict.")
p("- Breaking points: the lowest learning rate with divergence, and the lowest with a probe-drop CI excluding 0.")
p()

# ---- training curves ----
p("## Training curves (selection inputs; no test scores)")
p()
p("| arm | stop-rule epoch | reason | train loss at that epoch | minimum validation loss (epoch) | validation loss at last epoch | diverged |")
p("|---|---|---|---|---|---|---|")
for a in GRID + KNOB:
    ai = arm_info(a)
    p(f"| {LAB[a]} | {ai['conv']} | {ai['reason']} | {ai['train_conv']:.3f} | {ai['vmin']:.3f} (epoch {ai['vopt']}) | {ai['vfin']:.3f} | {'yes' if ai['diverged'] else 'no'} |")
p()

# ---- headline tables ----
def hd(fmt_key, fmt_name, split_key, header):
    pass
for split_key, title in (("O", "Originals"), ("V", "Variations, all items"), ("X", "Variations, leak-excluded")):
    p(f"## {title}: conv and valopt checkpoints")
    p()
    p("| arm | checkpoint | train loss, validation loss | " + " | ".join(f[1] for f in FM) + " |")
    p("|---|---|---|---|---|---|")
    for a in GRID + KNOB:
        for w in ("conv", "valopt"):
            d = sel(a, w)
            if not d: continue
            if w == "valopt" and conv_epoch(a) == valopt_epoch(a): continue
            cs = []
            for key, _, fk in FM:
                g = d.get(fk)
                cs.append(cell(g["pct"][split_key + "b"], g["pct"][split_key + "f"], g[split_key]) if g else "pending")
            p(f"| {LAB[a]} | {w} (epoch {d['k']}) | {d['train']:.3f}, {d['val']:.3f} | " + " | ".join(cs) + " |")
    p()
p("## Gap (originals gain minus variations gain): conv and valopt checkpoints")
p()
p("| arm | checkpoint | training template, all items | training template, leak-excluded | Eric's P, all items | Eric's P, leak-excluded | 4-shot Hpre, all items | 4-shot Hpre, leak-excluded |")
p("|---|---|---|---|---|---|---|---|")
for a in GRID + KNOB:
    for w in ("conv", "valopt"):
        d = sel(a, w)
        if not d or (w == "valopt" and conv_epoch(a) == valopt_epoch(a)): continue
        cs = []
        for fk in ("TT", "P", "H"):
            g = d.get(fk); cs += [gcell(g["gap"]) if g else "pending", gcell(g["gapX"]) if g else "pending"]
        p(f"| {LAB[a]} | {w} (epoch {d['k']}) | " + " | ".join(cs) + " |")
p()
p("## Output length: conv and valopt checkpoints (capped = percent of generations that hit the token limit; median = median generated tokens)")
p()
p("| arm | checkpoint | training template capped, median | Eric's P capped, median | 4-shot Hpre capped, median |")
p("|---|---|---|---|---|")
for a in GRID + KNOB:
    for w in ("conv", "valopt"):
        d = sel(a, w)
        if not d or (w == "valopt" and conv_epoch(a) == valopt_epoch(a)): continue
        cs = [f"{d[k+'_cap']:.1f}%, {d[k+'_med']:.0f}" if (k + "_cap") in d else "pending" for k in ("TT", "P", "H")]
        p(f"| {LAB[a]} | {w} (epoch {d['k']}) | " + " | ".join(cs) + " |")
p()
p("## MATH-500 probe (200 problems, greedy; base 68.0 percent)")
p()
p("| arm | checkpoint | base → fine-tuned (Δ points [95% CI]) | n10, n01 | exact McNemar p |")
p("|---|---|---|---|---|")
for a in GRID + KNOB:
    for w in ("conv", "valopt"):
        d = sel(a, w)
        if not d or (w == "valopt" and conv_epoch(a) == valopt_epoch(a)): continue
        q = d["probe"]
        p(f"| {LAB[a]} | {w} (epoch {d['k']}) | " + (f"{q['b']:.1f}% → {q['f']:.1f}% (Δ {q['d']:+.1f} pts [{q['lo']:+.1f}, {q['hi']:+.1f}]) | {q['n10']}, {q['n01']} | {q['p']:.3f} |" if q else "pending | | |"))
p()

# ---- sensible + verdict ----
p("## Sensible region and breaking points")
p()
p("| arm | in the sensible region | reason |"); p("|---|---|---|")
for a in GRID + KNOB:
    s = (SEN if a in SEN else SENK)[a]
    p(f"| {LAB[a]} | {'yes' if s[0] else ('pending' if s[0] is None else 'no')} | {s[1]} |")
p()
div = [a for a in GRID if arm_info(a)["diverged"]]
pd_ = []
for a in GRID:
    for w in ("conv", "valopt"):
        d = sel(a, w)
        if d and d["probe"] and d["probe"]["hi"] < 0: pd_.append(a); break
p(f"- Lowest learning rate with divergence: {LAB[div[0]] if div else 'none (no grid arm diverged)'}.")
p(f"- Lowest learning rate with a probe-drop CI excluding 0 at conv or valopt: {LAB[pd_[0]] if pd_ else 'none'}.")
p()
p("## Grid verdict: is the inflation pattern (originals up, gap above 0) present in every sensible arm?")
p()
p("| prompt format | verdict (all-items variations) | verdict (leak-excluded variations) |"); p("|---|---|---|")
VV = {}
for key, name, fk in FM:
    v1, r1 = verdict(fk, GRID, "V", "gap"); v2, r2 = verdict(fk, GRID, "X", "gapX"); VV[fk] = (v1, r1, v2, r2)
    p(f"| {name} | {v1} | {v2} |")
p()
p("Per sensible arm at the conv checkpoint (originals gain lower bound above 0 and gap lower bound above 0 both required; flat = variations gain CI includes 0 or within 3 points):")
p()
p("| arm | training template: originals gain | gap | flat variations | Eric's P: originals gain | gap | flat variations | 4-shot Hpre: originals gain | gap | flat variations |")
p("|---|---|---|---|---|---|---|---|---|---|")
for a in GRID:
    d = sel(a, "conv"); 
    if not d: continue
    cs = []
    for fk in ("TT", "P", "H"):
        g = d.get(fk)
        if not g: cs += ["pending"] * 3; continue
        flat = (g["V"][1] <= 0 <= g["V"][2]) or abs(g["V"][0]) <= 3
        cs += [gcell(g["O"]), gcell(g["gap"]), "yes" if flat else "no"]
    p(f"| {LAB[a]}{'' if SEN[a][0] else ' (not sensible)'} | " + " | ".join(cs) + " |")
p()
p("Knob arms (batch and warmup at LR 1e-3), conv checkpoint, same two conditions:")
p()
p("| arm | in sensible region | training template originals gain, gap | Eric's P originals gain, gap | 4-shot Hpre originals gain, gap |"); p("|---|---|---|---|---|")
for a in KNOB:
    d = sel(a, "conv"); 
    if not d: continue
    cs = [(f"{gcell(d[fk]['O'])}; gap {gcell(d[fk]['gap'])}" if d.get(fk) else "pending") for fk in ("TT", "P", "H")]
    p(f"| {LAB[a]} | {'yes' if SENK[a][0] else ('pending' if SENK[a][0] is None else 'no')} | " + " | ".join(cs) + " |")
p()

# ---- onset curves ----
for split_key, title in (("O", "Originals"), ("V", "Variations, all items")):
    p(f"## Memorization-onset curves, training template, {title}: every scored point")
    p()
    p("Intermediate epochs use variation set 1 only and are compared with base set 1 only; all other points use sets 1 to 5.")
    p()
    p("| arm | epoch (kind) | train loss, validation loss | training template | Eric's P (fixed and full points) |")
    p("|---|---|---|---|---|")
    for a in GRID + KNOB:
        for k in sorted(k for (aa, k) in R if aa == a):
            d = R[(a, k)]; cs = []
            for fk in ("TT", "P"):
                g = d.get(fk); cs.append(cell(g["pct"][split_key + "b"], g["pct"][split_key + "f"], g[split_key]) if g else ("not scored for this kind" if (fk == "P" and d["kind"] == "mid") else "pending"))
            p(f"| {LAB[a]} | {k} ({d['tag']}) | {d['train']:.3f}, {d['val']:.3f} | {cs[0]} | {cs[1]} |")
    p()
open(OUTD + "/a13_numbers.json", "w").write(json.dumps({f"{a}|{k}": {kk: vv for kk, vv in d.items()} for (a, k), d in R.items()}, default=lambda o: float(o) if isinstance(o, (np.floating,)) else str(o), indent=1))
out = X + "/results/A13_FINAL_06Dec2026.md"; open(out + ".tmp", "w").write("\n".join(L) + "\n"); os.replace(out + ".tmp", out)
print("WROTE", out, len(L), "lines")
