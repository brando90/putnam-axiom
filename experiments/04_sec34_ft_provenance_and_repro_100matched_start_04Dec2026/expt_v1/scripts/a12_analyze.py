"""A12 + A14 analysis: prompt-prefix ablation, old-vs-new seeding, variation classes, boxed-0 baseline, leak-excluded reading.
Two-level paired bootstrap (A14): 10,000 draws; problems resampled (paired across the two models), eval seeds resampled per model."""
import json, os, sys, gzip, glob
import numpy as np
X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
sys.path.insert(0, X + "/scripts"); from leak import LEAK_ID
EV = X + "/results/a12_eval"; SE = X + "/results/snap_eval_04Dec2026"
VC = json.load(open(X + "/results/variation_classes.json")); CLS = VC["classes"]; B0 = VC["boxed0_baseline_pct"]
rng = np.random.default_rng(0)
def load_snap(d, cell):
    S = {}
    for f in sorted(glob.glob(f"{d}/{cell}_seed*.jsonl")):
        for l in open(f):
            r = json.loads(l); S.setdefault(r["seed"], []).append(r)
    return S
def mat(S, split, filt=None):
    seeds = sorted(S); ids = sorted({r["id"] for r in S[seeds[0]] if r["split"] == split})
    M = np.full((len(seeds), len(ids)), np.nan); ix = {i: k for k, i in enumerate(ids)}
    for a, s in enumerate(seeds):
        for r in S[s]:
            if r["split"] == split and (filt is None or filt(r)): M[a, ix[r["id"]]] = r["exact_match"]
    return ids, M
def two_level(MA, MB):
    keep = np.isfinite(MA).any(0) & np.isfinite(MB).any(0); MA, MB = MA[:, keep], MB[:, keep]; n = MA.shape[1]
    pt = np.nanmean(MA) - np.nanmean(MB); st = np.empty(10000)
    for t in range(10000):
        sl = rng.integers(0, n, n); sa = rng.integers(0, MA.shape[0], MA.shape[0]); sb = rng.integers(0, MB.shape[0], MB.shape[0])
        st[t] = np.nanmean(MA[np.ix_(sa, sl)]) - np.nanmean(MB[np.ix_(sb, sl)])
    return pt * 100, np.percentile(st, 2.5) * 100, np.percentile(st, 97.5) * 100
f3 = lambda g: f"{g[0]:+.1f} [{g[1]:+.1f}, {g[2]:+.1f}]"
def summ(S):
    rows = [r for s in S for r in S[s]]
    return dict(cap=100 * np.mean([r["finish_reason"] == "length" for r in rows]), med=float(np.median([r["n_tokens"] for r in rows])),
                per_seed_org=[sum(r["exact_match"] for r in S[s] if r["split"] == "original") for s in sorted(S)], seeding=None)
LEAKF = lambda r: (1, r["id"]) not in LEAK_ID
def clsf(c): return lambda r: CLS.get(f"1|{r['id']}", {}).get("class") == c
L = []; p = lambda *a: L.append(" ".join(str(x) for x in a))
MODELS = [("L7", "base7B"), ("L14", "base14B"), ("ck800", "base14B")]
FMTS = ["eric_train", "p_raw", "p_noprefix", "train_noprefix"]
p("## A12: prompt-prefix ablation (originals + variation set 1, 5 eval seeds, per-request seeds; two-level paired bootstrap 95% CI)\n")
p(f"Always-\\boxed{{0}} baseline: originals {B0['original']:.0f}, variation set 1 {B0['var1']:.0f} (class counts set 1: {B0['var1_class_counts']}).\n")
p("| model | prompt | originals FT / base | originals gain | variations FT / base | variations gain (all) | variations gain (leak-excl) | near-copy gain | changed-answer gain | rest gain | FT capped % | FT median tokens | FT per-seed originals |")
p("|---|---|---|---|---|---|---|---|---|---|---|---|---|")
G = {}
for m, b in MODELS:
    for f in FMTS:
        A = load_snap(EV, f"A12-{m}-{f}"); B = load_snap(EV, f"A12-{b}-{f}")
        if not A or not B or len(A) < 5 or len(B) < 5: p(f"| {m} | {f} | pending | | | | | | | | | | |"); continue
        _, ao = mat(A, "original"); _, bo = mat(B, "original"); _, av = mat(A, "variation"); _, bv = mat(B, "variation")
        go = two_level(ao, bo); gv = two_level(av, bv)
        gvx = two_level(mat(A, "variation", LEAKF)[1], mat(B, "variation", LEAKF)[1])
        gc = {c: two_level(mat(A, "variation", clsf(c))[1], mat(B, "variation", clsf(c))[1]) for c in ("near_copy", "changed_answer", "rest")}
        sa = summ(A); G[(m, f)] = go
        p(f"| {m} | {f} | {np.nanmean(ao)*100:.1f} / {np.nanmean(bo)*100:.1f} | {f3(go)} | {np.nanmean(av)*100:.1f} / {np.nanmean(bv)*100:.1f} | {f3(gv)} | {f3(gvx)} | {f3(gc['near_copy'])} | {f3(gc['changed_answer'])} | {f3(gc['rest'])} | {sa['cap']:.0f} | {sa['med']:.0f} | {sa['per_seed_org']} |")
