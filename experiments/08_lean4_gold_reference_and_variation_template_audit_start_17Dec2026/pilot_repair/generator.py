"""Pilot generator diagnostics, 12-17-2026. Run from repository root.
uv run --offline --python 3.12 --with numpy==2.5.5 --with sympy==1.14.0 python experiments/08*/pilot_repair/generator.py

Exact arithmetic throughout. A match is a check on one rendered key against
a mathematical candidate or finite test, never a Lean certificate. A collision
takes precedence over a numeric judgement where the text is ambiguous.
Seeded trials use the release sampling wrapper. Edges call the renderer with
explicit parameters, including deliberate collisions and avoided originals.
Neither mode writes any generated dataset. Single-function diagnostics only.
"""

from collections import Counter
from contextlib import redirect_stdout
import csv
import datetime as dt
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from io import StringIO
from itertools import permutations, product
import json
from math import factorial, isqrt, prod
import os
from pathlib import Path
import random
import re
import shlex
import subprocess
import sys
import time

import numpy as np
import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LOG = Path(os.environ.get("PILOT_LOG", HERE / "logs/lean_gold_check"))
V1 = HERE.parent / "expt_v1"
sys.path.insert(0, str(ROOT / "src"))
import generate_variations as gv
import variation_guard

# Domain edges for integer and prime generators. Variable probes below also
# reverse the assignments to every multi-letter template of a given case.
BOUNDARIES = {
    "1947_2": [dict(i=i) for i in (1, 2, 100)],
    "1947_10": [dict(r=r) for r in (1, 2, 100)],
    "1950_9": [dict(day=d) for d in (1, 25, 31)],
    "1955_1": [dict(a=[a], b=[b]) for a, b in [(2, 97), (97, 2), (3, 2)]],
    "1966_B1": [dict(x=x) for x in (2, 100)],
    "1989_A1": [dict(base=b) for b in (2, 3, 4, 100)],
    "1993_A1": [dict(m=m, n=n) for m, n in product((1, 100), repeat=2)],
    "1998_A1": [dict(h=h, r=r) for h, r in product((1, 500), repeat=2)],
    "2001_A4": [dict(area=a) for a in (1, 2, 100)],
    "2020_A1": [dict(x=x, y=y) for x, y in [*product((2, 10), (1, 10)), (3, 2), (4, 3), (5, 3)]],
    "2021_A1": [dict(n=n) for n in [*range(29), 99995, 100000]],
}
# Expose historical parameter/coordinate collisions independently of whether
# they can still be reached through the current sampler's exclusion list.
SWITCH = {
    "1938_11": dict(m="y"),
    "1939_2": dict(n="y"),
    "1939_6_i": dict(a="i"),
    "1947_2": dict(x="y", y="x", i=15),
    "1947_10": dict(z="t", a="b", b="a", r=1),
    "1947_11": dict(a="j", b="n", c="p", d="s", x="x", r="l"),
    "1948_2": dict(r="i", R="A"),
    "1952_1": dict(f="n"),
    "1965_A5": dict(n="x"),
    "1966_A2": dict(c="r"),
    "1970_A5": dict(a="n", b="a", c="b"),
    "1970_A6": dict(L="A"),
    "1993_A1": dict(c="x"),
    "2016_A1": dict(p="x"),
    "2018_A1": dict(a="b", b="a"),
}


def boxed(solution):
    raw = solution.rsplit(r"\boxed{", 1)
    assert len(raw) == 2, solution[-200:]
    depth = 1
    for i, c in enumerate(raw[1]):
        depth += (c == "{") - (c == "}")
        if depth == 0:
            return raw[1][:i].strip()
    raise ValueError("unclosed box")


def edges(tid, func, baseline):
    letters = {k: g for k, g in func.generators.items() if type(g).__name__ == "RandomVariable"}
    if letters:
        test = dict(baseline)
        for upper in (False, True):
            names = [k for k in letters if baseline[k].isupper() == upper]
            # Use names at the far end of each alphabet if there is no pair.
            if len(names) == 1:
                k = names[0]
                test[k] = next(c for c in reversed(letters[k].characters) if c != baseline[k])
            else:
                test.update(zip(names, [baseline[k] for k in reversed(names)]))
        yield "reverse", test
    if tid in SWITCH:
        yield "switch", baseline | SWITCH[tid]
    for i, params in enumerate(BOUNDARIES.get(tid, [])):
        yield f"boundary{i}", baseline | params


