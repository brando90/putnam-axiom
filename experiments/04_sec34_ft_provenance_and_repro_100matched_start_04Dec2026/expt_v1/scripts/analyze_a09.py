"""A09 readouts per PREREG_AMENDMENT_09: probe paired bootstrap + exact McNemar vs A09-base; output stats per harness cell."""
import json, glob, sys, os, numpy as np
from math import comb
X = sys.argv[1]; PR = f"{X}/results/a09_probe"; EV = f"{X}/results/snap_eval_04Dec2026"
def load(c):
    fn = f"{PR}/{c}_probe.jsonl"
    return {r["id"]: r for r in map(json.loads, open(fn))} if os.path.exists(fn) else None
def mcn(n10, n01):
    n = n10 + n01; k = min(n10, n01)
    return 1.0 if n == 0 else min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)
B = load("A09-base"); ids = sorted(B); rng = np.random.default_rng(0)
b = np.array([B[i]["exact_match"] for i in ids], float)
out = {}
cells = ["A09_lr0-e1"] + [f"A09_{lr}-e{k}" for lr in ("lr1e-5", "lr5e-5", "lr2e-4") for k in (1, 3, 10)]
print("probe: cell acc | diff vs base [95% CI] | McNemar n10/n01 p | median tok | trunc% | boxed%")
for c in cells:
    A = load(c)
    if not A: print(c, "missing"); continue
    a = np.array([A[i]["exact_match"] for i in ids], float); d = a - b
    s = d[rng.integers(0, len(ids), (10000, len(ids)))].mean(1)
    n10 = int(((a == 1) & (b == 0)).sum()); n01 = int(((a == 0) & (b == 1)).sum())
    tok = [A[i]["n_tokens"] for i in ids]; tr = np.mean([A[i]["finish_reason"] == "length" for i in ids]) * 100
    bx = np.mean(["\\boxed" in A[i]["output"] for i in ids]) * 100
    out[c] = dict(acc=a.mean() * 100, diff=d.mean() * 100, ci=[np.percentile(s, 2.5) * 100, np.percentile(s, 97.5) * 100], n10=n10, n01=n01, p=mcn(n10, n01))
    print(f"{c:15s} {a.mean()*100:5.1f} | {d.mean()*100:+5.1f} [{out[c]['ci'][0]:+.1f}, {out[c]['ci'][1]:+.1f}] | {n10}/{n01} p={out[c]['p']:.3g} | {np.median(tok):.0f} | {tr:.0f} | {bx:.0f}")
print(f"base acc {b.mean()*100:.1f}")
print("\nharness/train-format output stats (originals, all seeds): cell median_tokens trunc% boxed%")
for c in ["base", "baseT"] + [x + s for x in cells for s in ("", "T")]:
    fs = sorted(glob.glob(f"{EV}/{c}_seed*.jsonl"))
    if not fs: continue
    rows = [json.loads(l) for f in fs for l in open(f)]
    rows = [r for r in rows if r.get("split", "original") in ("original", "org")]
    tk = [r.get("n_tokens", r.get("ntok", 0)) for r in rows]; tr = np.mean([r.get("finish_reason") == "length" for r in rows]) * 100
    bx = np.mean(["\\boxed" in r.get("output", "") for r in rows]) * 100
    print(f"{c:16s} {np.median(tk):6.0f} {tr:5.0f} {bx:5.0f}")
json.dump(out, open(f"{X}/results/a09_probe/ANALYSIS_A09_probe.json", "w"), indent=1)
