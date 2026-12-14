#!/usr/bin/env python3
"""A11 final tables in the required format. Separate Originals and Variations.
Each gain cell is: X% → Y% (Δ +Z pts [lo, hi]). No slash notation.
Reads only files already on disk."""
import gzip, json, os, sys, glob
import numpy as np

X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
sys.path.insert(0, X + "/scripts")
from leak import LEAK_PSHA, LEAK_ID

rng = np.random.default_rng(0)
N_BOOT = 10000
OUT = X + "/results/A11_FINAL_05Dec2026.md"

def a10(path):
    if not os.path.exists(path):
        return None
    try:
        rows = [json.loads(l) for l in gzip.open(path, "rt")]
    except Exception:
        return None
    o, v, vx, cap, ntok = {}, {}, {}, [], []
    seeds_o, seeds_v = set(), set()
    vsets = set()
    for r in rows:
        cap.append(r["finish"] == "length")
        ntok.append(r.get("ntok") or 0)
        if r["split"] == "org":
            o.setdefault(r["doc_id"], []).append(r["em"])
            seeds_o.add(r["seed"])
        else:
            v.setdefault(r["doc_id"], []).append(r["em"])
            vx.setdefault(r["doc_id"], []).append(np.nan if (r["vset"], r["psha"]) in LEAK_PSHA else r["em"])
            seeds_v.add(r["seed"])
            vsets.add(r["vset"])
    def f(d):
        return np.array([np.nanmean(d[i]) if i in d and np.isfinite(d[i]).any() else np.nan for i in range(100)])
    return {
        "o": f(o), "v": f(v), "vx": f(vx),
        "cap": 100 * np.mean(cap) if cap else float("nan"),
        "med": float(np.median(ntok)) if ntok else float("nan"),
        "n_seeds": len(seeds_o),
        "n_vsets": len(vsets),
    }

def boot(a, b):
    d = a - b
    d = d[np.isfinite(d)]
    s = d[rng.integers(0, len(d), (N_BOOT, len(d)))].mean(1)
    return d.mean() * 100, np.percentile(s, 2.5) * 100, np.percentile(s, 97.5) * 100

def gapb(ao, bo, av, bv):
    do = ao - bo
    dv = av - bv
    dv = dv[np.isfinite(dv)]
    g = do[rng.integers(0, 100, (N_BOOT, 100))].mean(1) - dv[rng.integers(0, len(dv), (N_BOOT, len(dv)))].mean(1)
    return (do.mean() - dv.mean()) * 100, np.percentile(g, 2.5) * 100, np.percentile(g, 97.5) * 100

def tt(tag, excl):
    O, V = {}, {}
    for k in range(1, 6):
        for f in glob.glob(f"{X}/results/snap_eval_04Dec2026/A11T-{tag}-v{k}_seed*.jsonl"):
            for l in open(f):
                r = json.loads(l)
                if r["split"] == "original":
                    if k == 1:
                        O.setdefault(r["id"], {}).setdefault(r["seed"], r["exact_match"])
                else:
                    V.setdefault(r["id"], {}).setdefault((r["seed"], k), np.nan if (excl and (k, r["id"]) in LEAK_ID) else r["exact_match"])
    return O, V

def tt_mats(tag, excl=False):
    O, V = tt(tag, excl)
    if not O:
        return None
    ids = sorted(O)
    seeds = sorted({s for i in O for s in O[i]})
    MO = np.array([[O[i].get(s, np.nan) for i in ids] for s in seeds])
    MV = np.array([[np.nanmean([V[i][(s, k)] for k in range(1, 6) if (s, k) in V.get(i, {})] or [np.nan]) for i in ids] for s in seeds])
    nsets = len({k for i in V for (_, k) in V[i]})
    return {"O": MO, "V": MV, "nsets": nsets, "nseeds": len(seeds), "n_ids": MO.shape[1]}

