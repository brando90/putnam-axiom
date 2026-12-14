#!/usr/bin/env python3
"""SNAP 12-04-2026: paired analysis of base vs fine-tuned cells (PREREG_snap_run_04Dec2026.md)."""
from __future__ import annotations

import argparse
import json
import random
from collections import defaultdict
from pathlib import Path

PUB = {"orig_before": 23, "var_before": 12, "orig_after": 80, "var_after": 33, "gap": 36}


def load(cell_dir: Path, cell: str):
    per = defaultdict(lambda: defaultdict(list))  # split -> id -> [em per seed]
    seeds = defaultdict(lambda: defaultdict(int))
    for f in sorted(cell_dir.glob(f"{cell}_seed*.jsonl")):
        for line in f.open():
            r = json.loads(line)
            per[r["split"]][r["id"]].append(r["exact_match"])
            seeds[r["seed"]][r["split"]] += r["exact_match"]
    return per, {int(k): dict(v) for k, v in seeds.items()}


def boot(fn, ids, draws=10000, seed=0):
    rng = random.Random(seed)
    point = fn(ids)
    s = sorted(fn([ids[rng.randrange(len(ids))] for _ in ids]) for _ in range(draws))
    lo, hi = s[int(0.025 * draws)], s[min(draws - 1, int(0.975 * draws))]
    tail = sum(1 for x in s if (x <= 0 if point >= 0 else x >= 0)) / draws
    return {"point": point, "ci95": [lo, hi], "p_two_sided_boot_eq0": min(1.0, 2 * tail)}


def mcnemar(a, b):
    """Exact two-sided McNemar on paired 0/1 lists. Null: P(a=1,b=0) = P(a=0,b=1)."""
    import math
    n10 = sum(1 for x, y in zip(a, b) if x == 1 and y == 0)
    n01 = sum(1 for x, y in zip(a, b) if x == 0 and y == 1)
    n = n10 + n01
    if n == 0:
        return {"n10": 0, "n01": 0, "p_two_sided": 1.0}
    k = min(n10, n01)
    return {"n10": n10, "n01": n01, "p_two_sided": min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)}


def maj(xs):
    return int(sum(xs) * 2 > len(xs))


def m(xs):
    return sum(xs) / len(xs)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", type=Path, required=True)
    ap.add_argument("--base", default="base")
    ap.add_argument("--after", nargs="+", default=["LC-conv", "LC-ep5", "MC-conv", "MC-ep5"])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    cells = {c: load(a.dir, c) for c in [a.base] + a.after if list(a.dir.glob(f"{c}_seed*.jsonl"))}
    rep = {"published": PUB, "cells": {}, "gaps": {}, "L_vs_M": {}}
    for c, (per, seeds) in cells.items():
        entry = {"per_seed_counts": seeds}
        for split in ("original", "variation"):
            ids = sorted(per[split])
            vals = {i: m(per[split][i]) for i in ids}
            b = boot(lambda s: 100 * m([vals[i] for i in s]), ids)
            entry[split] = {"n_items": len(ids), "n_seeds": len(next(iter(per[split].values()))), "acc_mean_pct": b["point"], "ci95_pct": b["ci95"]}
        rep["cells"][c] = entry
    if a.base in cells:
        bper = cells[a.base][0]
        for c in a.after:
            if c not in cells:
                continue
            aper = cells[c][0]
            ids = sorted(set(bper["original"]) & set(bper["variation"]) & set(aper["original"]) & set(aper["variation"]))
            f = {s: {k: {i: m(d[s][i]) for i in ids} for k, d in (("b", bper), ("a", aper))} for s in ("original", "variation")}
            def gap(sub):
                return 100 * m([(f["original"]["a"][i] - f["original"]["b"][i]) - (f["variation"]["a"][i] - f["variation"]["b"][i]) for i in sub])
            g = boot(gap, ids)
            ob, vb = rep["cells"][a.base]["original"]["acc_mean_pct"], rep["cells"][a.base]["variation"]["acc_mean_pct"]
            oa, va = rep["cells"][c]["original"]["acc_mean_pct"], rep["cells"][c]["variation"]["acc_mean_pct"]
            approx = all(abs(x - PUB[k]) <= 8 for x, k in ((ob, "orig_before"), (vb, "var_before"), (oa, "orig_after"), (va, "var_after"))) and abs(g["point"] - 36) <= 10
            directional = (va - vb) > 0 and (oa - ob) > (va - vb) and g["point"] > 0
            gains = {s_: boot(lambda sub, s_=s_: 100 * m([f[s_]["a"][i] - f[s_]["b"][i] for i in sub]), ids) for s_ in ("original", "variation")}
            mc = {s_: mcnemar([maj(aper[s_][i]) for i in ids], [maj(bper[s_][i]) for i in ids]) for s_ in ("original", "variation")}
            gp = rep["cells"][c]["original"]["acc_mean_pct"] - ob - (va - vb)
            assert abs(gp - g["point"]) < 1e-6 or len(ids) != 100, (gp, g["point"])  # QA r1 consistency check
            rep["gaps"][c] = {"n_paired_ids": len(ids), "complete_100x3": len(ids) == 100 and all(
                                  rep["cells"][k][s]["n_items"] == 100 and rep["cells"][k][s]["n_seeds"] == 3 for k in (a.base, c) for s in ("original", "variation")), "orig_gain_pp": oa - ob, "var_gain_pp": va - vb, "gap": g,
                              "gain_bootstrap": gains, "mcnemar_after_vs_before_seed_majority_within_split": mc,
                              "criterion_approx_numerical": approx,
                              "criterion_directional": directional,
                              "directional_ci_supported": directional and g["ci95"][0] > 0}
    mref = "MC-conv" if "MC-conv" in cells else "M-ep10"
    for c in [x for x in a.after if x.startswith("L") and x in cells]:
        if mref not in cells:
            break
        out = {}
        for s in ("original", "variation"):
            L, M = cells[c][0][s], cells[mref][0][s]
            ids = sorted(set(L) & set(M))
            out[s] = boot(lambda sub: 100 * m([m(L[i]) - m(M[i]) for i in sub]), ids)
        mo = rep["cells"][mref]["original"]["acc_mean_pct"]
        lo = rep["cells"][c]["original"]["acc_mean_pct"]
        out["prereg_supported"] = out["original"]["ci95"][0] > 0 and mo <= 40 and lo >= 60
        out["prereg_partial"] = out["original"]["ci95"][0] > 0 and not out["prereg_supported"]  # QA r1: exclusive
        rep["L_vs_M"][c] = out
    a.out.write_text(json.dumps(rep, indent=2) + "\n")
    print(json.dumps(rep, indent=2))


if __name__ == "__main__":
    main()
