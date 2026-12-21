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
    tex_bad = []
    for k in (2, 3, 9, 10, 76003, 99999):
        o = f(f="f", x="e", k=k)
        txt = o["problem"] + " " + o["solution"]
        if re.search(r"\^\d\d", txt) or "dx" in txt or "d e" not in txt.replace("\\,d{e}", "d e").replace("\\,de", "d e"):
            tex_bad.append(k)
    gen_low = getattr(f.generators["k"], "low", getattr(f.generators["k"], "min", None))
    k_domain_ok = gen_low is not None and gen_low >= 2
    lp = {}
    for k in (2, 3, 4, 5, 10, 20):
        N = 4000
        edges = np.linspace(1, k, N + 1)
        h = np.diff(edges)
        w = np.log(edges[1:] / edges[:-1])  # integral of 1/x over each cell
        res = linprog(-w, A_eq=[h], b_eq=[0], bounds=[(-1, 1)] * N, method="highs")
        lp[k] = (-res.fun, math.log((k + 1) ** 2 / (4 * k)))
    lp_ok = all(abs(a - b) < 2e-3 for a, b in lp.values())
    return {"cases": 59, "wrong": len(wrong) + (0 if lp_ok else 1) + len(tex_bad) + (0 if k_domain_ok else 1), "tex_issues_at_k": tex_bad, "k_domain_ok": k_domain_ok, "wrong_examples": wrong[:5], "lp_cross_check_ok": lp_ok,
            "lp": {str(k): [round(a, 5), round(b, 5)] for k, (a, b) in lp.items()}}


def check_g072(PV):  # 2015_A2: smallest odd prime factor of a_{5*num}
    f = PV["2015"]["A2"]
    a = [1, 2]
    for i in range(2, 520):
        a.append(4 * a[-1] - a[-2])
    odd_primes = [p for p in range(3, 2000) if all(p % q for q in range(2, int(p**0.5) + 1))]

    def spf(n):
        for p in odd_primes:
            if n % p == 0:
                return p
        return None

    def effective(num):
        m = max(num, 1)
        while math.gcd(m, 6) != 1:
            m += 1
        return m

    wrong, errs = [], []
    for num in range(0, 101):
        try:
            out = f(var_a="a", var_n="n", num=num)
        except Exception as e:  # noqa: BLE001
            errs.append((num, type(e).__name__))
            continue
        q, sol = out["problem"], out["solution"]
        m = re.search(r"factor of \$a_\{(\d+)\}\$", q)
        idx = int(m.group(1)) if m else None
        want = spf(a[idx]) if idx is not None else None
        if boxed(sol) != str(want):
            wrong.append((num, idx, boxed(sol), want))
        elif idx is not None and idx != 5 * effective(num):  # requested multiplier -> generated index
            wrong.append((num, idx, "index_mapping", 5 * effective(num)))
    all_k_ok = zero_idx_ok = True
    for p in [q for q in odd_primes if q < 181]:
        seq = [1, 2]
        while True:  # period of (a_n mod p) via the pair of consecutive terms returning to (1, 2)
            seq.append((4 * seq[-1] - seq[-2]) % p)
            if seq[-2] == 1 and seq[-1] == 2:
                break
        per = len(seq) - 2
        Lcm = per * 6 // math.gcd(per, 6)
        for n in range(1, 2 * Lcm + 1):
            if seq[n % per] % p == 0 and n % 2 == 1 and n % 3 != 0:
                zero_idx_ok = False  # a zero at an odd index not divisible by 3 would break the sentence in the solution
        for k in range(1, Lcm + 1):
            if math.gcd(k, 6) == 1 and seq[(5 * k) % per] % p == 0:
                all_k_ok = False
    sol7 = f(var_a="z", var_n="m", num=7)["solution"]
    sentence = "periodic modulo" in sol7 and "even or divisible by $3$" in sol7 and "smallest odd prime factor" in sol7
    names_ok = "$z_m$ is periodic" in sol7 and "a_n" not in sol7 and "a_{5k}" not in sol7
    hard403 = "k=403" in sol7 or "k = 403" in sol7
    wording = int(not (all_k_ok and zero_idx_ok and sentence and names_ok) or hard403)
    return {"cases": 101, "wrong": len(wrong) + len(errs), "exceptions": len(errs), "wrong_examples": wrong[:6],
            "no_odd_prime_below_181_divides_a_5k": all_k_ok, "zero_indices_even_or_div3": zero_idx_ok,
            "sentence_present": sentence, "variable_names_follow_draw": names_ok, "hardcoded_403_in_text": hard403,
            "wording_failures": wording}


