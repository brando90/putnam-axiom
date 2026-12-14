"""D3 both-ways table for the snap_eval cells (training template and 4-shot harness reconstruction)."""
import json, os, sys, glob
import numpy as np
X = "/lfs/skampere1/0/brando9/sec34_ft_recovery_04Dec2026/putnam-axiom/experiments/04_sec34_ft_provenance_and_repro_100matched_start_04Dec2026/expt_v1"
sys.path.insert(0, X + "/scripts"); from leak import LEAK_ID
SE = X + "/results/snap_eval_04Dec2026"
for f in ("ANALYSIS_SIZE_L14B_train.json", "ANALYSIS_SIZE_L14B_harness.json", "ANALYSIS_E14T.json", "ANALYSIS_E14.json"):
    try: print(f, list(json.load(open(f"{SE}/{f}"))["cells"])[:8])
    except Exception as e: print(f, "ERR", e)
def cell_rows(c):
    snap = json.load(open(f"{SE}/{c}_summary.json")).get("variation_snapshot")
    R = []
    for s in (0, 1, 2):
        fn = f"{SE}/{c}_seed{s}.jsonl"
        if os.path.exists(fn): R += [json.loads(l) for l in open(fn)]
    return int(snap) if snap else 1, R
def family(c):
    cs = [c] + [f"{c}-v{k}" for k in (2, 3, 4, 5) if os.path.exists(f"{SE}/{c}-v{k}_summary.json")]
    return cs
def slots(cells, split, excl):
    per = {}
    for c in cells:
        snap, R = cell_rows(c)
        if split == "original" and c != cells[0]: continue
        for r in R:
            if r["split"] != split: continue
            v = float("nan") if (excl and split == "variation" and (snap, r["id"]) in LEAK_ID) else r["exact_match"]
            per.setdefault(r["id"], []).append(v)
    ids = sorted(per); return ids, np.array([np.nanmean(per[i]) if np.isfinite(per[i]).any() else np.nan for i in ids])
rng = np.random.default_rng(0)
def gain(a, b):
    d = a - b; d = d[np.isfinite(d)]; bs = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
    return f"{d.mean()*100:+.1f} [{np.percentile(bs,2.5)*100:+.1f}, {np.percentile(bs,97.5)*100:+.1f}]"
def gap(ao, bo, av, bv):
    do = ao - bo; dv = av - bv; dv = dv[np.isfinite(dv)]
    g = do[rng.integers(0, len(do), (10000, len(do)))].mean(1) - dv[rng.integers(0, len(dv), (10000, len(dv)))].mean(1)
    return f"{(do.mean()-dv.mean())*100:+.1f} [{np.percentile(g,2.5)*100:+.1f}, {np.percentile(g,97.5)*100:+.1f}]"
PAIRS = sys.argv[1:]
L = ["| format | FT cell | base cell | sets | variations FT / base, all items | variations gain, all items | variations FT / base, leak-excluded | variations gain, leak-excluded | gap, all | gap, leak-excluded |", "|---|---|---|---|---|---|---|---|---|---|"]
for pr in PAIRS:
    fmt, ft, bs = pr.split(":")
    if not os.path.exists(f"{SE}/{ft}_summary.json") or not os.path.exists(f"{SE}/{bs}_summary.json"): L.append(f"| {fmt} | {ft} | {bs} | missing | | | | | | |"); continue
    fa, fb = family(ft), family(bs); k = min(len(fa), len(fb)); fa, fb = fa[:k], fb[:k]
    _, ao = slots(fa, "original", False); _, bo = slots(fb, "original", False)
    ia, av = slots(fa, "variation", False); ib, bv = slots(fb, "variation", False); assert ia == ib
    _, avx = slots(fa, "variation", True); _, bvx = slots(fb, "variation", True)
    L.append(f"| {fmt} | {ft} | {bs} | {k} | {av.mean()*100:.1f} / {bv.mean()*100:.1f} | {gain(av, bv)} | {np.nanmean(avx)*100:.1f} / {np.nanmean(bvx)*100:.1f} | {gain(avx, bvx)} | {gap(ao, bo, av, bv)} | {gap(ao, bo, avx, bvx)} |")
out = X + "/results/D3_leak_both_ways_snap.md"
open(out + ".tmp", "w").write("\n".join(L) + "\n"); os.replace(out + ".tmp", out); print("\n".join(L))
