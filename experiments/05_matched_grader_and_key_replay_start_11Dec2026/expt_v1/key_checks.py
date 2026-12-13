"""Check draft values against independently computed quantities, without running either grader."""
import datetime
from fractions import Fraction
import json
import math
from pathlib import Path
import re

import sympy as sp
from sympy.parsing.latex import parse_latex

import replay as r


def boxed(row):
    # Select the last box without the grader or either answer normalizer.
    after = row["solution"].rsplit(r"\boxed{", 1)[1]
    depth = 1
    for i, ch in enumerate(after):
        depth += (ch == "{") - (ch == "}")
        if depth == 0:
            return after[:i]
    raise ValueError("Missing closing brace")


def repunit_count(bound):
    # A repunit R_j times 10^k is divisible by bound exactly when k covers
    # all factors of 2 and 5 and 10^j = 1 mod 9*(remaining coprime part).
    factors = sp.factorint(bound)
    zeros = max(factors.pop(2, 0), factors.pop(5, 0))
    residue = math.prod(p ** m for p, m in factors.items())
    period = int(sp.n_order(10, 9 * residue))
    groups = (bound - zeros) // period
    return groups * (bound - zeros + 1) - period * groups * (groups + 1) // 2


def grasshopper(target):
    # Each jump changes x+y by at most seven, and always by an odd number.
    steps = 2 * math.ceil(target / 7)
    axial = 7 * steps // 2 - target
    first = target - 3 * (steps - axial)
    second = steps - first - axial
    assert min(first, second, axial) >= 0
    assert 3 * first + 4 * second + 5 * axial == target == 4 * first + 3 * second
    return steps


def check_rows(destination):
    old = json.loads(r.source(r.VAR + "/test.json"))
    draft = json.loads(r.source(r.VAR + "/test.json", r.DRAFT))
    orig = {"O:" + x["id"]: x for x in json.loads(r.source(r.ORIG, r.DRAFT))}
    checked = {}

    def confirm(key, expected):
        row = draft[key] if isinstance(key, int) else orig[key]
        value = parse_latex(boxed(row), strict=True)
        assert sp.simplify(value - expected) == 0, (key, value, expected)
        label = f"V:{key:03d}" if isinstance(key, int) else key
        checked[label] = str(expected)

    for i in range(60, 65):
        letters = draft[i]["problem"].split(" are distinct")[0].split(", ")
        assert len(set(letters)) == 4
        confirm(i, sum(map(sp.Symbol, letters)))
    for i in [*range(80, 85), "O:1950_9"]:
        q = (draft[i] if isinstance(i, int) else orig[i])["problem"]
        day = int(re.search(r"December (\d+)", q)[1]) if "December " in q else 25
        count = sum(datetime.date(y, 12, day).weekday() == 2 for y in range(2000, 2400))
        confirm(i, sp.Rational(count, 400))
    for i in range(145, 150):
        side = int(re.search(r"side (\d+)", draft[i]["problem"])[1])
        confirm(i, 4 * side ** 2)
        assert int(boxed(old[i])) < 4 * side ** 2
    for i in range(195, 200):
        middle = re.search(r"([a-z]) > ([a-z]) > ([a-z])", draft[i]["problem"])[2]
        assert boxed(draft[i]) == middle
        checked[f"V:{i:03d}"] = middle
    for i in range(260, 265):
        base = int(re.search(r"base (\d+)", draft[i]["problem"])[1])
        assert not sp.isprime(base ** 2 + 1)
        confirm(i, 0)
    for i in range(275, 280):
        a, b = map(int, re.search(r"(\d+)x - (\d+)x\^3", draft[i]["problem"]).groups())
        confirm(i, sp.Rational(a, 3) * sp.sqrt(sp.Rational(2 * a, 3 * b)))
    for i in range(300, 305):
        radius, height = map(int, re.search(r"radius (\d+) and height (\d+)", draft[i]["problem"]).groups())
        confirm(i, radius * height / (radius + height / sp.sqrt(2)))
    for i in range(310, 315):
        area = int(re.search(r"area of (\d+)", draft[i]["problem"])[1])
        confirm(i, area * (7 - 3 * sp.sqrt(5)) / 4)
    for i in [*range(385, 390), "O:2018_A1"]:
        confirm(i, 1)
    assert Fraction(1, 1009) + Fraction(1, 2018) == Fraction(3, 2018)
    for i in (425, 427, 429):
        number = int(re.search(r"multiple of (\d+)", draft[i]["problem"])[1])
        confirm(i, repunit_count(number))
    for i in (436, 437):
        target = int(re.search(r"coordinates \$\((\d+),", draft[i]["problem"])[1])
        confirm(i, grasshopper(target))
    for i in [*range(455, 460), "O:2021_B6"]:
        confirm(i, sp.Rational(1, 4))
    for i in range(495, 500):
        letter = re.search(r"([a-z]) \\geq 2", draft[i]["problem"])[1]
        confirm(i, (2 * sp.Symbol(letter) + 2) / 3)
    # q=1..n, conditional on Bob winning for all q. Check the changed variable.
    for i, variable in zip([*range(480, 485), "O:2023_A6"], "dmxohn"):
        n = sp.Symbol(variable)
        confirm(i, n * (n + 1) / 2)

    # Direct enumeration and integer recurrence checks for original-only items.
    assert next(k*k for k in range(1, 40) if len(set(str(k*k)[-3:])) == 1 and k*k >= 100) == 1444
    assert not any((i*i) % 10000 in {1111*d for d in range(1, 10)} for i in range(10000))
    assert boxed(orig["O:1970_A3"]) == "(3, 1444)"
    checked["O:1970_A3"] = "(3, 1444)"
    x = 1
    for _ in range(2007):
        x = 3*x + math.isqrt(5*x*x)
    assert x == 2**2006 * int(sp.fibonacci(4017))
    assert "4017" in boxed(orig["O:2007_B3"])
    checked["O:2007_B3"] = "x_2007 = 2^2006 F_4017"
    used = set()
    first = 1
    while True:
        triple = []
        while len(triple) < 3:
            if first not in used:
                triple.append(first)
            first += 1
        total = sum(triple)
        assert total not in used and total <= 12015
        if total % 10000 == 2015:
            confirm("O:2015_B2", total)
            break
        used.add(total)
    confirm("O:2018_B6", sum(sp.Rational(1, 2**k) for k in [1, 2, 3, 4, 5, 6, 10]))
    confirm("O:1996_A2", (3+1)//2 - (3-1)//2)

    r.save(destination / "key_checks.json", dict(expected=checked, inputs=r.HASHES))


if __name__ == "__main__":
    check_rows(Path(__file__).resolve().parent / "results")