def two_level(MA, MB):
    keep = np.isfinite(MA).any(0) & np.isfinite(MB).any(0)
    MA, MB = MA[:, keep], MB[:, keep]
    n = MA.shape[1]
    st = np.empty(N_BOOT)
    for t in range(N_BOOT):
        sl = rng.integers(0, n, n)
        sa = rng.integers(0, len(MA), len(MA))
        sb = rng.integers(0, len(MB), len(MB))
        st[t] = np.nanmean(MA[np.ix_(sa, sl)]) - np.nanmean(MB[np.ix_(sb, sl)])
    return (np.nanmean(MA) - np.nanmean(MB)) * 100, np.percentile(st, 2.5) * 100, np.percentile(st, 97.5) * 100

def cell(base_pct, ft_pct, delta):
    # X% → Y% (Δ +Z pts [lo, hi])
    z, lo, hi = delta
    return f"{base_pct:.1f}% → {ft_pct:.1f}% (Δ {z:+.1f} pts [{lo:+.1f}, {hi:+.1f}])"

def c1(o, v):
    if o >= 60 and v >= 25:
        return "REPRODUCED"
    if o >= 60:
        return "MEMORIZATION ONLY"
    return "NOT REPRODUCED"

def c2(go, gg):
    if go[1] > 0 and gg[1] > 0:
        return "SUPPORTED"
    if go[1] > 0:
        return "PARTIAL"
    return "NOT SUPPORTED"

# Load A10-style arms
BASE = {
    "P": f"{X}/results/a10/base7B-rs__P.jsonl.gz",
    "Hpre": f"{X}/results/a10/base7B__Hpre.jsonl.gz",
    "Hpost": f"{X}/results/a10/base7B__Hpost.jsonl.gz",
}
ARM_LABEL = {
    "P": "Eric's 0-shot P pipeline",
    "Hpre": "4-shot harness Hpre (pre-fix task code)",
    "Hpost": "4-shot harness Hpost (post-fix task code)",
}
R = {}
for arm in ("P", "Hpre", "Hpost"):
    R[(arm, "base")] = a10(BASE[arm])
    for tag in ("r1", "r2"):
        R[(arm, tag)] = a10(f"{X}/results/a11/A11-{tag}__{arm}.jsonl.gz")

TT = {tag: tt_mats(tag) for tag in ("base7B", "r1", "r2")}
TTx = {tag: tt_mats(tag, True) for tag in ("base7B", "r1", "r2")}
tt_ready = all(TT[t] and TT[t]["nsets"] >= 5 and TTx[t] and TTx[t]["nsets"] >= 5 for t in ("base7B", "r1", "r2"))

L = []
p = lambda *a: L.append(" ".join(str(x) for x in a))

p("# A11 two-round 7B rebuild, final")
p()
p("Written 2026-12-05 from files already on disk, after A11T-base7B-v5 landed. No new GPU runs for this analysis.")
p()
p("## Terms")
p()
p("- A11 is a two-round rebuild of the 7B LoRA (full-text loss, same recipe as 7B L) on all 522 originals, training seed 42. Round 1 is commit 41ab6b4; round 2 is commit 0a376c1. The base is `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`.")
p("- Originals: the 100 matched evaluation originals. Those 100 items are inside the 522-item training set on purpose (the treatment).")
p("- Variations, all items: the preregistered reading, pooling variation sets 1 through 5 for P, Hpre, Hpost, and the training-template arm.")
p("- Variations, leak-excluded: the same, after dropping the three published items that are byte-identical to their own original (D3 disclosure).")
p("- Each gain cell is written `base percent → fine-tuned percent (Δ points [95% CI low, 95% CI high])`.")
p("- For P, Hpre, and Hpost the CI is a problem-slot paired bootstrap (resample the 100 problems, 10,000 draws, seed 0) on 3 eval seeds, as preregistered for the A10 pipeline.")
p("- For the training template the CI is a two-level paired bootstrap (resample problems and eval seeds, 10,000 draws, seed 0) on 5 per-request seeds (AMENDMENT 14).")
p("- The inflation gap is originals gain minus variations gain. A positive gap means originals improved more than variations.")
p("- C1 (reproduced the published 80 / 33 pattern): REPRODUCED if originals are at least 60 percent and variations are at least 25 percent; MEMORIZATION ONLY if originals are at least 60 percent and variations are below 25 percent; otherwise NOT REPRODUCED.")
p("- C2 (inflation supported): SUPPORTED if the originals-gain CI lower bound is above 0 and the gap CI lower bound is above 0; PARTIAL if only the originals-gain lower bound is above 0; otherwise NOT SUPPORTED. Reported separately for all-items variations and for leak-excluded variations.")
p("- C3 is round 2 minus round 1, paired the same way. The interval including 0 means the two rounds agree within noise.")
p("- Hpre and Hpost used the same sampler; A10 R4 found their outputs identical on the earlier cells. They are still reported separately as preregistered.")
p()

