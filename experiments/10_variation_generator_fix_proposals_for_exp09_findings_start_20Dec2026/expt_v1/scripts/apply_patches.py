#!/usr/bin/env python3
"""Build PROPOSED generator fixes for seven Experiment 09 findings on a scratch copy of src/variations/.

Never edits ~/putnam-axiom/src/ or data/. Copies src/variations to --work, applies exact-string substitutions
(each must match exactly once), writes unified diffs to expt_v1/patches/ for human review.
Usage: python3 apply_patches.py --work /tmp/pa10_work [--include-2022]
`--work` must not exist, or must be a scratch folder named pa10_* under the temp directory (it is deleted and rebuilt).
By default putnam2022.py is left untouched (it stays excluded in the repo tests); --include-2022 also applies the
merge-conflict resolution, which only makes the file compile and is not recommended for landing.
"""
from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import shutil
import sys
import tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[4]
SRC = REPO / "src" / "variations"
OUT = Path(__file__).resolve().parents[1] / "patches"


def sub(text: str, old: str, new: str, tag: str) -> str:
    n = text.count(old)
    if n != 1:
        sys.exit(f"[{tag}] expected exactly 1 match, found {n}: {old[:80]!r}")
    return text.replace(old, new)


def region(text: str, start_marker: str):
    """Return (start, end) of the function that begins at start_marker (up to the next top-level decorator)."""
    s = text.index(start_marker)
    e = text.find("\n@variation", s)
    return s, (len(text) if e < 0 else e)


def p_G045(t):  # 1973_A1: ill-posed 'lowest non-zero value of n'
    t = sub(t, "find the lowest non-zero value of $n$.'",
            "find the largest value of $n$ for which this inequality is guaranteed for every such choice of points.'", "G045a")
    return sub(t, "This gives us \\\\boxed{{\\\\frac{1}{4}}}.", "This gives us $\\\\boxed{{\\\\frac{1}{4}}}$.", "G045b")


def p_G047(t):  # 1975_B5: recursion printed as f_n = x f_n' (contradicts n=0); 'all terms positive' is false at k = 0
    t = sub(t, "$f_n(x) = xf\\'_n(x)$ for $n = 0, 1, 2,", "$f_{{n+1}}(x) = xf\\'_n(x)$ for $n = 0, 1, 2,", "G047a")
    t = sub(t, "since all terms are positive", "since all terms are nonnegative", "G047b")
    return sub(t, "Find \\\\sum_{{n=0}}^\\\\infty \\\\frac{{f_n({p})}}{{n!}} in terms of e.'", "Find $\\\\sum_{{n=0}}^\\\\infty \\\\frac{{f_n({p})}}{{n!}}$ in terms of $e$.'", "G047c")


def p_G070(t):  # 2014_B2: val=int((k+1)/2) wrong for even k; keep TeX braces around substituted limits; stale dx; k=1 crash
    s, e = region(t, "def putnam_2014b2(")
    f = t[s:e]
    f = sub(f, "    top = (int) ((k+1)/2)**2\n    val = (int) ((k + 1) / 2)\n",
            "    g = math.gcd((k + 1) ** 2, 4 * k)\n    top = (k + 1) ** 2 // g\n    k4 = 4 * k // g\n"
            "    val = '{%d}' % ((k + 1) // 2) if (k + 1) % 2 == 0 else '{\\\\frac{%d}{2}}' % (k + 1)\n", "G070a")
    f = f.replace("\\\\log \\\\frac{{top}}{{k}}", "\\\\log \\\\frac{{top}}{{k4}}")
    assert f.count("{{top}}{{k4}}") == 2, "G070b"
    assert f.count("'{k}' : k") == 2, "G070c"
    f = f.replace("'{k}' : k", "'{k}' : kb")
    f = sub(f, "    assert k > 1, f'Error: k = {k} must be a positive integer greater than 1.'\n",
            "    assert k > 1, f'Error: k = {k} must be a positive integer greater than 1.'\n    kb = '{%d}' % k\n", "G070g")
    f = sub(f, "'{top}' : top, '{val}' : val}", "'{top}' : top, '{k4}' : k4, '{val}' : val}", "G070d")
    f = sub(f, "\\\\,dx &", "\\\\,d{x} &", "G070e")
    t = t[:s] + f + t[e:]
    return sub(t, "'x': generators.RandomVariable('lower'),\n        'k': generators.RandomInt(1, 100_000)",
               "'x': generators.RandomVariable('lower'),\n        'k': generators.RandomInt(2, 100_000)", "G070f")