def check_g047(PV):  # 1975_B5: sum_n f_n(p)/n! = e^{p e}, text uses f_{n+1}
    f = PV["1975"]["B5"]
    qtext = f(p=2)["problem"]
    ok_text = "f_{n+1}(x)" in qtext
    vals = {}
    for p in (1, 2, 3):
        s = sum(Fraction(k**n * p**k, math.factorial(k) * math.factorial(n)) for k in range(0, 70) for n in range(0, 60))
        vals[p] = (float(s), math.exp(p * math.e))
    ok_val = all(abs(a - b) / b < 1e-6 for a, b in vals.values())
    boxes_ok = all((boxed(f(p=p)["solution"]) or "").replace(" ", "") == ("e^{%de}" % p if p != 1 else "e^e") for p in (1, 2, 3, 7))
    return {"text_has_f_n_plus_1": ok_text, "value_matches_e^(p e)": ok_val, "generated_box_matches": boxes_ok, "wrong": 0 if ok_text and ok_val and boxes_ok else 1}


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


def check_g081(PV):  # 2018_B6: weighted-sum upper bound 2^M (1009/1024)^L
    f = PV["2018"]["B6"]
    out = f(S="T", length=100, total_sum=250)  # in sampling range; M = total_sum + length = 350
    q, sol = out["problem"], out["solution"]
    M, L = 350, 100
    S = (1, 2, 3, 4, 5, 6, 10)
    # exact count a(L, M) by DP; exact weight identity sum_n a(k,n) 2^-n = (1009/1024)^k for k = 1..8
    cnt = {0: 1}
    count = None
    ok_identity = True
    for k in range(1, L + 1):
        nxt = {}
        for n, v in cnt.items():
            for s_ in S:
                nxt[n + s_] = nxt.get(n + s_, 0) + v
        cnt = nxt
        if k <= 8:
            ok_identity &= sum(Fraction(v, 2**n) for n, v in cnt.items()) == Fraction(1009, 1024) ** k
    count = cnt.get(M, 0)
    bound = Fraction(2**M) * Fraction(1009, 1024) ** L
    box = (boxed(sol) or "").replace(" ", "")
    ok_q = ("$T$" in q and "|T|" in q and "weights" in q and "maximum possible cardinality" not in q and "smallest constant" not in q
            and "|S|" not in q)
    ok_box = box == "2^{350}\\cdot\\left(\\frac{2018}{2048}\\right)^{100}"
    ok_word = "maximum value" not in sol and "induction" not in sol and "weights $2^{-n}$" in sol
    ok = ok_q and ok_box and ok_word and ok_identity and count <= bound
    return {"question_ok": ok_q, "box": box, "box_ok": ok_box, "no_maximum_or_induction_wording": ok_word,
            "exact_count_a(100,350)_below_bound": bool(count <= bound), "weight_identity_k1..8": ok_identity, "wrong": 0 if ok else 1}


def check_g091(PV):  # 2021_B6: largest C with mu_n >= C (2/3)^n for all n = 1/4
    import numpy as np

    f = PV["2021"]["B6"]
    q = f(var_N="N", c_2021=7, var_X="X")["problem"]
    sol_text = f(var_N="N", c_2021=7, var_X="X")["solution"]
    ok_q = ("largest constant" in q and "smallest possible value" not in q and "consecutive triplets" in q
            and "|X_k - \\frac{1}{2}|" in sol_text.replace(" ", " ") and "c_2021" not in q)
    lo = getattr(PV["2021"]["B6"], "generators", {}).get("c_2021")
    ok_dom = getattr(lo, "low", getattr(lo, "min", 1)) >= 1 if lo is not None else True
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
            "wrong": 0 if ok_q and mono and abs(min(ratios) - 0.25) < 1e-6 and ok_dom and (boxed(f(var_N="N", c_2021=7, var_X="X")["solution"]) or "").replace(" ", "") == "\\frac{1}{4}" else 1}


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
    import hashlib
    res["source_sha256"] = {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted((Path(a.pkgroot) / "variations").glob("putnam*.py"))}
    hp = Path(a.pkgroot) / "patched_sha256.json"
    if hp.exists():
        man = json.loads(hp.read_text())
        res["patched_manifest_matches_sources"] = all(res["source_sha256"].get(k) == v for k, v in man.items())
    Path(a.out).write_text(json.dumps(res, indent=2, default=str) + "\n")
    print(json.dumps({k: (v.get("wrong") if isinstance(v, dict) else v) for k, v in res.items()}))
    if a.label == "after" and res.get("patched_manifest_matches_sources") is False:
        sys.exit(1)
    if a.label == "after" and any(isinstance(v, dict) and (v.get("wrong") != 0 or v.get("wording_failures")) for v in res.values() if isinstance(v, dict) and "wrong" in v):
        sys.exit(1)


if __name__ == "__main__":
    main()