p("\n### A12 rules (all-items reading; originals unaffected by D3)\n")
for m, _ in MODELS:
    a, d, c = G.get((m, "eric_train")), G.get((m, "train_noprefix")), G.get((m, "p_noprefix"))
    if not (a and d and c): p(f"- {m}: pending"); continue
    r1 = a[1] > 0 and d[0] < a[0] / 2 and d[2] < a[1]
    r2 = a[1] > 0 and c[0] < a[0] / 2 and c[2] < a[1] and d[0] >= a[0] / 2
    p(f"- {m}: R1 prefix-breaks-recall {'YES' if r1 else 'no'}; R2 framing-breaks-recall {'YES' if r2 else 'no'} (training template {f3(a)}, train without prefix {f3(d)}, P without prefix {f3(c)})")
p("\n## A14 old vs new seeding (originals per seed; mean originals / variations set 1)\n")
p("| model | prompt | old: seeding, seeds | old per-seed originals | old mean O / V | new per-seed originals (5, per-request) | new mean O / V |"); p("|---|---|---|---|---|---|---|")
OLD_T = {"base7B": "baseT", "base14B": "E14T-base", "ck800": "E14T-ck800", "L7": "LC-convT", "L14": "L14B-convT"}
OLD_P = {"base7B": "base7B-rs", "base14B": "base14B", "ck800": "ck800", "L7": "L-conv-rs", "L14": "L14-conv"}
def a10_s1(name):
    fn = f"{X}/results/a10/{name}__P.jsonl.gz"
    if not os.path.exists(fn): return None
    S = {}
    for l in gzip.open(fn, "rt"):
        r = json.loads(l)
        if r["vset"] in (0, 1): S.setdefault(r["seed"], []).append({"id": r["doc_id"], "split": "original" if r["split"] == "org" else "variation", "exact_match": r["em"]})
    return S
for m in ("base7B", "base14B", "ck800", "L7", "L14"):
    for f, old in (("eric_train", load_snap(SE, OLD_T[m])), ("p_raw", a10_s1(OLD_P[m]))):
        new = load_snap(EV, f"A12-{m}-{f}")
        def ms(S):
            if not S: return "pending", "pending"
            po = [sum(r["exact_match"] for r in S[s] if r["split"] == "original") for s in sorted(S)]
            o = np.mean(po); v = np.mean([sum(r["exact_match"] for r in S[s] if r["split"] == "variation") for s in sorted(S)])
            return str(po), f"{o:.1f} / {v:.1f}"
        os_, om = ms(old); ns, nm = ms(new if new and len(new) >= 5 else None)
        lab = "shared seed, 3" if f == "eric_train" else "A10 per-request, 3 (set 1)"
        p(f"| {m} | {f} | {lab} | {os_} | {om} | {ns} | {nm} |")
out = X + "/results/A12_A14_analysis.md"; open(out + ".tmp", "w").write("\n".join(L) + "\n"); os.replace(out + ".tmp", out); print("\n".join(L))