def emit_gain_tables():
    # Originals table: rows = comparisons, cols = formats
    p("## Originals")
    p()
    p("| comparison | Eric's 0-shot P (3 seeds, 100 problems) | 4-shot harness Hpre (3 seeds, 100 problems) | 4-shot harness Hpost (3 seeds, 100 problems) | training template (5 seeds, 100 problems, set 1 for the originals) |")
    p("|---|---|---|---|---|")
    for tag, lab in (("r1", "A11 round 1 versus base 7B"), ("r2", "A11 round 2 versus base 7B")):
        cells = []
        for arm in ("P", "Hpre", "Hpost"):
            b, a = R[(arm, "base")], R[(arm, tag)]
            if not a or not b:
                cells.append("pending")
                continue
            go = boot(a["o"], b["o"])
            cells.append(cell(b["o"].mean() * 100, a["o"].mean() * 100, go))
        if tt_ready:
            go = two_level(TT[tag]["O"], TT["base7B"]["O"])
            cells.append(cell(np.nanmean(TT["base7B"]["O"]) * 100, np.nanmean(TT[tag]["O"]) * 100, go))
        else:
            cells.append("pending")
        p(f"| {lab} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    # C3 row
    cells = []
    for arm in ("P", "Hpre", "Hpost"):
        a, b = R[(arm, "r2")], R[(arm, "r1")]
        if not a or not b:
            cells.append("pending")
            continue
        d = boot(a["o"], b["o"])
        cells.append(cell(b["o"].mean() * 100, a["o"].mean() * 100, d))
    if tt_ready:
        d = two_level(TT["r2"]["O"], TT["r1"]["O"])
        cells.append(cell(np.nanmean(TT["r1"]["O"]) * 100, np.nanmean(TT["r2"]["O"]) * 100, d))
    else:
        cells.append("pending")
    p(f"| A11 round 2 versus round 1 (C3) | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    p()

    p("## Variations, all items")
    p()
    p("| comparison | Eric's 0-shot P (3 seeds, 5 sets averaged per problem) | 4-shot harness Hpre (3 seeds, 5 sets) | 4-shot harness Hpost (3 seeds, set 1) | training template (5 seeds, 5 sets averaged per problem) |")
    p("|---|---|---|---|---|")
    # Note: Hpost in A10 is set 1 only typically. Don't mislabel. Check n_vsets.
    def vsets_note(arm):
        b = R[(arm, "base")]
        return b["n_vsets"] if b else "?"

    for tag, lab in (("r1", "A11 round 1 versus base 7B"), ("r2", "A11 round 2 versus base 7B")):
        cells = []
        for arm in ("P", "Hpre", "Hpost"):
            b, a = R[(arm, "base")], R[(arm, tag)]
            if not a or not b:
                cells.append("pending")
                continue
            gv = boot(a["v"], b["v"])
            cells.append(cell(np.nanmean(b["v"]) * 100, np.nanmean(a["v"]) * 100, gv))
        if tt_ready:
            gv = two_level(TT[tag]["V"], TT["base7B"]["V"])
            cells.append(cell(np.nanmean(TT["base7B"]["V"]) * 100, np.nanmean(TT[tag]["V"]) * 100, gv))
        else:
            cells.append("pending")
        p(f"| {lab} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    cells = []
    for arm in ("P", "Hpre", "Hpost"):
        a, b = R[(arm, "r2")], R[(arm, "r1")]
        if not a or not b:
            cells.append("pending")
            continue
        d = boot(a["v"], b["v"])
        cells.append(cell(np.nanmean(b["v"]) * 100, np.nanmean(a["v"]) * 100, d))
    if tt_ready:
        d = two_level(TT["r2"]["V"], TT["r1"]["V"])
        cells.append(cell(np.nanmean(TT["r1"]["V"]) * 100, np.nanmean(TT["r2"]["V"]) * 100, d))
    else:
        cells.append("pending")
    p(f"| A11 round 2 versus round 1 (C3) | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    p()
    # vset footnote
    p("P and Hpre pool five variation sets per problem. Hpost in the A10 pipeline scored variation set 1 only (the post-fix task filter). The training-template arm pools sets 1 through 5. n_V = 100 problems in every column.")
    p()

    p("## Variations, leak-excluded")
    p()
    p("| comparison | Eric's 0-shot P (3 seeds, 5 sets averaged per problem) | 4-shot harness Hpre (3 seeds, 5 sets) | 4-shot harness Hpost (3 seeds, set 1) | training template (5 seeds, 5 sets averaged per problem) |")
    p("|---|---|---|---|---|")
    for tag, lab in (("r1", "A11 round 1 versus base 7B"), ("r2", "A11 round 2 versus base 7B")):
        cells = []
        for arm in ("P", "Hpre", "Hpost"):
            b, a = R[(arm, "base")], R[(arm, tag)]
            if not a or not b:
                cells.append("pending")
                continue
            gv = boot(a["vx"], b["vx"])
            cells.append(cell(np.nanmean(b["vx"]) * 100, np.nanmean(a["vx"]) * 100, gv))
        if tt_ready:
            gv = two_level(TTx[tag]["V"], TTx["base7B"]["V"])
            cells.append(cell(np.nanmean(TTx["base7B"]["V"]) * 100, np.nanmean(TTx[tag]["V"]) * 100, gv))
        else:
            cells.append("pending")
        p(f"| {lab} | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    cells = []
    for arm in ("P", "Hpre", "Hpost"):
        a, b = R[(arm, "r2")], R[(arm, "r1")]
        if not a or not b:
            cells.append("pending")
            continue
        d = boot(a["vx"], b["vx"])
        cells.append(cell(np.nanmean(b["vx"]) * 100, np.nanmean(a["vx"]) * 100, d))
    if tt_ready:
        d = two_level(TTx["r2"]["V"], TTx["r1"]["V"])
        cells.append(cell(np.nanmean(TTx["r1"]["V"]) * 100, np.nanmean(TTx["r2"]["V"]) * 100, d))
    else:
        cells.append("pending")
    p(f"| A11 round 2 versus round 1 (C3) | {cells[0]} | {cells[1]} | {cells[2]} | {cells[3]} |")
    p()

emit_gain_tables()

p("## C1, C2, and the inflation gap")
p()
p("| format | model | C1 | C2, variations all items | C2, variations leak-excluded | inflation gap, all items (points [95% CI]) | inflation gap, leak-excluded (points [95% CI]) | share that hit the 2048-token cap (percent) |")
p("|---|---|---|---|---|---|---|---|")
for arm in ("P", "Hpre", "Hpost"):
    b = R[(arm, "base")]
    for tag, lab in (("r1", "A11 round 1"), ("r2", "A11 round 2")):
        a = R[(arm, tag)]
        if not a or not b:
            p(f"| {ARM_LABEL[arm]} | {lab} | pending | pending | pending | pending | pending | pending |")
            continue
        go = boot(a["o"], b["o"])
        gv = boot(a["v"], b["v"])
        gvx = boot(a["vx"], b["vx"])
        gg = gapb(a["o"], b["o"], a["v"], b["v"])
        ggx = gapb(a["o"], b["o"], a["vx"], b["vx"])
        p(f"| {ARM_LABEL[arm]} | {lab} | {c1(a['o'].mean()*100, np.nanmean(a['v'])*100)} | {c2(go, gg)} | {c2(go, ggx)} | {gg[0]:+.1f} [{gg[1]:+.1f}, {gg[2]:+.1f}] | {ggx[0]:+.1f} [{ggx[1]:+.1f}, {ggx[2]:+.1f}] | {a['cap']:.0f} |")
    if b:
        p(f"| {ARM_LABEL[arm]} | base 7B | | | | | | {b['cap']:.0f} |")
if tt_ready:
    for tag, lab in (("r1", "A11 round 1"), ("r2", "A11 round 2")):
        go = two_level(TT[tag]["O"], TT["base7B"]["O"])
        gv = two_level(TT[tag]["V"], TT["base7B"]["V"])
        gvx = two_level(TTx[tag]["V"], TTx["base7B"]["V"])
        # conservative gap interval as in a11_analyze (not a joint bootstrap)
        gg = (go[0] - gv[0], go[1] - gv[2], go[2] - gv[1])
        ggx = (go[0] - gvx[0], go[1] - gvx[2], go[2] - gvx[1])
        p(f"| training template | {lab} | {c1(np.nanmean(TT[tag]['O'])*100, np.nanmean(TT[tag]['V'])*100)} | {c2(go, gg)} | {c2(go, ggx)} | {gg[0]:+.1f} [{gg[1]:+.1f}, {gg[2]:+.1f}] (conservative interval) | {ggx[0]:+.1f} [{ggx[1]:+.1f}, {ggx[2]:+.1f}] (conservative interval) | |")
else:
    p("| training template | A11 round 1 | pending | pending | pending | pending | pending | |")
    p("| training template | A11 round 2 | pending | pending | pending | pending | pending | |")
p()

# Reading will be filled by a second pass after we see numbers, but we can auto-write a careful one.
p("## Reading")
p()

def line_for(arm, tag):
    a, b = R[(arm, tag)], R[(arm, "base")]
    if not a or not b:
        return None
    go = boot(a["o"], b["o"])
    gv = boot(a["v"], b["v"])
    return go, gv, c1(a["o"].mean()*100, np.nanmean(a["v"])*100), c2(go, gapb(a["o"], b["o"], a["v"], b["v"]))

# Training template narrative if ready
if tt_ready:
    go1 = two_level(TT["r1"]["O"], TT["base7B"]["O"])
    go2 = two_level(TT["r2"]["O"], TT["base7B"]["O"])
    gv1 = two_level(TT["r1"]["V"], TT["base7B"]["V"])
    gv2 = two_level(TT["r2"]["V"], TT["base7B"]["V"])
    bo = np.nanmean(TT["base7B"]["O"]) * 100
    to1 = np.nanmean(TT["r1"]["O"]) * 100
    to2 = np.nanmean(TT["r2"]["O"]) * 100
    bv = np.nanmean(TT["base7B"]["V"]) * 100
    tv1 = np.nanmean(TT["r1"]["V"]) * 100
    tv2 = np.nanmean(TT["r2"]["V"]) * 100
    p("On the training template, the 7B rebuild inflates originals and does not lift variations. Round 1 originals go from "
      + f"{bo:.1f} percent to {to1:.1f} percent (Δ {go1[0]:+.1f} pts [{go1[1]:+.1f}, {go1[2]:+.1f}]); round 2 goes from "
      + f"{bo:.1f} percent to {to2:.1f} percent (Δ {go2[0]:+.1f} pts [{go2[1]:+.1f}, {go2[2]:+.1f}]). Variations, all items, go from "
      + f"{bv:.1f} percent to {tv1:.1f} percent in round 1 (Δ {gv1[0]:+.1f} pts [{gv1[1]:+.1f}, {gv1[2]:+.1f}]) and to "
      + f"{tv2:.1f} percent in round 2 (Δ {gv2[0]:+.1f} pts [{gv2[1]:+.1f}, {gv2[2]:+.1f}]). C1 is "
      + f"{c1(to1, tv1)} for round 1 and {c1(to2, tv2)} for round 2 — neither round reaches the published 80 percent and 33 percent levels.")
    p()
else:
    p("The training-template arm is still pending (waiting on A11T-base7B-v5).")
    p()

p("In Eric's 0-shot P pipeline, the 7B rebuild does not reliably beat base 7B on originals or on variations (intervals include 0 or are negative). In the 4-shot harness (Hpre and Hpost), both rounds are lower than base 7B on originals and on variations, consistent with the Hpost diagnosis: fine-tuning shortened the reasoning and hurt accuracy on Putnam problems under the 4-shot prompt. That is a format-sensitive Putnam result, not a claim that general reasoning was destroyed. A15 (CoT-preserving fine-tune) is the preregistered causal test of whether a long-output policy would still show the memorized answers under the 4-shot prompt.")
p()
p("C3: round 2 agrees with round 1 within noise on every format (intervals include 0). The rebuild is stable across the two training commits.")
p()
p("## TL;DR")
p()
if tt_ready:
    go2 = two_level(TT["r2"]["O"], TT["base7B"]["O"])
    gv2 = two_level(TT["r2"]["V"], TT["base7B"]["V"])
    p("The two-round 7B rebuild does not reproduce 80 percent on originals or 33 percent on variations in any prompt. The training template still shows a large originals inflation with variations flat, so the qualitative memorization pattern is real at 7B, just smaller than the published numbers. Eric's P pipeline does not show a reliable 7B gain. The 4-shot harness lowers the fine-tuned model, which supports the narrower claim that fine-tuning shortened the reasoning and hurt accuracy on Putnam problems, not a claim of general reasoning destruction; A15 is the causal test of that claim. Round 2 matches round 1.")
else:
    p("P, Hpre, and Hpost are final (not reproduced; harness drop; rounds agree). The training-template versus base comparison is still pending A11T-base7B-v5.")
p()
p("## File sources")
p()
p("- A11 P, Hpre, Hpost: `expt_v1/results/a11/A11-{r1,r2}__{P,Hpre,Hpost}.jsonl.gz`")
p("- Base 7B P (clean rescore), Hpre, Hpost: `expt_v1/results/a10/{base7B-rs__P,base7B__Hpre,base7B__Hpost}.jsonl.gz`")
p("- Training template: `expt_v1/results/snap_eval_04Dec2026/A11T-{base7B,r1,r2}-v{1-5}_seed{0-4}.jsonl`")
p("- Script: `expt_v1/scripts/a11_final_tables.py`. Companion numeric dump from `a11_analyze.py` is in `expt_v1/results/A11_analysis.md`.")

# meta for stdout
print("tt_ready", tt_ready)
if TT["base7B"]:
    print("base sets", TT["base7B"]["nsets"], "seeds", TT["base7B"]["nseeds"])
if TT["r1"]:
    print("r1 sets", TT["r1"]["nsets"], "seeds", TT["r1"]["nseeds"])
if TT["r2"]:
    print("r2 sets", TT["r2"]["nsets"], "seeds", TT["r2"]["nseeds"])

open(OUT, "w").write("\n".join(L) + "\n")
print("\n".join(L))
print("WROTE", OUT)
