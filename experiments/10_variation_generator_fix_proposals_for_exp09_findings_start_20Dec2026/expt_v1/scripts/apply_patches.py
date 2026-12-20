#!/usr/bin/env python3
"""Build PROPOSED generator fixes for seven Experiment 09 findings on a scratch copy of src/variations/.

Never edits ~/putnam-axiom/src/ or data/. Copies src/variations to --work, applies exact-string substitutions
(each must match exactly once), writes unified diffs to expt_v1/patches/ for human review.
Usage: python3 apply_patches.py --work /tmp/pa10_work
"""
from __future__ import annotations

import argparse
import difflib
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
SRC = REPO / "src" / "variations"
OUT = Path(__file__).resolve().parents[1] / "patches"


def sub(text: str, old: str, new: str, tag: str) -> str:
    n = text.count(old)
    if n != 1:
        sys.exit(f"[{tag}] expected exactly 1 match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def p_G045(t):  # 1973_A1: ill-posed 'lowest non-zero value of n'
    return sub(t, "find the lowest non-zero value of $n$.'",
               "find the largest value of $n$ for which this inequality is guaranteed for every such choice of points.'", "G045")


def p_G047(t):  # 1975_B5: recursion printed as f_n = x f_n' (contradicts n=0)
    return sub(t, "$f_n(x) = xf\\'_n(x)$ for $n = 0, 1, 2,", "$f_{{n+1}}(x) = xf\\'_n(x)$ for $n = 0, 1, 2,", "G047")


def p_G070(t):  # 2014_B2: val=int((k+1)/2) wrong for even k (switch point is (k+1)/2, answer log((k+1)^2/(4k)))
    t = sub(t, "    top = (int) ((k+1)/2)**2\n    val = (int) ((k + 1) / 2)\n",
            "    top = (k + 1) ** 2\n    k4 = 4 * k\n    val = str((k + 1) // 2) if (k + 1) % 2 == 0 else '{\\\\frac{%d}{2}}' % (k + 1)\n", "G070a")
    t = t.replace("\\\\log \\\\frac{{top}}{{k}}", "\\\\log \\\\frac{{top}}{{k4}}")
    assert t.count("{{top}}{{k4}}") == 2, "G070b"
    t = sub(t, "'{top}' : top, '{val}' : val}", "'{top}' : top, '{k4}' : k4, '{val}' : val}", "G070c")
    return t


def p_G072(t):  # 2015_A2: key 181 only valid for gcd(num,6)=1; hard-coded k=403 in text
    t = sub(t, "  num = num * 5\n",
            "  # Choose a positive multiplier coprime to 6; divisibility by a_5 = 362 and modular periods mod each odd prime below 181 give smallest odd prime factor 181.\n"
            "  num = max(int(num), 1)\n  while math.gcd(num, 6) != 1:\n    num += 1\n  k_mult = num\n  num = num * 5\n", "G072a")
    t = sub(t, "$k=403$", "$k={k_mult}$", "G072b")
    return sub(t, "and thus by $181$. The answer is",
               "and thus by $181$. For each odd prime $p<181$ the sequence $a_n \\\\bmod p$ is periodic and none of its terms $a_{{5k}}$ with $k$ coprime to $6$ is $0 \\\\bmod p$, so $181$ is the smallest odd prime factor. The answer is", "G072c")


def p_G081(t):  # 2018_B6 (revised after Codex review): ask for the weighted-sum upper bound, not an optimal constant
    t = sub(t, "Determine the maximum possible cardinality of $S$.'",
            "Using the weights $2^{{-s}}$ for the allowed entries $s$, find the upper bound on $|{S}|$ obtained by summing the weights of all sequences of this length.'", "G081a")
    return sub(t, "The case $k={length}, n={total_sum}$ yields the desired result with the maximum value being",
               "Equivalently, summing the weights gives $\\\\sum_n a(k,n)2^{{-n}} = (1009/1024)^k$, because $\\\\sum_s 2^{{-s}} = 1009/1024$. The case $k={length}, n={total_sum}$ yields the bound", "G081b")


def p_G091(t):  # 2021_B6: 'smallest possible value of mu' has no fixed answer; the proof gives mu_n >= (1/4)(2/3)^n with equality at n=0
    t = sub(t, "what is the smallest possible value of {var_mu}?'",
            "let ${var_mu}_n$ denote the corresponding expected value after $n$ trimming rounds starting from $3^n$ numbers. What is the largest constant $C$ such that ${var_mu}_n \\\\geq C \\\\left(\\\\frac{{2}}{{3}}\\\\right)^n$ for every $n = 0, 1, \\\\dots, {c_2021}$?'", "G091a")
    t = sub(t, "expected value of ${var_X}_k - \\\\frac{{1}}{{2}}$", "expected value of $|{var_X}_k - \\\\frac{{1}}{{2}}|$", "G091c")
    t = sub(t, "Partition the sequence into ${var_N}$ triplets", "Partition the sequence into ${var_N}$ consecutive triplets", "G091d")
    t = sub(t, "'var_N' : generators.RandomVariable('upper'),\n        'c_2021' : generators.RandomInt(0,100000),",
            "'var_N' : generators.RandomVariable('upper'),\n        'c_2021' : generators.RandomInt(1,100000),", "G091e")
    return sub(t, "The minimum value of {var_mu} is \\\\boxed{{\\\\frac{{1}}{{4}} \\\\left( \\\\frac{{2}}{{3}} \\\\right)^{{{c_2021}}}}}.'",
               "Hence ${var_mu}_n \\\\left(\\\\frac{{3}}{{2}}\\\\right)^n$ is nondecreasing in $n$ with value $\\\\frac{{1}}{{4}}$ at $n=0$, so the largest constant is $C = \\\\boxed{{\\\\frac{{1}}{{4}}}}$.'", "G091b")


def p_G092(t):  # 2023_A1: strict inequality (> c) needs <=, off by one when c is a square pyramidal number
    return sub(t, "while g(n_ans) < c_2023:", "while g(n_ans) <= c_2023:", "G092")


PATCHES = {
    "putnam1973.py": p_G045, "putnam1975.py": p_G047, "putnam2014.py": p_G070,
    "putnam2015.py": p_G072, "putnam2018.py": p_G081, "putnam2021.py": p_G091, "putnam2023.py": p_G092,
}


def resolve_2022(t: str) -> str:
    """Resolve the unresolved merge conflict by keeping the HEAD side (round()-based k_sqrt, k_frac)."""
    out, mode = [], "plain"
    for line in t.splitlines(keepends=True):
        if line.startswith("<<<<<<< "):
            mode = "head"
        elif line.startswith("=======") and mode == "head":
            mode = "theirs"
        elif line.startswith(">>>>>>> ") and mode == "theirs":
            mode = "plain"
        elif mode in ("plain", "head"):
            out.append(line)
    return "".join(out)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    a = ap.parse_args()
    work = Path(a.work)
    if work.exists():
        shutil.rmtree(work)
    shutil.copytree(SRC, work / "variations", ignore=shutil.ignore_patterns("__pycache__"))
    OUT.mkdir(parents=True, exist_ok=True)
    for name, fn in PATCHES.items():
        p = work / "variations" / name
        before = p.read_text(encoding="utf-8")
        after = fn(before)
        if name == "putnam2015.py" and "import math" not in after:
            after = "import math\n" + after
        p.write_text(after, encoding="utf-8")
        (OUT / f"{name}.diff").write_text("".join(difflib.unified_diff(
            before.splitlines(True), after.splitlines(True), f"a/src/variations/{name}", f"b/src/variations/{name}")), encoding="utf-8")
    p = work / "variations" / "putnam2022.py"
    before = p.read_text(encoding="utf-8")
    after = resolve_2022(before)
    p.write_text(after, encoding="utf-8")
    (OUT / "putnam2022.py.diff").write_text("".join(difflib.unified_diff(
        before.splitlines(True), after.splitlines(True), "a/src/variations/putnam2022.py", "b/src/variations/putnam2022.py")), encoding="utf-8")
    print("patched", len(PATCHES) + 1, "modules into", work)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