@lru_cache(None)
def moves():
    steps = [(a, b) for a, b in product(range(-5, 6), repeat=2) if a * a + b * b == 25]
    assert len(steps) == 12 and all((a + b) % 2 and a + b <= 7 for a, b in steps)
    seen = {(0, 0): 0}
    front = set(seen)
    for k in range(1, 9):
        front = {(a + x, b + y) for a, b in front for x, y in steps} - seen.keys()
        seen.update(dict.fromkeys(front, k))
    return [seen[i, i] for i in range(28)]


def jumps(n):
    # Sum gain <=7, always odd. From any diagonal 21..27 attained at
    # the even lower bound, append (3,4),(4,3) per block of 7.
    if n < 21:
        return moves()[n]
    q, r = divmod(n - 21, 7)
    answer = moves()[21 + r] + 2 * q
    assert answer == 2 * ((n + 6) // 7)
    return answer


@lru_cache(None)
def orders(n):
    return sum(
        all(any(abs(y - x) == 1 for y in p[:i]) for i, x in enumerate(p) if i)
        for p in permutations(range(1, n + 1))
    )


@lru_cache(None)
def roots():
    # Primitive candidate denominators and numerators both divide ±1 or ±3.
    # Test representative degree 1..4 polynomials with odd endpoints and f(1).
    rationals = {F(a, b) for a in (-3, -1, 1, 3) for b in (1, 3)}
    counts = set()
    for n in range(1, 5):
        for coeff in product(range(-3, 4), repeat=n + 1):
            if coeff[0] % 2 and coeff[-1] % 2 and sum(coeff) % 2:
                counts.add(sum(sum(c * t**i for i, c in enumerate(coeff)) == 0 for t in rationals))
    assert counts == {0}
    return counts.pop()


def repunit_count(k):
    # A repunit of length l has no factors 2 or 5. Its remainder mod
    # 101 vanishes exactly at lengths divisible by 4. Sum the number of
    # possible trailing zero counts for each admissible length.
    assert [(10**i - 1) // 9 % 101 == 0 for i in range(1, 5)] == [False] * 3 + [True]
    rest = k
    powers = []
    for p in (2, 5):
        e = 0
        while rest % p == 0:
            rest //= p
            e += 1
        powers.append(e)
    assert rest == 101
    m = k - max(powers)
    q = m // 4
    return q * (m + 1) - 2 * q * (q + 1)


def expected_min(lengths):
    # Integrate product(1-t/L_i) up to min(L_i) term by term.
    a = min(lengths)
    return sum(
        F(
            (-1) ** sum(mask) * a ** (1 + sum(mask)),
            (1 + sum(mask)) * prod(l for flag, l in zip(mask, lengths) if flag),
        )
        for mask in product((0, 1), repeat=3)
    )


@lru_cache(None)
def ratio():
    # (3x - 2018)(3y - 2018) = 2018^2, both factors positive.
    pairs = [
        ((d + 2018) // 3, (e + 2018) // 3)
        for d in s.divisors(2018**2)
        for e in [2018**2 // d]
        if (d + 2018) % 3 == (e + 2018) % 3 == 0
    ]
    assert len(pairs) == 6 and all(F(1, x) + F(1, y) == F(3, 2018) for x, y in pairs)
    return F(*map(sum, zip(*pairs)))


@lru_cache(None)
def chord_square():
    # Normalize the nonzero parameter m to one. A point has coordinates
    # (t²/2,t), tangent (t,1). Solve for a distinct endpoint on its normal.
    t, z, u = s.symbols("t z u", nonzero=True)
    dx, dy = (z**2 - t**2) / 2, z - t
    (other,) = s.solve(s.cancel((t * dx + dy) / (z - t)), z)
    square = s.cancel((dx**2 + dy**2).subs(z, other))
    length = 4 * (u + 1) ** 3 / u**2
    assert s.cancel(square - length.subs(u, t**2)) == 0
    minimum = length.subs(u, 2)
    assert s.cancel(length - minimum - (u - 2) ** 2 * (4 * u + 1) / u**2) == 0
    return int(minimum)


@lru_cache(None)
def deltoid():
    # Unit rolling radius. Center follows a circle of radius 2, the
    # marked point rotates at twice the angular velocity in reverse.
    t = s.symbols("t")
    x, y = 2 * s.cos(t) + s.cos(2 * t), 2 * s.sin(t) - s.sin(2 * t)
    area = s.integrate(x * s.diff(y, t), (t, 0, 2 * s.pi))
    return s.simplify(area / s.pi)


@lru_cache(None)
def modulus_average():
    # Complex components of a,b arbitrary and real radius r.
    r, u, v, w, z = s.symbols("r u v w z", real=True)
    average = 0
    for x in (r, -r, s.I * r, -s.I * r):
        p = r * x**2 + (u + s.I * v) * x + w + s.I * z
        average += p * s.conjugate(p) / 4
    assert s.expand(average - r**6 - r**2 * (u**2 + v**2) - w**2 - z**2) == 0
    # For r=1 the only possibility a=b=0 also satisfies the full
    # equation since |x²| = |x|².
    return True


@lru_cache(None)
def bisected_area():
    # Work in a reference triangle of area 1/2. An affine transformation
    # preserves midpoint constraints and the ratio of the areas.
    A, B, C = map(s.Matrix, ([0, 0], [1, 0], [0, 1]))
    z = (s.sqrt(5) - 1) / 2
    E, F, G = s.Matrix([z, 1 - z]), s.Matrix([0, z]), s.Matrix([1 - z, 0])
    R, S, T = (B + F) / 2, (C + G) / 2, (A + E) / 2

    def det(u, v):
        return s.expand(u[0] * v[1] - u[1] * v[0])

    for u, v, w in ((A, E, R), (B, F, S), (C, G, T)):
        assert det(v - u, w - u) == 0
        assert 0 < s.simplify((w - u).dot(v - u) / (v - u).dot(v - u)) < 1
    return abs(det(R - T, S - T))


def compare(tid, question, key):
    """Decode parameters from rendered text so stale letters are visible.

    This parser is deliberately restricted to the exact frozen key grammars.
    Unknown forms, missing rows and unbalanced boxes fail the run.
    """

    def fields(pattern, text=question):
        m = re.search(pattern, text)
        assert m, (tid, pattern, text)
        return m.groups()

    def integer(pattern):
        return int(fields(pattern)[0])

    def check(actual, expected, context=""):
        return ("match" if actual == expected else "mismatch", context + f"{actual} vs {expected}")

    def collision(symbol):
        return "ambiguous", f"{symbol} has two roles"

    if tid == "1938_11":
        (m,) = fields(r"y\^2 = 2(.)x")
        if m in "xy":
            return collision(m)
        (z,) = fields(r"^3\\sqrt\{3\} \|(.)\|$", key)
        return check((z, 3**2 * 3), (m, chord_square()), "letter and squared length coefficient: ")
    if tid == "1939_2":
        (n,) = fields(r"is \$(.)\$ times")
        if n in "xy":
            return collision(n)
        # For tangent at t, other intersection solves x³ - 3t²x + 2t³.
        t, x = s.symbols("t x")
        second = s.solve(s.cancel((x**3 - 3 * t**2 * x + 2 * t**3) / (x - t) ** 2), x)[0]
        return check(int(key), s.cancel((second / t) ** 2), "distinct second point, t != 0: ")
    if tid == "1939_6_i":
        (a,) = fields(r"radius \$(.)\$")
        c, z = fields(r"^(\d+)\\pi (.)\^2$", key)
        return check((int(c), z), (deltoid(), a), "area/pi for unit radius and letter: ")
    if tid == "1947_2":
        i = integer(r"in terms of f\((\d+)\)")
        u, v = fields(r"\\sqrt\{(.)\^2 \+ (.)\^2\}")
        (exponent,) = fields(r"^f\(" + str(i) + r"\)\^\{(.+)\}$", key)
        assert exponent == (u if i == 1 else f"({u}/{i})^2")
        # Even if we read u,v as universal dummies, f identically zero
        # and all inputs zero require 0, while Lean totalizes 0^0 as 1.
        return check(0**0, 0, f"arguments {u},{v}, quantified x,y, target x, zero function: ")
    if tid == "1947_10":
        r = integer(r"such that \$\|.\| = (\d+)")
        assert modulus_average()
        if r > 1:
            # Mean |P|² over ±r and ±ir is r^6 + |a|²r² + |b|².
            assert r**6 > r**2
            return "infeasible", f"mean squared modulus >= {r**6}, required {r**2}"
        return check(int(key), 0, "unit case: ")
    if tid == "1947_11":
        letters = fields(r"^(\w), (\w), (\w), (\w) are")
        actual = key.split(" + ")
        # Root 10, offsets {-2,-1,1,2}. Assign 0 to any stale symbols.
        values = dict(zip(letters, [8, 9, 11, 12]))
        assert prod(10 - x for x in values.values()) == 4
        (root,) = fields(r"integral root \$(.)\$")
        (variable,) = fields(r"\((.) - .\)")
        values.update({root: 10, variable: 10})
        return check(sum(values.get(c, 0) for c in actual), 40, str(values) + ", others 0: ")
    if tid == "1948_2":
        r, big = fields(r"spheres, \$(.)\$ and \$(.)\$")
        a, b, c, d = fields(r"^\\frac\{4\\pi\}\{3\} \\cdot \\frac\{(.)\^2(.)\^2\}\{(.) \+ (.)\}$", key)
        radii = {r: 2, big: 5}
        # Equal cap heights h = 2Rr/(R+r). Frustum minus two caps, /pi.
        h = F(20, 7)
        frustum = 2 * h * F(40, 49) * (25 + 10 + 4) / 3
        caps = h * h * (7 - 2 * h / 3)
        if set([a, b]) != set(radii) or set([c, d]) != set(radii):
            return "mismatch", f"expected radii {big},{r}"
        return check(
            F(4 * (radii[a] * radii[b]) ** 2, 3 * (radii[c] + radii[d])),
            frustum - caps,
            "volume/pi at radii 2,5: ",
        )
    if tid == "1950_9":
        day = 25 if "Christmas" in question else integer(r"December (\d+)")
        assert key == "N/400"
        wed = sum(dt.date(y, 12, day).weekday() == 2 for y in range(2000, 2400))
        return check(F(400, 400), F(wed, 400), f"Dec {day}, N=400 consecutive years: ")
    if tid == "1952_1":
        f, x, a = fields(r"(.?)\((.)\) = \\sum_\{i=0\}\^n (.)_i")
        if "n" in (x, a, f) or "i" in (x, a):
            return collision("n" if "n" in (x, a, f) else "i")
        return check(int(key), roots(), "bounded rational-root enumeration: ")
    if tid == "1955_1":
        a, b = map(int, re.findall(r"\\sqrt\{(\d+)\}", question))
        assert a != b and s.isprime(a) and s.isprime(b)
        # m² = n²a+p²b + 2np sqrt(ab); ab nonsquare forces np=0.
        assert all(isqrt(q) ** 2 != q for q in (a, b, a * b))
        return check(int(key), 0, f"nonsquares {a},{b},{a*b}: ")
    if tid == "1965_A5":
        (n,) = fields(r"to \$(.)\$")
        (z,) = fields(r"^2\^\{(.)-1\}$", key)
        return check((z, [2 ** (i - 1) for i in range(1, 8)]), (n, [orders(i) for i in range(1, 8)]))
    if tid == "1966_A2":
        if "r" in fields(r"Let \$(.), (.), (.)\$ .*let \$(.) = "):
            return collision("r")
        assert "upper bound" in question and key == r"\frac{1}{r^2}"
        # 3-4-5 triangle, inradius 1. An attainable value exceeds the key.
        return check(1, sum(F(1, (6 - i) ** 2) for i in (3, 4, 5)), "claimed upper bound vs attained: ")
    if tid == "1966_B1":
        length = integer(r"square of side (\d+)")
        return check(int(key), 4 * length * length, f"square itself, side {length}: ")
    if tid == "1970_A5":
        axes = fields(r"\((.) > (.) > (.)\)")
        if set(axes) & set("xyz"):
            return collision(sorted(set(axes) & set("xyz"))[0])
        # With axes (5,3,2), a central plane contains the y-axis and a
        # unit direction in xz having quadratic value 1/9 (between 1/25
        # and 1/4). Its circle has radius 3. Every plane has a direction
        # perpendicular to x, limiting an inscribed circle's diameter to 6.
        values = dict(zip(axes, [5, 3, 2]))
        return check(values.get(key, 0), 3, str(values) + ", others 0: ")
    if tid == "1970_A6":
        (L,) = fields(r"\[0, (.)_i")
        assert key == (
            r"\frac{1}{2} L_1^2 L_2 L_3 - \frac{1}{6} L_1^3 (L_2 + L_3) + " r"\frac{1}{12} L_1^4"
        ).replace("L", L)
        cases = [(1, 2, 3), (2, 1, 3), (3, 2, 1), (2, 2, 2)]
        actual = [F(a * a * b * c, 2) - F(a**3 * (b + c), 6) + F(a**4, 12) for a, b, c in cases]
        return check(list(map(str, actual)), [str(expected_min(v)) for v in cases], str(cases) + ": ")
    if tid == "1989_A1":
        base = integer(r"base (\d+)")
        # With l ones, even l>2 gives a factor B²+1. Odd l>1 gives
        # factors (B^l-1)/(B-1) and (B^l+1)/(B+1). Only l=2 remains.
        return check(int(key), int(s.isprime(base**2 + 1)), f"base {base}: ")
    if tid == "1993_A1":
        c, m, n = fields(r"y=(.)\$ .*y = (\d+)x - (\d+)x\^3")
        if c in "xy":
            return collision(c)
        m, n = int(m), int(n)
        # Integral through right intersection u equals u times the height.
        u = s.sqrt(s.Rational(2 * m, 3 * n))
        height = s.simplify(m * u - n * u**3)
        return check(s.Rational(key), height, f"m={m},n={n}, exact decimal: ")
    if tid == "1998_A1":
        r, h = map(int, fields(r"radius (\d+) and height (\d+)"))
        a, b, c = map(int, fields(r"^\((\d+)\\sqrt\{2\} - (\d+)\)/(-?\d+)$", key))
        # Similar triangles give side/sqrt(2) = r*(1-side/h).
        return check(
            s.radsimp((a * s.sqrt(2) - b) / c).expand(),
            s.radsimp(r * h / (h / s.sqrt(2) + r)).expand(),
            f"r={r},h={h}: ",
        )
    if tid == "2001_A4":
        area = integer(r"area of (\d+)")
        assert key == (
            r"\frac{7 - 3 \sqrt{5}}{4}" if area == 1 else rf"\frac{{7 - 3*{area} \sqrt{{5}}}}{{4}}"
        )
        return check((7 - 3 * area * s.sqrt(5)) / 4, (area * bisected_area()).expand(), f"area {area}: ")
    if tid == "2016_A1":
        j, p = fields(r"integer \$(.)\$ .*polynomial \$(.)\(x\)")
        if set([j, p]) & set("xk"):
            return collision(sorted(set([j, p]) & set("xk"))[0])
        return check(int(key), next(i for i in range(1, 2017) if factorial(i) % 2016 == 0))
    if tid == "2018_A1":
        return check(F(key), ratio(), "six ordered pairs: ")
    if tid == "2020_A1":
        k = integer(r"multiple of (\d+)")
        return check(int(key), repunit_count(k), f"k={k}: ")
    if tid == "2021_A1":
        n = integer(r"coordinates \$\((\d+),")
        return check(int(key), jumps(n), f"n={n}: ")
    raise KeyError(tid)


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="milliseconds")


def note(message):
    print(message, flush=True)
    with (LOG / "generator_runs.log").open("a") as f:
        print(f"[{now()}] {message}", file=f)


def main():
    if not __debug__:
        raise RuntimeError("Run without -O so all diagnostic assertions execute")
    assert Path.cwd() == ROOT, "Run at repository root"
    assert not (V1 / "logs/lean_gold_check/STOP").exists()
    LOG.mkdir(parents=True, exist_ok=True)
    note(
        f"{shlex.join([sys.executable, *sys.argv])}, Python {sys.version.split()[0]}, "
        f"NumPy {np.__version__}, SymPy {s.__version__}, script SHA256 {sha256(Path(__file__).read_bytes()).hexdigest()}"
    )
    m = json.loads((V1 / "data/inventory_manifest.json").read_text())
    ds = m["datasets"]
    originals, matched, test = [
        ds[k]["path"] for k in ("main_original_v3", "main_variations_v4_original", "main_variations_v4_test")
    ]
    for k, v in ds.items():
        if k.startswith("main_"):
            assert sha256(Path(v["path"]).read_bytes()).hexdigest() == v["sha256"]
    guard = [sys.executable, "src/variation_guard.py", "--variations", test, "--originals", matched]
    tests = [sys.executable, "tests/test_variation_not_near_copy.py"]
    for args, expected in [(guard, 1), (tests, 0)]:
        note(shlex.join(args))
        result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
        note(result.stdout.strip() + f" exit={result.returncode}")
        assert result.returncode == expected
        if args == tests:
            # This script catches test exceptions and may still exit zero.
            assert "FAIL" not in result.stdout and "ok   test_v4_is_known_bad" in result.stdout
            if not (ROOT / "data/Putnam-AXIOM_Variations_v5/test.json").exists():
                note("No released V5 here. Its optional test is a skip even if pytest is absent.")
    os.environ["VARIATION_GUARD_LOG"] = str(LOG / "generator_runs.log")
    note("Audit-only override for frozen defects. No release, training or model evaluation.")
    defects = variation_guard.require_clean(test, matched, override=True)
    bad = {(row["item"], str(row["set"])) for row in defects}
    assert len(bad) == 198

    with redirect_stdout(StringIO()):
        gv.load_generators(originals)
    registry = {
        f"{year}_{label}": f for year, items in gv.PUTNAM_VARIATIONS.items() for label, f in items.items()
    }
    matched_ids = {f"{row['year']}_{row['id']}" for row in json.loads(Path(matched).read_text())}
    assert len(registry) == m["generators"]["registered_templates_total"] == 105
    assert len(matched_ids) == 100 and matched_ids <= registry.keys()
    source = sorted((ROOT / "src/variations").glob("*.py")) + [ROOT / "src/generate_variations.py"]
    digest = sha256()
    for file in source:
        digest.update(str(file.relative_to(ROOT)).encode() + b"\0" + sha256(file.read_bytes()).digest())
    note(f"Generator source fingerprint {digest.hexdigest()}")
    assert sorted(set(registry) - matched_ids) == sorted(
        m["generators"]["orphan_templates_missing_from_original_v3"]
    )
    with (V1 / "results/results.csv").open() as f:
        records = list(csv.DictReader(f))[:32]
    explicit = [row["id"] for row in records if "variation" in row["scope"]]
    auxiliary = [row["id"] for row in records if row["id"] in matched_ids and row["id"] not in explicit]
    assert len(set(explicit)) == len(explicit) == 22 and auxiliary == ["2016_A1"]
    note(
        f"Registered {len(registry)}, matched {len(matched_ids)}, explicit {len(explicit)}, auxiliary {auxiliary}"
    )
    summary, rows = {}, []
    frozen = json.loads(Path(test).read_text())
    for tid in explicit + auxiliary:
        started = time.monotonic()
        func = registry[tid]
        counts = {kind: Counter() for kind in ("sample", "edge", "frozen")}

        def audit(kind, tag, out, params=None):
            key = boxed(out["solution"])
            finding, detail = compare(tid, out["problem"], key)
            record = dict(id=tid, kind=kind, case=tag, key=key, result=finding, evidence=detail)
            if params:
                record["params"] = params
            if kind == "frozen":
                record["near_copy_flag"] = (tid, str(tag)) in bad
            rows.append(record)
            counts[kind][finding] += 1

        for i in range(1, 21):
            seed = f"42|{tid}|{i}"
            out = func.sample(rng=random.Random(seed), original=gv.ORIGINAL_DATASET[tid])
            if i == 1:
                baseline = out["params"].copy()
            audit("sample", i, out, out["params"])
        for label, params in edges(tid, func, baseline):
            audit("edge", label, func(**params), params)
        for row in frozen:
            if f"{row['year']}_{row['id']}" == tid:
                audit("frozen", int(row["variation"]), row)
        assert sum(counts["sample"].values()) == 20 and sum(counts["edge"].values()) >= 2
        assert sum(counts["frozen"].values()) == 5
        summary[tid] = dict(scope="auxiliary" if tid in auxiliary else "explicit", **counts)
        elapsed = time.monotonic() - started
        note(f"{tid} {elapsed:.4f}s " + json.dumps(summary[tid], separators=(",", ":")))
        assert elapsed < 600

    for name, content in [
        ("generator_summary.json", json.dumps(summary, indent=2) + "\n"),
        ("generator_cases.jsonl", "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows)),
    ]:
        (LOG / name).write_text(content)
        note(f"{name} SHA256 {sha256(content.encode()).hexdigest()}")
    note(f"Complete. {len(rows)} case receipts. Counts are diagnostic comparisons only.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        note(f"ERROR {type(exc).__name__} {exc}")
        raise