def p_G072(t):  # 2015_A2: key 181 only valid for gcd(num,6)=1; hard-coded k=403 and sequence name in text
    t = sub(t, "  num = num * 5\n",
            "  # Choose a positive multiplier coprime to 6; the modular argument in the solution gives smallest odd prime factor 181.\n"
            "  num = max(int(num), 1)\n  while math.gcd(num, 6) != 1:\n    num += 1\n  k_mult = num\n  num = num * 5\n", "G072a")
    t = sub(t, "$k=403$", "$k={k_mult}$", "G072b")
    return sub(t, "and thus by $181$. The answer is",
               "and thus by $181$. For each odd prime $p<181$ the sequence ${var_a}_{var_n}$ is periodic modulo $p$, and every index ${var_n}$ "
               "with $p \\\\mid {var_a}_{var_n}$ is even or divisible by $3$ (checked over a full period), whereas ${var_n}=5k$ with $k$ coprime "
               "to $6$ is odd and not divisible by $3$. Hence no odd prime below $181$ divides ${var_a}_{{5k}}$, and $181$ is the smallest odd "
               "prime factor. The answer is", "G072c")


_G081_PROOF = (
    "Since every term lies in $\\\\{{1,2,3,4,5,6,10\\\\}}$ and $2^{{-1}}+2^{{-2}}+2^{{-3}}+2^{{-4}}+2^{{-5}}+2^{{-6}}+2^{{-10}} = "
    "\\\\frac{{1009}}{{1024}}$, summing the weights $2^{{-n}}$ of all sequences of length $k$ gives $\\\\sum_n a(k,n)2^{{-n}} = "
    "\\\\left(\\\\frac{{1009}}{{1024}}\\\\right)^k$. A single term of this sum is at most the total, so $a(k,n) \\\\leq 2^n "
    "\\\\left(\\\\frac{{1009}}{{1024}}\\\\right)^k = 2^n \\\\left(\\\\frac{{2018}}{{2048}}\\\\right)^k$, and the inequality is strict for $k \\\\geq 1$ "
    "because other sums also occur. "
)


def p_G081(t):  # 2018_B6: ask for the weighted-sum upper bound; replace the induction (empty-sequence base case) with the weight identity
    t = sub(t, "Determine the maximum possible cardinality of $S$.'",
            "Using the weights $2^{{-s}}$ for the allowed entries $s$, find the upper bound on $|{S}|$ obtained by summing the weights of all sequences of this length.'", "G081a")
    a = t.index("    functional_ans : str = f'Let $a(k,n)$ denote")  # active copy; the commented-out copy starts with '#'
    i = t.index("We prove that", a)
    end_marker = "where we used directly the induction hypothesis to obtain the inequality on the second line. "
    j = t.index(end_marker, i) + len(end_marker)
    t = t[:i] + _G081_PROOF + t[j:]
    t = sub(t, "The case $k={length}, n={total_sum}$ yields the desired result with the maximum value being",
            "The case $k={length}, n={total_sum}$ yields the bound", "G081b")
    k = t.index("yields the bound", a)
    b1 = t.index("\\\\boxed{{", k)
    t = t[:b1] + "$" + t[b1:]
    e = t.index("}}}}.'", b1)
    return t[:e] + "}}}}$.'" + t[e + len("}}}}.'"):]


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
    t = sub(t, "while g(n_ans) < c_2023:", "while g(n_ans) <= c_2023:", "G092a")
    return sub(t, "|f_{n}''(0)| = ", "|{f}_{n}''(0)| = ", "G092b")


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


def safe_scratch(work: Path) -> None:
    tmp = Path(tempfile.gettempdir()).resolve()
    real = work.resolve()
    ok = real.name.startswith("pa10_") and (tmp in real.parents or Path("/tmp").resolve() in real.parents)
    if not ok:
        sys.exit(f"refusing to delete {work}: --work must be absent or a pa10_* folder under {tmp}")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--work", required=True)
    ap.add_argument("--include-2022", action="store_true")
    a = ap.parse_args()
    work = Path(a.work)
    if work.exists():
        safe_scratch(work)
        shutil.rmtree(work)
    shutil.copytree(SRC, work / "variations", ignore=shutil.ignore_patterns("__pycache__"))
    OUT.mkdir(parents=True, exist_ok=True)
    hashes = {}
    for name, fn in PATCHES.items():
        p = work / "variations" / name
        before = p.read_text(encoding="utf-8")
        after = fn(before)
        if name == "putnam2015.py" and "import math" not in after:
            after = "import math\n" + after
        p.write_text(after, encoding="utf-8")
        hashes[name] = hashlib.sha256(after.encode()).hexdigest()
        (OUT / f"{name}.diff").write_text("".join(difflib.unified_diff(
            before.splitlines(True), after.splitlines(True), f"a/src/variations/{name}", f"b/src/variations/{name}")), encoding="utf-8")
    p = work / "variations" / "putnam2022.py"
    before = p.read_text(encoding="utf-8")
    after = resolve_2022(before)
    (OUT / "putnam2022.py.diff").write_text("".join(difflib.unified_diff(
        before.splitlines(True), after.splitlines(True), "a/src/variations/putnam2022.py", "b/src/variations/putnam2022.py")), encoding="utf-8")
    if a.include_2022:
        p.write_text(after, encoding="utf-8")
        hashes["putnam2022.py"] = hashlib.sha256(after.encode()).hexdigest()
    (work / "patched_sha256.json").write_text(json.dumps(hashes, indent=1) + "\n")
    print("patched", len(PATCHES) + (1 if a.include_2022 else 0), "modules into", work)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
