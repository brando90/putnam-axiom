#!/usr/bin/env python3
"""Independent oracle checks of the seven generator fixes. Pure CPU, no model calls.
Usage: python3 verify_patches.py --pkgroot <dir containing variations/> --label before|after --out results.json
Requires Python 3.12 (PEP 701 f-strings in putnam1947.py), numpy, sympy, scipy.
"""
from __future__ import annotations

import argparse
import itertools
import json
import math
import re
import sys
from fractions import Fraction
from pathlib import Path


def boxed(s: str):
    i = s.rfind("\\boxed{")
    if i < 0:
        return None
    j, depth = i + 7, 1
    while j < len(s) and depth:
        depth += {"{": 1, "}": -1}.get(s[j], 0)
        j += 1
    return s[i + 7 : j - 1]


def run(pkgroot: str):
    sys.path.insert(0, pkgroot)
    from variations.utils import PUTNAM_VARIATIONS as PV  # noqa: E402
    import importlib

    for mod in ("putnam1973", "putnam1975", "putnam2014", "putnam2015", "putnam2018", "putnam2021", "putnam2023"):
        importlib.import_module(f"variations.{mod}")
    return PV


def check_g092(PV):  # 2023_A1: least n with n(n+1)(2n+1)/6 > c
    f = PV["2023"]["A1"]
    bad = []
    for c in range(1, 3001):
        want = next(n for n in itertools.count(1) if n * (n + 1) * (2 * n + 1) // 6 > c)
        got = boxed(f(n="n", x="x", f="f", c_2023=c)["solution"])
        if got != str(want):
            bad.append(c)
    return {"cases": 3000, "wrong": len(bad), "wrong_examples": bad[:8]}


def check_g070(PV):  # 2014_B2: max = log((k+1)^2/(4k)); LP cross-check
    import numpy as np
    from scipy.optimize import linprog

    f = PV["2014"]["B2"]
    wrong = []
    for k in range(2, 61):
        got = boxed(f(f="f", x="x", k=k)["solution"])
        m = re.fullmatch(r"\\log\s*\\frac\{(\d+)\}\{(\d+)\}", (got or "").replace(" ", "").replace("\\log\\frac", "\\log \\frac")) or re.fullmatch(r"\\log\\frac\{(\d+)\}\{(\d+)\}", (got or "").replace(" ", ""))
        want = math.log((k + 1) ** 2 / (4 * k))
        if m is None or abs(math.log(int(m.group(1)) / int(m.group(2))) - want) > 1e-9:
            wrong.append((k, got))
    lp = {}
    for k in (2, 3, 4, 5, 10, 20):
        N = 4000
        edges = np.linspace(1, k, N + 1)
        h = np.diff(edges)
        w = np.log(edges[1:] / edges[:-1])  # integral of 1/x over each cell
        res = linprog(-w, A_eq=[h], b_eq=[0], bounds=[(-1, 1)] * N, method="highs")
        lp[k] = (-res.fun, math.log((k + 1) ** 2 / (4 * k)))
    lp_ok = all(abs(a - b) < 2e-3 for a, b in lp.values())
    return {"cases": 59, "wrong": len(wrong), "wrong_examples": wrong[:5], "lp_cross_check_ok": lp_ok,
            "lp": {str(k): [round(a, 5), round(b, 5)] for k, (a, b) in lp.items()}}


def check_g072(PV):  # 2015_A2: smallest odd prime factor of a_{5*num}
    f = PV["2015"]["A2"]
    a = [1, 2]
    for i in range(2, 520):
        a.append(4 * a[-1] - a[-2])
    odd_primes = [p for p in range(3, 400) if all(p % q for q in range(2, int(p**0.5) + 1))]

    def spf(n):
        for p in odd_primes:
            if n % p == 0:
                return p
        return None

    wrong, errs = [], []
    for num in range(0, 101):
        try:
            sol = f(var_a="a", var_n="n", num=num)["solution"]
        except Exception as e:  # noqa: BLE001
            errs.append((num, type(e).__name__))
            continue
        q = f(var_a="a", var_n="n", num=num)["problem"]
        m = re.search(r"factor of \$a_\{(\d+)\}\$", q)
        idx = int(m.group(1)) if m else None
        want = spf(a[idx]) if idx is not None else None
        if boxed(sol) != str(want):
            wrong.append((num, idx, boxed(sol), want))
    return {"cases": 101, "wrong": len(wrong), "exceptions": len(errs), "wrong_examples": wrong[:6],
            "hardcoded_403_in_text": "k=403" in f(var_a="a", var_n="n", num=7)["solution"] or "k = 403" in f(var_a="a", var_n="n", num=7)["solution"]}


def check_g047(PV):  # 1975_B5: sum_n f_n(p)/n! = e^{p e}, text uses f_{n+1}
    f = PV["1975"]["B5"]
    qtext = f(p=2)["problem"]
    ok_text = "f_{n+1}(x)" in qtext
    vals = {}
    for p in (1, 2, 3):
        s = sum(Fraction(k**n * p**k, math.factorial(k) * math.factorial(n)) for k in range(0, 70) for n in range(0, 60))
        vals[p] = (float(s), math.exp(p * math.e))
    ok_val = all(abs(a - b) / b < 1e-6 for a, b in vals.values())
    return {"text_has_f_n_plus_1": ok_text, "value_matches_e^(p e)": ok_val, "wrong": 0 if ok_text and ok_val else 1}


def check_g045(PV):  # 1973_A1: min area ratio 1/4
    f = PV["1973"]["A1"]
    q = f(A="A", B="B", C="C", X="X", Y="Y", Z="Z")["problem"]
    A, B, C = (0.0, 0.0), (1.0, 0.0), (0.2, 0.9)

    def pt(P, Q, t):
        return (P[0] + t * (Q[0] - P[0]), P[1] + t * (Q[1] - P[1]))

    def area(P, Q, R):
        return abs((Q[0] - P[0]) * (R[1] - P[1]) - (R[0] - P[0]) * (Q[1] - P[1])) / 2

    tot, best = area(A, B, C), 9
    g = [i / 40 for i in range(0, 21)]
    for x, y, z in itertools.product(g, g, g):
        best = min(best, area(pt(B, C, x), pt(C, A, y), pt(A, B, z)) / tot)
    ans = boxed(f(A="A", B="B", C="C", X="X", Y="Y", Z="Z")["solution"])
    ans = None if ans is None else ans.replace("\\frac14", "\\frac{1}{4}")
    ok_q = "largest value" in q and "lowest non-zero" not in q
    return {"min_ratio_grid": round(best, 6), "key": ans, "question_fixed": ok_q, "wrong": 0 if ok_q and abs(best - 0.25) < 1e-9 and ans == "\\frac{1}{4}" else 1}


def check_g081(PV):  # 2018_B6: smallest c with a(k,n) <= 2^n c^k is 1009/1024
    f = PV["2018"]["B6"]
    out = f(S="S", length=7, total_sum=11)
    q = out["problem"]
    ok_q = "smallest constant" in q and "maximum possible cardinality" not in q
    import numpy as np

    S = (1, 2, 3, 4, 5, 6, 10)
    K = 2000
    v = np.zeros(10 * K + 12)
    v[0] = 1.0  # v[n] = a(k, n) / 2^n, scaled so values stay <= (1009/1024)^k
    for k in range(1, K + 1):
        w = np.zeros_like(v)
        for s_ in S:
            w[s_:] += v[:-s_] * 0.5**s_
        v = w
    k_root = float(np.exp(np.log(v.max()) / K))
    c = 1009 / 1024
    return {"question_fixed": ok_q, "max_over_n_of_(a(2000,n)/2^n)^(1/2000)": round(k_root, 6), "c": round(c, 6),
            "bound_holds_strictly": k_root < c, "tight_within_1.5pct": k_root > 0.985 * c, "wrong": 0 if ok_q and k_root < c and k_root > 0.985 * c else 1}


def check_g091(PV):  # 2021_B6: largest C with mu_n >= C (2/3)^n for all n = 1/4
    import numpy as np

    f = PV["2021"]["B6"]
    q = f(var_N="N", c_2021=7, var_X="X")["problem"]
    ok_q = "largest constant" in q and "smallest possible value" not in q
    x = np.linspace(0, 0.5, 400001)
    F = x.copy()
    ratios = []
    for k in range(0, 25):
        mu = 2 * np.trapezoid(F, x)
        ratios.append(mu * 1.5**k)
        F = 3 * F**2 - 2 * F**3
    mono = all(r2 >= r1 - 1e-9 for r1, r2 in zip(ratios, ratios[1:]))
    return {"question_fixed": ok_q, "min_ratio": round(min(ratios), 6), "nondecreasing": mono,
            "key": boxed(f(var_N="N", c_2021=7, var_X="X")["solution"]) if boxed(f(var_N="N", c_2021=7, var_X="X")["solution"]) else None,
            "wrong": 0 if ok_q and mono and abs(min(ratios) - 0.25) < 1e-6 and (boxed(f(var_N="N", c_2021=7, var_X="X")["solution"]) or "").replace(" ", "") == "\\frac{1}{4}" else 1}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pkgroot", required=True)
    ap.add_argument("--label", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    PV = run(a.pkgroot)
    res = {"label": a.label, "pkgroot": a.pkgroot}
    for name, fn in [("G045_1973_A1", check_g045), ("G047_1975_B5", check_g047), ("G070_2014_B2", check_g070),
                     ("G072_2015_A2", check_g072), ("G081_2018_B6", check_g081), ("G091_2021_B6", check_g091),
                     ("G092_2023_A1", check_g092)]:
        try:
            res[name] = fn(PV)
        except Exception as e:  # noqa: BLE001
            res[name] = {"error": f"{type(e).__name__}: {e}", "wrong": -1}
    Path(a.out).write_text(json.dumps(res, indent=2, default=str) + "\n")
    print(json.dumps({k: (v.get("wrong") if isinstance(v, dict) else v) for k, v in res.items()}))


if __name__ == "__main__":
    main()
