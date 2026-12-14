"""Paired comparison of two A10 cells (same arm), both ways for variations. Usage: a10_pair.py <dir> <arm> <nameA> <nameB> [...pairs]"""
import gzip, json, sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from leak import LEAK_PSHA
D, arm = sys.argv[1], sys.argv[2]; rng = np.random.default_rng(0)
def load(n):
    rows = [json.loads(l) for l in gzip.open(f"{D}/{n}__{arm}.jsonl.gz", "rt")]
    o, v, vx = {}, {}, {}
    for r in rows:
        if r["split"] == "org": o.setdefault(r["doc_id"], []).append(r["em"])
        else:
            v.setdefault(r["doc_id"], []).append(r["em"])
            vx.setdefault(r["doc_id"], []).append(np.nan if (r["vset"], r["psha"]) in LEAK_PSHA else r["em"])
    f = lambda d: np.array([np.nanmean(d[i]) if np.isfinite(d[i]).any() else np.nan for i in range(100)])
    return f(o), f(v), f(vx), len(rows)
def b(a, c):
    d = a - c; d = d[np.isfinite(d)]; s = d[rng.integers(0, len(d), (10000, len(d)))].mean(1)
    return f"{np.nanmean(a)*100:.1f} vs {np.nanmean(c)*100:.1f}: {d.mean()*100:+.1f} [{np.percentile(s,2.5)*100:+.1f}, {np.percentile(s,97.5)*100:+.1f}]"
def gap(ao, co, av, cv):
    do = ao - co; dv = (av - cv); dv = dv[np.isfinite(dv)]
    g = do[rng.integers(0, 100, (10000, 100))].mean(1) - dv[rng.integers(0, len(dv), (10000, len(dv)))].mean(1)
    return f"{(do.mean()-dv.mean())*100:+.1f} [{np.percentile(g,2.5)*100:+.1f}, {np.percentile(g,97.5)*100:+.1f}]"
args = sys.argv[3:]
for i in range(0, len(args), 2):
    A, B = args[i], args[i + 1]; ao, av, avx, na = load(A); bo, bv, bvx, nb = load(B)
    print(f"{A} vs {B} ({arm}; rows {na}/{nb}) | originals {b(ao, bo)} | variations all {b(av, bv)} | variations leak-excl {b(avx, bvx)} | gap all {gap(ao, bo, av, bv)} | gap leak-excl {gap(ao, bo, avx, bvx)}")
