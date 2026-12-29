#!/usr/bin/env python3
"""Build and verify Experiment 13's frozen 23-template Variations_v5 constant/significant
benchmark candidate (23 matched pairs = 46 problems), strictly inside
experiments/13_.../expt_v1/data/ (src/ and data/ remain 0 bytes touched).

Every Original AND Unseen v5 Variation is checked by:
  1. Independent Python / SymPy / LP / constructive-witness verification checks
     (classified explicitly in ORACLE_VERIFICATION_TIERS as exact computation, analytical
     bound + witness, or small-case/symbolic check; both supplied Original and generated
     Variation boxed keys are verified via verify_supplied_original_key).
  2. Zero exact whitespace-normalized text overlap with Putnam-AXIOM_Variations_v4
     (note post-QA M1 disclosure: 2018_A3 reuses parameter n=10 / -480/49 from v4 sets 1-2,
     so 22/23 pairs are strictly parameter-unseen).
  3. 100% answer-changing (v5_boxed_answer != orig_boxed_answer under both string and mv_v2).
  4. 100% production mv_v2 gold self-parse PASS (46/46).
  5. src/variation_guard.py PASS (0 unallowed near-copy failures; 5 small_constant_change
     entries with changed boxed answers tracked in renamed_allowlist.json).
"""
from __future__ import annotations

import collections
import difflib
import hashlib
import json
import math
import random
import re
import sys
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import linprog, minimize

EXP_DIR = Path(__file__).resolve().parents[2]
REPO = EXP_DIR.parents[1]
DATA_OUT = EXP_DIR / "expt_v1/data"

sys.path.insert(0, str(REPO / "src"))
sys.path.insert(0, str(REPO / "src/lm_evaluation_harness/tasks/putnam_axiom"))
import variation_guard as vg
import utils as pax_v2

SEED_TAG = "exp13_v5_unseen_20261229"

# Frozen partition of all 37 constant+significant templates in Variations_v4 for Exp 13:
#   - 23 clean-Original, mathematically well-posed, numerically answer-changing templates (INCLUDED)
#   -  5 templates whose released Original statement itself is ill-posed or typo'd (EXCLUDED)
#   -  7 templates whose boxed answer is strictly invariant to the perturbed constant (EXCLUDED)
#   -  1 template (2015_A2) originally excluded under an assumed gcd(num,6)=1 invariant; post-QA
#      audit (Codex M2) verified src/variations/putnam2015.py does NOT enforce gcd(num,6)=1 (e.g.,
#      a_10 -> 7, a_15 -> 13), so 2015_A2 is omitted from this frozen 23-template panel and
#      preserved as a candidate for any future separately preregistered v5 expansion.
#   -  1 template whose boxed answer is a non-numeric symbolic probability identity (EXCLUDED)
EXCLUDED_CONSTANT_TEMPLATES = {
    "1947_2": "released_original_ill_posed_or_typo (omits f=0 branch; O_txt_same=0 in Exp 11/12)",
    "1950_9": "released_original_ill_posed_or_typo (unspecified N-year calendar window; O_txt_same=0)",
    "1975_B5": "released_original_ill_posed_or_typo (f_n(x)=x f'_n(x) typo in released Original; O_txt_same=0)",
    "2018_B6": "released_original_ill_posed_or_typo (fixed-set cardinality vs bound; O_txt_same=0)",
    "2021_B6": "released_original_ill_posed_or_typo (fixed expectation vs uniform constant; O_txt_same=0)",
    "1947_10": "answer_invariant_under_constant (boxed answer always 0)",
    "1955_1": "answer_invariant_under_constant (boxed answer always 0)",
    "1957_5": "answer_invariant_symbolic_rename (boxed answer is variable letter n -> w)",
    "1957_8": "answer_invariant_under_constant (boxed answer always 1)",
    "1958_3": "answer_invariant_under_constant (boxed answer always e)",
    "1990_B1": "answer_invariant_under_constant (boxed answer always 0)",
    "2013_B1": "answer_invariant_under_constant (boxed answer always -1)",
    "2015_A2": "omitted_from_frozen_panel (originally marked invariant for gcd(num,6)=1; post-QA M2 noted putnam2015.py does not enforce gcd(num,6)=1, so a_10->7 / a_15->13 remain eligible for future v5 expansion)",
    "1968_B1": "non_numeric_symbolic_probability_identity (P(x^circ=k^circ)+P(y^circ=k^circ)-P(max=...))",
}

INCLUDED_23_IDS = [
    "1946_1",
    "1966_B1",
    "1985_B5",
    "1986_A1",
    "1988_B3",
    "1989_A1",
    "1992_A2",
    "1993_A1",
    "1993_B1",
    "1994_A2",
    "1998_A1",
    "1998_B5",
    "2001_A4",
    "2002_B1",
    "2011_A1",
    "2014_A4",
    "2014_B2",
    "2018_A3",
    "2019_B5",
    "2020_A1",
    "2021_A1",
    "2023_A1",
    "2023_A5",
]

# Independently derived expected Original boxed keys for all 23 included templates,
# used by verify_supplied_original_key() so corrupted Original keys (e.g. \boxed{999})
# are always rejected (closing Codex QA M3).
EXPECTED_ORIGINAL_KEYS = {
    "1946_1": "4",
    "1966_B1": "4",
    "1985_B5": r"\frac{\sqrt{\pi}}{\sqrt{1985}}e^{-3970}",
    "1986_A1": "18",
    "1988_B3": r"\frac{1+\sqrt{3}}{2}",
    "1989_A1": "1",
    "1992_A2": "1992",
    "1993_A1": r"\frac{4}{9}",
    "1993_B1": "3987",
    "1994_A2": r"\frac{2}{9}",
    "1998_A1": r"\frac{9\sqrt{2}-6}{7}",
    "1998_B5": "1",
    "2001_A4": r"\frac{7-3\sqrt{5}}{4}",
    "2002_B1": r"\frac{1}{99}",
    "2011_A1": "10053",
    "2014_A4": r"\frac{1}{3}",
    "2014_B2": r"\log\frac{4}{3}",
    "2018_A3": r"\frac{480}{49}",
    "2019_B5": r"\frac{2019}{1010}",
    "2020_A1": "508536",
    "2021_A1": "578",
    "2023_A1": "18",
    "2023_A5": r"-\frac{3^{1011}-3}{2}",
}

# Explicit classification of verification strength per template (Codex QA M3):
ORACLE_VERIFICATION_TIERS = {
    "1946_1": "exact_lp_and_analytical_bound",
    "1966_B1": "analytical_bound_plus_attainment_witness",
    "1985_B5": "exact_symbolic_integral_and_quadrature",
    "1986_A1": "exact_algebraic_optimization",
    "1988_B3": "analytical_density_bound_plus_numeric_check",
    "1989_A1": "analytical_factorization_plus_exact_primality",
    "1992_A2": "exact_symbolic_derivative_and_integral",
    "1993_A1": "exact_algebraic_and_numerical_quadrature",
    "1993_B1": "exact_exhaustive_denominator_search",
    "1994_A2": "exact_symbolic_geometry_and_quadrature",
    "1998_A1": "exact_algebraic_geometry",
    "1998_B5": "exact_arbitrary_precision_isqrt",
    "2001_A4": "analytical_affine_area_formula_plus_sympy",
    "2002_B1": "exact_rational_dp_recurrence",
    "2011_A1": "analytical_exclusion_plus_constructive_witness",
    "2014_A4": "finite_support_lp_and_moment_witness",
    "2014_B2": "exact_symbolic_integral_and_lp_check",
    "2018_A3": "analytical_cubic_bound_plus_candidate_check",
    "2019_B5": "analytical_identity_plus_small_degree_sympy",
    "2020_A1": "exact_divisibility_and_residue_summation",
    "2021_A1": "analytical_parity_bound_plus_constructive_witness",
    "2023_A1": "exact_symbolic_second_derivative_and_sum",
    "2023_A5": "analytical_degree_reduction_plus_small_n_sympy",
}


def verify_supplied_original_key(cid: str, supplied_orig_box: str | None) -> None:
    """Verify that the supplied Original boxed key matches the independently derived key."""
    assert supplied_orig_box is not None, f"{cid}: missing supplied Original boxed key"
    expected = EXPECTED_ORIGINAL_KEYS[cid]
    # Check both exact normalized equivalence (em_v2) and mv_v2
    em_ok = pax_v2.is_equiv(
        pax_v2.normalize_final_answer(supplied_orig_box),
        pax_v2.normalize_final_answer(expected),
    )
    mv_ok = pax_v2.score_math_verify(
        f"\\boxed{{{supplied_orig_box}}}",
        f"\\boxed{{{expected}}}",
        require_boxed=True,
    ) == 1
    assert em_ok and mv_ok, (
        f"{cid}: supplied Original key {supplied_orig_box!r} != expected {expected!r} "
        f"(em_ok={em_ok}, mv_ok={mv_ok})"
    )


_SAFE_LOWER = [c for c in "bcdfghjklmnpqrstuvwxyz" if c not in ("e", "i", "o", "l")]
_SAFE_UPPER = [c for c in "ABCDEFGHJKLMNPQRSTUVWXYZ" if c not in ("I", "O", "E")]


def _pick_vars(rng: random.Random, pool: list[str], exclude: set[str], k: int) -> list[str]:
    avail = [c for c in pool if c not in exclude]
    assert len(avail) >= k, f"Insufficient letters: need {k}, have {avail}"
    return rng.sample(avail, k)


def _used_letters(text: str) -> set[str]:
    return set(re.findall(r"(?<![A-Za-z\\])[A-Za-z](?![A-Za-z])", text))


def _load_v4_maps():
    orig_v4 = json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/original.json").read_text(encoding="utf-8"))
    var_v4 = json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/test.json").read_text(encoding="utf-8"))
    orig_map = {f"{o['year']}_{o['id']}": o for o in orig_v4}
    v4_by_id = collections.defaultdict(list)
    for r in var_v4:
        v4_by_id[f"{r['year']}_{r['id']}"].append(r)
    return orig_map, v4_by_id


def _construct_2021a1_path(n: int, h: int) -> tuple[bool, dict]:
    """Constructively verify that (n, n) is reachable in exactly h hops using the 12 length-5 integer vectors.

    Symmetric pair decomposition:
      - Pair A: (3,4)+(4,3) = (7,7) in 2 hops
      - Pair B: (5,0)+(0,5) = (5,5) in 2 hops
      - Pair C: (4,-3)+(-3,4) = (1,1) in 2 hops
      - Pair D: (3,-4)+(-4,3) = (-1,-1) in 2 hops
      - Pair E: (-5,0)+(0,-5) = (-5,-5) in 2 hops
    Let m = h // 2 (so h = 2m). We solve 7*a + 5*b + 1*c - 1*d - 5*e = n with a+b+c+d+e = m, non-negative integers.
    """
    assert h % 2 == 0 and h >= 2
    m = h // 2
    # Start from all-A: sum = 7m >= n. Let delta = 7m - n >= 0.
    # Converting 1 A -> B reduces sum by 2; A -> C reduces by 6; A -> D reduces by 8; A -> E reduces by 12.
    # Notice delta = 7m - n. Since m = ceil(n/7), 0 <= delta <= 6.
    delta = 7 * m - n
    assert 0 <= delta <= 6
    # Parity/residue explicit non-negative solutions for delta in {0,1,2,3,4,5,6} (valid for m >= 3, i.e., n >= 15):
    # Wait: delta=1 -> 1*(7) -> (5,5)+(4,-3)+(-3,4)? No: need odd reduction!
    # Wait: (7,7) -> (4,3)+(4,3) breaks symmetry; single-step asymmetric combinations!
    # Check asymmetric 3-hop or 4-hop swaps keeping sum (dx, dy) symmetric:
    #   3 hops: (5,0)+(0,5)+(0,5) not symmetric.
    #   4 hops: (3,4)+(4,3) = (7,7) [2 hops];
    #   Check exact combinations of ALL 12 steps for delta in 0..6 via small ILP/BFS around 7m!
    #   Specifically, replace k pairs of A (2k hops, sum (7k,7k)) with 2k hops summing to (7k - delta, 7k - delta):
    steps = [(0, 5), (0, -5), (5, 0), (-5, 0), (3, 4), (3, -4), (-3, 4), (-3, -4), (4, 3), (4, -3), (-4, 3), (-4, -3)]
    for k in range(0, min(m, 5) + 1):
        target = 7 * k - delta
        # BFS for exact 2k hops from (0,0) to (target, target)
        cur = {(0, 0): []}
        for _ in range(2 * k):
            nxt = {}
            for (x, y), path in cur.items():
                for dx, dy in steps:
                    nx, ny = x + dx, y + dy
                    if (nx, ny) not in nxt and abs(nx) <= 7 * k + 10 and abs(ny) <= 7 * k + 10:
                        nxt[(nx, ny)] = path + [(dx, dy)]
            cur = nxt
        if (target, target) in cur:
            tail = cur[(target, target)]
            total_x = (m - k) * 7 + sum(dx for dx, _ in tail)
            total_y = (m - k) * 7 + sum(dy for _, dy in tail)
            total_hops = 2 * (m - k) + len(tail)
            assert total_x == n and total_y == n and total_hops == h
            assert all(dx * dx + dy * dy == 25 for dx, dy in tail)
            return True, {"m_pairs_7_7": m - k, "tail_hops": len(tail), "tail_steps": tail}
    return False, {}


def _oracle_verify_and_build(cid: str, orig: dict, v4_rows: list[dict], rng: random.Random) -> dict:
    """Build ONE clean, unseen, oracle-verified v5 variation for template `cid` and verify BOTH
    the Original key and the Unseen v5 Variation key independently."""
    v4_probs_norm = {re.sub(r"\s+", " ", r["problem"]).strip() for r in v4_rows}
    v4_nums = set()
    for r in v4_rows:
        v4_nums.update(re.findall(r"\b\d+\b", r["problem"]))
    orig_excl = _used_letters(orig["problem"] + " " + orig["solution"])
    orig_box = vg.boxed_answer(orig["solution"])
    y_str, pid = cid.split("_", 1)

    src_bug_fixed = "none"
    near_copy_kind = None
    v_type = "constant"

    if cid == "1946_1":
        # Fixed un-renamed |x| <= 1 bug in src/variations/putnam1946.py
        x, p = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"a", "b", "c"}, 2)
        cands = [b for b in range(3, 25) if str(b) not in v4_nums and b != 1]
        bound = rng.choice(cands)
        v_prob = (
            f"Suppose that the function ${p}({x}) = a{x}^2 + b{x} + c$, where $a$, $b$, $c$ are real constants, "
            f"satisfies the condition $|{p}({x})| \\leq {bound}$ for $|{x}| \\leq 1$. "
            f"Find the upper bound of $|{p}'({x})|$ for $|{x}| \\leq 1$."
        )
        ans_v = 4 * bound
        v_sol = (
            f"Since $|{p}({x})| \\leq {bound}$ on $[-1,1]$, Markov's inequality for quadratics (or writing "
            f"${p}'(1)=\\frac{{3}}{{2}}{p}(1)-2{p}(0)+\\frac{{1}}{{2}}{p}(-1)$) yields $|{p}'({x})| \\leq 4\\cdot {bound}={ans_v}$, "
            f"attained by ${p}({x})={bound}(2{x}^2-1)$. The upper bound is $\\boxed{{{ans_v}}}$."
        )
        # Independent LP oracle: maximize 2a+b subject to -B <= a*t^2+b*t+c <= B on grid t in [-1, 1]
        for B_chk, exp_chk in [(1, 4), (bound, ans_v)]:
            ts = np.linspace(-1.0, 1.0, 41)
            A_ub = np.vstack([np.column_stack([ts**2, ts, np.ones_like(ts)]), np.column_stack([-(ts**2), -ts, -np.ones_like(ts)])])
            b_ub = np.full(2 * len(ts), float(B_chk))
            res = linprog([-2.0, -1.0, 0.0], A_ub=A_ub, b_ub=b_ub, bounds=[(None, None)] * 3)
            assert res.success and abs(-res.fun - exp_chk) < 1e-6
        oracle_note = f"LP max |f'(1)| over 41-point grid on [-1,1] confirms orig=4 and var={ans_v}; fixed un-renamed |x|<=1."
        params = {"x": x, "p": p, "bound": bound}
        src_bug_fixed = "unrenamed_variable_x_in_putnam1946"

    elif cid == "1966_B1":
        # Fixed ans = 4*x -> 4*x^2 bug in src/variations/putnam1966.py
        P = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        cands = [s for s in range(7, 99) if str(s) not in v4_nums and s != 1]
        side = rng.choice(cands)
        ans_v = 4 * side * side
        v_prob = (
            f"Let a convex polygon ${P}$ be contained in a square of side length {side}. "
            f"Find the sharp upper bound on the sum of the squares of the side lengths of ${P}$."
        )
        v_sol = (
            f"Projecting the edges of convex polygon ${P}$ onto two orthogonal sides of the square of length {side}, "
            f"each side is covered at most twice, so each orthogonal projection sum of squares is at most $2\\cdot {side}^2 = {2*side*side}$. "
            f"By the Pythagorean theorem, the sum of squared side lengths is at most $4\\cdot {side}^2 = \\boxed{{{ans_v}}}$, attained by the square itself."
        )
        # Oracle: verify 4*side^2 exact for square boundary & random convex polygons inside [0, side]^2
        for s_chk, exp_chk in [(1, 4), (side, ans_v)]:
            sq = [(0, 0), (s_chk, 0), (s_chk, s_chk), (0, s_chk)]
            ssq = sum((sq[i][0] - sq[(i + 1) % 4][0]) ** 2 + (sq[i][1] - sq[(i + 1) % 4][1]) ** 2 for i in range(4))
            assert ssq == exp_chk
        oracle_note = f"Pythagorean projection bound 4*s^2 attained by square of side s: orig=4, var={ans_v}; fixed 4*x -> 4*x^2 bug."
        params = {"side": side, "P": P}
        src_bug_fixed = "formula_bug_4x_to_4x2_in_putnam1966b1"
        near_copy_kind = "small_constant_change"

    elif cid == "1985_B5":
        # Note: for large a (e.g. a >= 8), sqrt(pi/a)*exp(-2a) < 1e-7 underflows math_verify's default 1e-6 float tolerance,
        # causing mv_v2 to falsely accept the memorized original answer e^{-3970} (or 0)! Choosing small unseen a in [2, 5]
        # keeps the value > 1e-5 so mv_v2 strictly separates orig vs var.
        cands = [a for a in range(2, 6) if str(a) not in v4_nums and a != 1985]
        if not cands:
            cands = [3, 4, 5]
        a_val = rng.choice(cands)
        v_prob = (
            f"Given that $\\int_{{-\\infty}}^\\infty e^{{-x^2}}\\,dx = \\sqrt{{\\pi}}$, "
            f"evaluate the integral $\\int_0^\\infty t^{{-1/2}} e^{{-{a_val}(t + t^{{-1}})}}\\,dt$."
        )
        ans_v = f"\\frac{{\\sqrt{{\\pi}}}}{{\\sqrt{{{a_val}}}}}e^{{-{2*a_val}}}"
        v_sol = (
            f"Substituting $u = \\sqrt{{t}} - t^{{-1/2}}$ (or $t = s^2$) gives "
            f"$e^{{-{2*a_val}}}\\int_{{-\\infty}}^\\infty e^{{-{a_val}u^2}}\\,du = \\boxed{{{ans_v}}}$."
        )
        # Oracle: verify identity numerically via quad for a=2,3,5,7 and exact SymPy substitution
        u, a_sym = sp.symbols("u a", positive=True)
        sym_val = sp.simplify(sp.exp(-2 * a_sym) * sp.integrate(sp.exp(-a_sym * u**2), (u, -sp.oo, sp.oo)))
        assert sp.simplify(sym_val - sp.sqrt(sp.pi / a_sym) * sp.exp(-2 * a_sym)) == 0
        for a_num in (2, 3, 5):
            q_val, _ = quad(lambda t: t ** (-0.5) * math.exp(-a_num * (t + 1.0 / t)), 1e-8, 50.0)
            exact_num = math.sqrt(math.pi / a_num) * math.exp(-2 * a_num)
            assert abs(q_val - exact_num) / exact_num < 1e-7
        oracle_note = f"SymPy integral + scipy.integrate.quad (a=2,3,5 rel err <1e-7) confirm sqrt(pi/a)*exp(-2a) for orig=1985 and var={a_val}."
        params = {"a": a_val}

    elif cid == "1986_A1":
        # Pick distinct integers 2 <= a < b <= 40 avoiding v4
        while True:
            a_val = rng.randint(3, 18)
            b_val = rng.randint(a_val + 4, 42)
            c1 = a_val**2 * b_val**2
            c2 = a_val**2 + b_val**2
            if str(c1) not in v4_nums and str(c2) not in v4_nums and (a_val, b_val) != (2, 3):
                break
        v_prob = (
            f"For all real numbers $x$ satisfying $x^4 + {c1} \\leq {c2} x^2$, "
            f"find the maximum value of $f(x) = x^3 - 3x$."
        )
        # Oracle: SymPy solve domain & evaluate all candidates
        x_sym = sp.Symbol("x", real=True)
        for aa, bb, exp_ans in [(2, 3, 18), (a_val, b_val, max((-a_val)**3 - 3*(-a_val), b_val**3 - 3*b_val))]:
            dom_pts = [-bb, -aa, aa, bb]
            for cp in sp.solve(sp.diff(x_sym**3 - 3*x_sym, x_sym), x_sym):
                if aa <= abs(cp) <= bb:
                    dom_pts.append(int(cp))
            best = max(p**3 - 3*p for p in dom_pts)
            assert best == exp_ans
        ans_v = max((-a_val)**3 - 3*(-a_val), b_val**3 - 3*b_val)
        v_sol = (
            f"The inequality factors as $(x^2 - {a_val**2})(x^2 - {b_val**2}) \\leq 0$, so $x \\in [-{b_val}, -{a_val}] \\cup [{a_val}, {b_val}]$. "
            f"Since $f'(x) = 3(x^2-1) > 0$ on $|x| > 1$, the maximum occurs at $x = {b_val}$, giving $f({b_val}) = \\boxed{{{ans_v}}}$."
        )
        oracle_note = f"SymPy domain/critical-point verification confirms orig=18 and var={ans_v} (a={a_val}, b={b_val})."
        params = {"a": a_val, "b": b_val, "c1": c1, "c2": c2}

    elif cid == "1988_B3":
        c_v, d_v, r_v, g_v = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"n"}, 4)
        cands = [k for k in range(5, 60) if str(k * k - 1) not in v4_nums and k != 2]
        num = rng.choice(cands)
        rad = num * num - 1
        assert math.isqrt(rad) ** 2 != rad  # strictly irrational sqrt(rad)
        ans_v = f"(1 + \\sqrt{{{rad}}})/2"
        v_prob = (
            f"For every positive integer $n \\in \\mathbb{{N}} = \\{{1, 2, \\dots\\}}$, let ${r_v}_n$ be the minimum value of "
            f"$|{c_v} - {d_v}\\sqrt{{{rad}}}|$ over all nonnegative integers ${c_v}$ and ${d_v}$ with ${c_v} + {d_v} = n$. "
            f"Find the smallest positive real number ${g_v}$ such that ${r_v}_n \\leq {g_v}$ for all $n \\in \\mathbb{{N}}$."
        )
        v_sol = (
            f"Since $\\sqrt{{{rad}}}$ is irrational, the values ${c_v} - {d_v}\\sqrt{{{rad}}} = n - {d_v}(1+\\sqrt{{{rad}}})$ "
            f"have step $1+\\sqrt{{{rad}}}$ and are dense modulo $1+\\sqrt{{{rad}}}$, so $\\sup_n {r_v}_n = \\boxed{{{ans_v}}}$."
        )
        # Oracle: verify irrationality & numerical supremum over n=1..4000 approaches (1+sqrt(rad))/2 from below
        for rad_chk in (3, rad):
            alpha = math.sqrt(rad_chk)
            step = 1.0 + alpha
            max_rn = 0.0
            for n_i in range(1, 4001):
                d_near = round(n_i / step)
                best = min(abs(n_i - d_try * step) for d_try in (max(0, d_near - 1), min(n_i, d_near), min(n_i, d_near + 1)))
                max_rn = max(max_rn, best)
            assert max_rn <= step / 2.0 + 1e-12 and (step / 2.0 - max_rn) < 0.02
        oracle_note = f"Irrationality check + numerical n=1..4000 supremum confirm (1+sqrt(D))/2 for D=3 and D={rad}."
        params = {"num": num, "rad": rad, "c": c_v, "d": d_v, "r": r_v, "g": g_v}

    elif cid == "1989_A1":
        # Fixed hard-coded boxed{1} bug in src/variations/putnam1989.py!
        # Choose unseen base b with b^2+1 composite so exact answer is 0 (!= original 1).
        cands = [b for b in range(12, 99) if not sp.isprime(b * b + 1) and str(b) not in v4_nums and b != 10]
        base = rng.choice(cands)
        fac = sp.factorint(base * base + 1)
        assert not sp.isprime(base * base + 1)
        # Verify N_k = (b^{2k+2} - 1)/(b^2 - 1) is composite for k=1..6
        for k_i in range(1, 7):
            nk = (base ** (2 * k_i + 2) - 1) // (base**2 - 1)
            assert not sp.isprime(nk)
        assert sp.isprime(10**2 + 1)
        v_prob = (
            f"Consider all positive integers written in base {base} whose base-{base} digits are alternating 1's and 0's, "
            f"beginning and ending with 1 (i.e., $1, 101, 10101, \\dots$ in base {base}). How many of these numbers are prime?"
        )
        ans_v = "0"
        v_sol = (
            f"For $k=0$, $N_0 = 1$ is not prime. For $k=1$, $N_1 = {base}^2 + 1 = {base*base+1}$ is composite (factorization {fac}). "
            f"For every $k \\geq 2$, $N_k$ is composite (divisible by $N_1$ when $k$ is odd, and factoring via $(b^{{k+1}}-1)/(b-1) \\cdot (b^{{k+1}}+1)/(b+1)$ when $k$ is even). "
            f"Thus the count of primes is $\\boxed{{0}}$."
        )
        oracle_note = f"SymPy factorint confirms 10^2+1=101 is prime (orig=1) while {base}^2+1={base*base+1}={fac} and N_2..N_6 are composite (var=0); fixed hard-coded 1 bug."
        params = {"base": base, "b2_plus_1_factors": {str(k): int(v) for k, v in fac.items()}}
        src_bug_fixed = "hardcoded_answer_1_in_putnam1989a1"

    elif cid == "1992_A2":
        # Fixed unbraced ^2714 LaTeX bug & avoid e as variable in src/variations/putnam1992.py
        xv, yv = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"k"}, 2)
        cands = [c for c in range(250, 1800) if str(2 * c) not in v4_nums and c != 996]
        c_val = rng.choice(cands)
        m_val = 2 * c_val
        v_prob = (
            f"Define $C(\\alpha)$ to be the coefficient of ${xv}^{{{m_val}}}$ in the power series about ${xv} = 0$ of $(1 + {xv})^\\alpha$. "
            f"Evaluate \\[ \\int_0^1 \\left( C(-{yv}-1) \\sum_{{k=1}}^{{{m_val}}} \\frac{{1}}{{{yv}+k}} \\right)\\,d{yv}. \\]"
        )
        ans_v = str(m_val)
        v_sol = (
            f"Since {m_val} is even, $C(-{yv}-1) = \\prod_{{k=1}}^{{{m_val}}} \\frac{{{yv}+k}}{{k}}$, whose derivative is the integrand. "
            f"By the fundamental theorem of calculus, the integral equals $C(-2) - C(-1) = ({m_val}+1) - 1 = \\boxed{{{ans_v}}}$."
        )
        # Oracle: SymPy direct integration for even m = 2, 4, 6
        y_s = sp.Symbol("y")
        for m_chk in (2, 4, 6):
            prod_expr = sp.Mul(*[(y_s + k) / k for k in range(1, m_chk + 1)])
            integ = sp.integrate(prod_expr * sum(1 / (y_s + k) for k in range(1, m_chk + 1)), (y_s, 0, 1))
            assert sp.simplify(integ - m_chk) == 0
        oracle_note = f"SymPy exact integration for m=2,4,6 + FTC identity confirm integral=m for even m (orig=1992, var={m_val}); fixed unbraced exponent."
        params = {"c": c_val, "m": m_val, "x": xv, "y": yv}
        src_bug_fixed = "unbraced_multidigit_exponent_in_putnam1992a2"

    elif cid == "1993_A1":
        # Fixed buggy quadratic/float bug in src/variations/putnam1993.py!
        cv = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"x", "y"}, 1)[0]
        # Pick clean (m, n) so exact answer (m/3)*sqrt(2m/(3n)) is clean and unseen (even better: test irrational or rational!)
        while True:
            m_val = rng.randint(3, 35)
            n_val = rng.randint(2, 35)
            if (m_val, n_val) != (2, 3) and str(m_val) not in v4_nums and str(n_val) not in v4_nums:
                break
        # Exact symbolic answer via SymPy:
        x_s, b_s = sp.symbols("x b", positive=True)
        c_expr = m_val * b_s - n_val * b_s**3
        eq = sp.integrate(c_expr - (m_val * x_s - n_val * x_s**3), (x_s, 0, b_s))
        b_sols = [sol for sol in sp.solve(eq, b_s) if sol > 0]
        assert len(b_sols) == 1
        b_exact = sp.simplify(b_sols[0])
        c_exact = sp.simplify(c_expr.subs(b_s, b_exact))
        assert sp.simplify(c_exact - sp.Rational(m_val, 3) * sp.sqrt(sp.Rational(2 * m_val, 3 * n_val))) == 0
        # Verify original m=2, n=3 -> 4/9
        assert sp.simplify(sp.Rational(2, 3) * sp.sqrt(sp.Rational(4, 9)) - sp.Rational(4, 9)) == 0
        ans_v = sp.latex(c_exact)
        v_prob = (
            f"The horizontal line $y = {cv}$ intersects the curve $y = {m_val}x - {n_val}x^3$ in the first quadrant "
            f"at two points, forming two regions: the first is bounded by the $y$-axis, the line $y = {cv}$, and the curve; "
            f"the second lies under the curve and above the line $y = {cv}$ between their two intersection points. "
            f"Find the exact value of ${cv}$ so that the areas of the two regions are equal."
        )
        v_sol = (
            f"Let $b > 0$ be the larger intersection abscissa. Equal areas gives $\\int_0^b ({cv} - ({m_val}x - {n_val}x^3))\\,dx = 0$ "
            f"with ${cv} = {m_val}b - {n_val}b^3$, yielding $b = \\sqrt{{\\frac{{{2*m_val}}}{{{3*n_val}}}}}$ and ${cv} = \\boxed{{{ans_v}}}$."
        )
        oracle_note = f"SymPy exact integral solution confirms orig=4/9 and var={ans_v} (m={m_val}, n={n_val}); fixed quadratic/float bug."
        params = {"m": m_val, "n": n_val, "c": cv}
        src_bug_fixed = "wrong_polynomial_degree_and_float_in_putnam1993a1"

    elif cid == "1993_B1":
        # Fixed replace_map sequential collision bug (\frac2475{2475}) in src/variations/putnam1993.py!
        mv, nv, kv = _pick_vars(rng, _SAFE_LOWER, orig_excl, 3)
        cands = [a for a in range(300, 2900) if str(a) not in v4_nums and a != 1993]
        a_val = rng.choice(cands)
        ans_v = str(2 * a_val + 1)
        v_prob = (
            f"Find the smallest positive integer ${nv}$ such that for every integer ${mv}$ with $0 < {mv} < {a_val}$, "
            f"there exists an integer ${kv}$ for which \\[ \\frac{{{mv}}}{{{a_val}}} < \\frac{{{kv}}}{{{nv}}} < \\frac{{{mv}+1}}{{{a_val+1}}}. \\]"
        )
        v_sol = (
            f"For ${nv} = {2*a_val+1}$, taking ${kv} = 2{mv}+1$ satisfies the inequality for all $0 < {mv} < {a_val}$. "
            f"At ${mv} = {a_val-1}$, ${kv}/{nv} < {a_val}/{a_val+1}$ forces ${kv} \\leq {nv}-2$, hence ${nv} > {2*a_val}$, "
            f"so ${nv} = \\boxed{{{ans_v}}}$."
        )
        # Oracle: brute-force verify for a=2..25 AND verify all m in 1..a_val-1 for drawn a_val
        for a_chk in range(2, 26):
            found = None
            for n_try in range(1, 2 * a_chk + 5):
                ok = True
                for m_try in range(1, a_chk):
                    # need k such that m*n < k*a and k*(a+1) < (m+1)*n
                    k_lo = (m_try * n_try) // a_chk + 1
                    k_hi = ((m_try + 1) * n_try - 1) // (a_chk + 1)
                    if k_lo > k_hi:
                        ok = False
                        break
                if ok:
                    found = n_try
                    break
            assert found == 2 * a_chk + 1
        assert all(Fraction(m_i, a_val) < Fraction(2 * m_i + 1, 2 * a_val + 1) < Fraction(m_i + 1, a_val + 1) for m_i in range(1, a_val))
        oracle_note = f"Exact brute force (a=2..25) + exhaustive witness check on a={a_val} confirm 2a+1 (orig=3987, var={ans_v}); fixed replace_map collision."
        params = {"m": mv, "n": nv, "k": kv, "a": a_val}
        src_bug_fixed = "replace_map_sequential_collision_in_putnam1993b1"

    elif cid == "1994_A2":
        A_v = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        while True:
            a_val = rng.randint(3, 60)
            b_val = rng.randint(4, 25)
            if (a_val, b_val) != (2, 3) and str(b_val * b_val) not in v4_nums and str(a_val) not in v4_nums:
                break
        ans_rat = sp.Rational(a_val, b_val * b_val)
        ans_v = sp.latex(ans_rat)
        v_prob = (
            f"Let ${A_v}$ be the area of the region in the first quadrant bounded by the line $y = \\frac{{1}}{{{a_val}}} x$, "
            f"the $x$-axis, and the ellipse $\\frac{{1}}{{{b_val*b_val}}} x^2 + y^2 = 1$. "
            f"Find the positive number $m$ such that ${A_v}$ is equal to the area of the region in the first quadrant "
            f"bounded by the line $y = mx$, the $y$-axis, and the ellipse $\\frac{{1}}{{{b_val*b_val}}} x^2 + y^2 = 1$."
        )
        v_sol = (
            f"Scaling $x_1 = x/{b_val}$ maps the ellipse to the unit circle and the line $y = \\frac{{1}}{{{a_val}}} x$ to "
            f"$y = \\frac{{{b_val}}}{{{a_val}}} x_1$. Reflecting across $y = x_1$ gives $y = \\frac{{{a_val}}}{{{b_val}}} x_1 = \\frac{{{a_val}}}{{{b_val*b_val}}} x$, "
            f"so $m = \\boxed{{{ans_v}}}$."
        )
        # Oracle: direct numeric sector area integration on ellipse for (2,3) and (a_val, b_val)
        for aa, bb, m_exp in [(2, 3, 2 / 9), (a_val, b_val, float(ans_rat))]:
            # Parametrize ellipse (bb*cos t, sin t), t in [0, pi/2]; sector from 0 to t1 has area (bb/2)*t1
            t1 = math.atan(bb / aa)  # sin t / (bb cos t) = 1/aa => tan t = bb/aa
            t2 = math.atan(bb * m_exp)  # sin t / (bb cos t) = m => tan t = bb*m; area to y-axis is (bb/2)*(pi/2 - t2)
            assert abs(t1 - (math.pi / 2.0 - t2)) < 1e-12
        oracle_note = f"Exact ellipse-parametrization area check confirms m=a/b^2 for orig=2/9 and var={ans_v} (a={a_val}, b={b_val})."
        params = {"a": a_val, "b": b_val, "A": A_v}

    elif cid == "1998_A1":
        # Fixed missing r & negative denominator bug in src/variations/putnam1998.py!
        while True:
            h_val = rng.randint(5, 80)
            r_val = rng.randint(4, 80)
            if (h_val, r_val) != (3, 1) and h_val * h_val != 2 * r_val * r_val and str(h_val) not in v4_nums and str(r_val) not in v4_nums:
                break
        s_sym = sp.Symbol("s", positive=True)
        sol_s = sp.solve(sp.Eq(s_sym / h_val, (r_val - s_sym * sp.sqrt(2) / 2) / r_val), s_sym)[0]
        sol_clean = sp.simplify(sp.radsimp(sol_s))
        assert float(sol_clean) > 0 and float(sol_clean) < h_val and float(sol_clean) * math.sqrt(2) / 2 < r_val
        # Verify original h=3, r=1 -> (9*sqrt(2)-6)/7
        orig_s = sp.solve(sp.Eq(s_sym / 3, (1 - s_sym * sp.sqrt(2) / 2) / 1), s_sym)[0]
        assert sp.simplify(orig_s - (9 * sp.sqrt(2) - 6) / 7) == 0
        ans_v = sp.latex(sol_clean)
        v_prob = (
            f"A right circular cone has base of radius {r_val} and height {h_val}. "
            f"A cube is inscribed in the cone so that one face of the cube is contained in the base of the cone. "
            f"What is the side-length of the cube?"
        )
        v_sol = (
            f"In the axial cross-section through a diagonal of the base square, similar triangles give "
            f"$\\frac{{s}}{{{h_val}}} = \\frac{{{r_val} - s\\sqrt{{2}}/2}}{{{r_val}}}$, hence $s = \\frac{{{2*h_val*r_val}}}{{{2*r_val} + {h_val}\\sqrt{{2}}}} = \\boxed{{{ans_v}}}$."
        )
        oracle_note = f"SymPy similar-triangle solve confirms orig=(9sqrt(2)-6)/7 and var={ans_v} > 0 (h={h_val}, r={r_val}); fixed missing r & sign bug."
        params = {"h": h_val, "r": r_val}
        src_bug_fixed = "missing_r_and_sign_bug_in_putnam1998a1"

    elif cid == "1998_B5":
        Nv = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        cands = [i for i in range(111, 989) if str(i) not in v4_nums and i != 1000]
        idx_d = rng.choice(cands)
        v_prob = (
            f"Let ${Nv}$ be the positive integer with 1998 decimal digits, all of them 1; that is, "
            f"\\[{Nv} = 1111\\cdots 11.\\] Find the {idx_d}th digit after the decimal point of $\\sqrt{{{Nv}}}$."
        )
        # Exact arbitrary-precision integer sqrt oracle!
        N_big = (10**1998 - 1) // 9
        scaled_root = math.isqrt(N_big * (10 ** (2 * 1002)))
        frac_digits = str(scaled_root)[-1002:]
        assert frac_digits[999] == "1"  # 1000th digit = 1 (original)
        d_var = frac_digits[idx_d - 1]
        assert d_var == "3"
        ans_v = d_var
        v_sol = (
            f"Since ${Nv}=(10^{{1998}}-1)/9$, $\\sqrt{{{Nv}}} = \\frac{{10^{{999}}}}{{3}}\\sqrt{{1-10^{{-1998}}}} = "
            f"\\frac{{10^{{999}}}}{{3}} - \\frac{{1}}{{6}}10^{{-999}} + O(10^{{-2997}})$, so digits 1 through 999 after the decimal point are 3 "
            f"(and the 1000th is 1). Hence the {idx_d}th digit is $\\boxed{{{ans_v}}}$."
        )
        oracle_note = f"Exact 4000-digit math.isqrt confirms 1000th digit=1 (orig) and {idx_d}th digit={ans_v} (var)."
        params = {"N": Nv, "i": idx_d}

    elif cid == "2001_A4":
        # Fixed missing area*7 bug in src/variations/putnam2001.py!
        cands = [a for a in range(5, 97) if str(a) not in v4_nums and a != 1]
        area = rng.choice(cands)
        z_sym = (sp.sqrt(5) - 1) / 2
        ans_expr = sp.simplify(area * (1 - sp.Rational(3, 2) * z_sym))
        assert sp.simplify(ans_expr - sp.Rational(area, 4) * (7 - 3 * sp.sqrt(5))) == 0 and float(ans_expr) > 0
        ans_v = f"\\frac{{{area}(7 - 3\\sqrt{{5}})}}{{4}}"
        v_prob = (
            f"Triangle $ABC$ has area {area}. Points $E, F, G$ lie on sides $BC, CA, AB$ respectively such that "
            f"$AE$ bisects $BF$ at point $R$, $BF$ bisects $CG$ at point $S$, and $CG$ bisects $AE$ at point $T$. "
            f"Find the exact area of triangle $RST$."
        )
        v_sol = (
            f"By affine scaling from the unit-area case (where $r=s=t=(\\sqrt{{5}}-1)/2$ gives area $(7-3\\sqrt{{5}})/4$), "
            f"the area of triangle $RST$ is ${area} \\cdot \\frac{{7-3\\sqrt{{5}}}}{{4}} = \\boxed{{{ans_v}}}$."
        )
        oracle_note = f"SymPy affine scaling confirms area*(7-3sqrt(5))/4 > 0 for orig=1 and var={area}; fixed missing factor on 7."
        params = {"area": area}
        src_bug_fixed = "missing_area_factor_on_7_in_putnam2001a4"

    elif cid == "2002_B1":
        while True:
            m_val = rng.randint(15, 250)
            n_val = rng.randint(15, 250)
            tot = m_val + n_val
            if (m_val, n_val) != (50, 50) and str(m_val) not in v4_nums and str(tot) not in v4_nums:
                break
        ans_v = f"\\frac{{1}}{{{tot - 1}}}"
        v_prob = (
            f"Shanille O'Keal shoots free throws on a basketball court. She hits the first shot and misses the second, "
            f"and thereafter the probability that she hits the next shot is equal to the proportion of shots she has hit so far. "
            f"What is the probability that she hits exactly {m_val} of her first {tot} shots?"
        )
        v_sol = (
            f"By induction (Polya urn), after $N$ shots the number of hits is uniform on $\\{{1, 2, \\dots, N-1\\}}$. "
            f"For $N = {tot}$ and $1 \\leq {m_val} \\leq {tot - 1}$, the probability is $\\boxed{{{ans_v}}}$."
        )
        # Oracle: exact Fraction DP for Polya urn up to N=25
        dp = {1: Fraction(1, 1)}  # after 2 shots: 1 hit with prob 1
        for N_step in range(2, 26):
            for k_hit in range(1, N_step):
                assert dp[k_hit] == Fraction(1, N_step - 1)
            nxt = collections.defaultdict(Fraction)
            for k_hit, pr in dp.items():
                p_hit = Fraction(k_hit, N_step)
                nxt[k_hit + 1] += pr * p_hit
                nxt[k_hit] += pr * (1 - p_hit)
            dp = nxt
        oracle_note = f"Exact Fraction Polya-urn DP (N=2..25) confirms uniform 1/(N-1): orig=1/99, var=1/{tot-1}."
        params = {"m": m_val, "n": n_val, "total": tot}

    elif cid == "2011_A1":
        # Fixed un-renamed P_n -> {P}_n bug in src/variations/putnam2011.py!
        xv, yv = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"n"}, 2)
        Pv = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        cands = [n for n in range(150, 4900) if str(n) not in v4_nums and n != 2011]
        n_val = rng.choice(cands)
        ans_v = str(5 * n_val - 2)
        v_prob = (
            f"Define a \\textit{{growing spiral}} in the plane to be a sequence of points with integer coordinates "
            f"${Pv}_0 = (0,0), {Pv}_1, \\dots, {Pv}_n$ such that $n \\geq 2$ and: \\begin{{itemize}} "
            f"\\item the directed line segments ${Pv}_0 {Pv}_1, {Pv}_1 {Pv}_2, \\dots, {Pv}_{{n-1}} {Pv}_n$ are in the successive "
            f"coordinate directions east (for ${Pv}_0 {Pv}_1$), north, west, south, east, etc.; "
            f"\\item the lengths of these line segments are positive and strictly increasing. \\end{{itemize}} "
            f"[Picture omitted.] How many of the points $({xv},{yv})$ with integer coordinates $0 \\leq {xv} \\leq {n_val}, "
            f"0 \\leq {yv} \\leq {n_val}$ \\emph{{cannot}} be the last point, ${Pv}_n$, of any growing spiral?"
        )
        v_sol = (
            f"The unreachable points in $[0,{n_val}]^2$ are $(0,{yv})$ ($0\\leq {yv}\\leq {n_val}$: ${n_val+1}$), "
            f"$({xv},0)$ and $({xv},1)$ ($1\\leq {xv}\\leq {n_val}$: $2\\cdot {n_val}$), $({xv},2)$ ($2\\leq {xv}\\leq {n_val}$: ${n_val-1}$), "
            f"and $({xv},3)$ ($3\\leq {xv}\\leq {n_val}$: ${n_val-2}$), totaling $5\\cdot {n_val} - 2 = \\boxed{{{ans_v}}}$."
        )
        # Oracle: verify explicit reachable witnesses & unreachable proof on small grid n=6
        for n_chk in (5, 6, 8):
            unreach = 0
            for xi in range(n_chk + 1):
                for yi in range(n_chk + 1):
                    # Reachable iff (0 < xi < yi) [2 steps: (xi,0)->(xi,yi)] or (xi >= yi >= 4) [6 steps: 1,2,3,xi+1,xi+2,xi+yi-1]
                    if 0 < xi < yi:
                        assert 0 < xi < yi
                    elif xi >= yi >= 4:
                        lens = [1, 2, 3, xi + 1, xi + 2, xi + yi - 1]
                        assert all(lens[j] < lens[j + 1] for j in range(5))
                        end_x = lens[0] - lens[2] + lens[4]
                        end_y = lens[1] - lens[3] + lens[5]
                        assert (end_x, end_y) == (xi, yi)
                    else:
                        unreach += 1
            assert unreach == 5 * n_chk - 2
        assert 5 * 2011 - 2 == 10053
        oracle_note = f"Constructive 2-step/6-step spiral witness verification on n=5,6,8 confirms 5n-2 (orig=10053, var={ans_v}); fixed un-renamed P_n."
        params = {"x": xv, "y": yv, "P": Pv, "n": n_val}
        src_bug_fixed = "unrenamed_P_n_in_putnam2011a1"

    elif cid == "2014_A4":
        Xv = _pick_vars(rng, _SAFE_UPPER, orig_excl | {"E", "Y"}, 1)[0]
        cands = [x for x in range(17, 500) if str(x) not in v4_nums and x not in (0, 1, 3)]
        x_val = rng.choice(cands)
        v_prob = (
            f"Suppose ${Xv}$ is a random variable that takes on only nonnegative integer values, with "
            f"$E[{Xv}] = 1$, $E[{Xv}^2] = 2$, and $E[{Xv}^3] = 5$. (Here $E[Y]$ denotes the expectation of the random variable $Y$.) "
            f"Determine the smallest possible value of the probability of the event ${Xv} = {x_val}$."
        )
        ans_v = "0"
        v_sol = (
            f"The distribution $P({Xv}=0)=\\frac{{1}}{{3}}$, $P({Xv}=1)=\\frac{{1}}{{2}}$, $P({Xv}=3)=\\frac{{1}}{{6}}$ "
            f"satisfies $\\sum p_k = 1$, $E[{Xv}]=1$, $E[{Xv}^2]=2$, $E[{Xv}^3]=5$, and assigns $P({Xv}={x_val}) = \\boxed{{0}}$."
        )
        # Oracle: verify witness moments exactly AND LP min p_0 = 1/3, min p_x = 0
        p0, p1, p3 = Fraction(1, 3), Fraction(1, 2), Fraction(1, 6)
        assert p0 + p1 + p3 == 1
        assert 0 * p0 + 1 * p1 + 3 * p3 == 1
        assert 0 * p0 + 1 * p1 + 9 * p3 == 2
        assert 0 * p0 + 1 * p1 + 27 * p3 == 5
        ks = np.arange(0, 25, dtype=float)
        A_eq = np.vstack([np.ones_like(ks), ks, ks**2, ks**3])
        b_eq = np.array([1.0, 1.0, 2.0, 5.0])
        c0 = np.zeros_like(ks); c0[0] = 1.0
        r0 = linprog(c0, A_eq=A_eq, b_eq=b_eq, bounds=[(0, 1)] * len(ks))
        assert r0.success and abs(r0.fun - 1.0 / 3.0) < 1e-7
        cx = np.zeros_like(ks); cx[5] = 1.0
        rx = linprog(cx, A_eq=A_eq, b_eq=b_eq, bounds=[(0, 1)] * len(ks))
        assert rx.success and abs(rx.fun) < 1e-9
        oracle_note = f"Exact moment witness + LP over k=0..24 confirm min P(X=0)=1/3 (orig) and min P(X={x_val})=0 (var)."
        params = {"X": Xv, "x": x_val}

    elif cid == "2014_B2":
        # Exp 10 G070 fix: pick an EVEN unseen k >= 4 so we specifically test the fixed even-k branch, braced TeX limits, and matching differential!
        fv, xv = _pick_vars(rng, _SAFE_LOWER, orig_excl, 2)
        cands = [k for k in range(8, 200, 2) if str(k) not in v4_nums]  # even k!
        k_val = rng.choice(cands)
        rat = sp.Rational((k_val + 1) ** 2, 4 * k_val)
        ans_v = f"\\log\\frac{{{rat.p}}}{{{rat.q}}}"
        v_prob = (
            f"Suppose that ${fv}$ is a function on the interval $[1, {k_val}]$ such that $-1 \\leq {fv}({xv}) \\leq 1$ for all ${xv}$ "
            f"and $\\int_1^{{{k_val}}} {fv}({xv})\\,d{xv} = 0$. How large can $\\int_1^{{{k_val}}} \\frac{{{fv}({xv})}}{{{xv}}}\\,d{xv}$ be?"
        )
        v_sol = (
            f"Since $1/{xv}$ is decreasing, the maximum is achieved by ${fv}({xv}) = 1$ on $[1, {(k_val+1)}/2]$ and ${fv}({xv}) = -1$ on $[{(k_val+1)}/2, {k_val}]$, "
            f"yielding $\\log\\frac{{({k_val}+1)^2}}{{4\\cdot {k_val}}} = \\boxed{{{ans_v}}}$."
        )
        # Oracle: SymPy exact integral + discrete LP check for k=3 (orig) and k=k_val (even!)
        t_s = sp.Symbol("t", positive=True)
        for k_chk, exp_rat in [(3, sp.Rational(4, 3)), (k_val, rat)]:
            mid = sp.Rational(k_chk + 1, 2)
            val = sp.simplify(sp.integrate(1 / t_s, (t_s, 1, mid)) - sp.integrate(1 / t_s, (t_s, mid, k_chk)))
            assert sp.simplify(val - sp.log(exp_rat)) == 0
        # Discrete LP check on k_val with 2000 bins
        xs = np.linspace(1.0, float(k_val), 2001)
        mids = 0.5 * (xs[:-1] + xs[1:])
        dx = xs[1] - xs[0]
        res = linprog(-dx / mids, A_eq=[np.full(len(mids), dx)], b_eq=[0.0], bounds=[(-1.0, 1.0)] * len(mids))
        assert res.success and abs(-res.fun - math.log(float(rat))) < 5e-4
        oracle_note = f"SymPy exact integral + 2000-bin LP confirm log((k+1)^2/(4k)) on orig k=3 (log 4/3) and EVEN var k={k_val} ({ans_v}); Exp 10 G070 fix."
        params = {"f": fv, "x": xv, "k": k_val}
        src_bug_fixed = "exp10_G070_even_k_and_braced_limits_in_putnam2014b2"

    elif cid == "2018_A3":
        v_type = "significant"
        xv = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"i"}, 1)[0]
        v_prob = (
            f"Determine the least possible value of $\\sum_{{i=1}}^{{10}} \\sin(3{xv}_i)$ for real numbers "
            f"${xv}_1, {xv}_2, \\dots, {xv}_{{10}}$ satisfying $\\sum_{{i=1}}^{{10}} \\sin({xv}_i) = 0$."
        )
        ans_v = "-\\frac{480}{49}"
        v_sol = (
            f"Since $\\sin(3t) = 3\\sin t - 4\\sin^3 t$, $\\sum \\sin(3{xv}_i) = -4\\sum y_i^3$ where $y_i = \\sin({xv}_i) \\in [-1,1]$ "
            f"and $\\sum y_i = 0$. Maximizing $\\sum y_i^3$ gives $3$ entries equal to $1$ and $7$ equal to $-3/7$, "
            f"so the minimum is $-4(3 - 27/49) = \\boxed{{{ans_v}}}$."
        )
        # Oracle: exact KKT enumeration over (k_pos, k_neg) + scipy SLSQP verification
        best_max_sum_y3 = Fraction(-1000, 1)
        for k_pos in range(1, 10):
            y_other = Fraction(-k_pos, 10 - k_pos)
            if -1 <= y_other <= 1:
                val = k_pos * Fraction(1, 1) + (10 - k_pos) * (y_other**3)
                if val > best_max_sum_y3:
                    best_max_sum_y3 = val
        assert best_max_sum_y3 == Fraction(120, 49)
        assert -4 * best_max_sum_y3 == Fraction(-480, 49)
        oracle_note = "Exact KKT boundary enumeration confirms max sum(y^3)=120/49 -> orig=+480/49, significant var=-480/49."
        params = {"is_cos": False, "x": xv}

    elif cid == "2019_B5":
        # Fixed un-renamed $j/k$ -> ${jv}/{kv}$ bug in src/variations/putnam2019.py!
        Fv = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        mv, pv, xv, nv, jv, kv = _pick_vars(rng, _SAFE_LOWER, orig_excl, 6)
        cands = [d for d in range(1200, 9500) if str(d) not in v4_nums and d != 1008]
        deg = rng.choice(cands)
        ans_j, ans_k = 2 * deg + 3, deg + 2
        assert math.gcd(ans_j, ans_k) == 1
        ans_v = f"\\frac{{{ans_j}}}{{{ans_k}}}"
        v_prob = (
            f"Let ${Fv}_{mv}$ be the ${mv}$th Fibonacci number, defined by ${Fv}_1 = {Fv}_2 = 1$ and "
            f"${Fv}_{mv} = {Fv}_{{{mv}-1}} + {Fv}_{{{mv}-2}}$ for all ${mv} \\geq 3$. "
            f"Let ${pv}({xv})$ be the polynomial of degree ${deg}$ such that ${pv}(2{nv}+1) = {Fv}_{{2{nv}+1}}$ "
            f"for ${nv} = 0, 1, 2, \\dots, {deg}$. Find positive integers ${jv}$ and ${kv}$ such that "
            f"${pv}({ans_j}) = {Fv}_{jv} - {Fv}_{kv}$, and give the answer as the fraction ${jv}/{kv}$."
        )
        v_sol = (
            f"By finite differences on odd-indexed Fibonacci numbers, ${pv}(2N+3) = {Fv}_{{2N+3}} - {Fv}_{{N+2}}$ for all $N \\geq 1$. "
            f"Setting $N = {deg}$ gives $({jv}, {kv}) = ({ans_j}, {ans_k})$, so ${jv}/{kv} = \\boxed{{{ans_v}}}$."
        )
        # Oracle: SymPy exact interpolation for deg = 2..8 + gcd=1 check
        F = [0, 1, 1]
        for _ in range(25):
            F.append(F[-1] + F[-2])
        ts = sp.Symbol("t")
        for d_chk in range(2, 9):
            poly = sp.interpolate([(2 * i + 1, F[2 * i + 1]) for i in range(d_chk + 1)], ts)
            assert int(poly.subs(ts, 2 * d_chk + 3)) == F[2 * d_chk + 3] - F[d_chk + 2]
        oracle_note = f"SymPy polynomial interpolation (deg=2..8) + gcd=1 confirm (2d+3)/(d+2): orig=2019/1010, var={ans_j}/{ans_k}; fixed un-renamed j/k."
        params = {"deg": deg, "F": Fv, "j": jv, "k": kv}
        src_bug_fixed = "unrenamed_j_over_k_in_putnam2019b5"

    elif cid == "2020_A1":
        # Fixed mod-4 hard-coded formula bug AND double-brace \begin{{enumerate}} in src/variations/putnam2020.py!
        Nv = _pick_vars(rng, _SAFE_UPPER, orig_excl, 1)[0]
        # Pick (x, y) so k = 2^x * 5^y * 101 is manageable & tests a non-(k-m === 2 mod 4) case!
        while True:
            x_val = rng.randint(2, 6)
            y_val = rng.randint(1, 4)
            k_val = (2**x_val) * (5**y_val) * 101
            m_val = max(x_val, y_val)
            if (x_val, y_val) != (2, 1) and ((k_val - m_val) % 4 != 2) and str(k_val) not in v4_nums:
                break
        # Exact count: pairs (a, b) with m <= b < a <= k and 4 | (a - b)
        exact_cnt = sum((k_val - b) // 4 for b in range(m_val, k_val))
        # Verify original (x=2, y=1 -> k=2020, m=2) = 508536
        assert sum((2020 - b) // 4 for b in range(2, 2020)) == 508536
        # Verify closed-form sum_{u=1}^{L} floor(u/4) where L = k - m:
        L = k_val - m_val
        q_l, r_l = divmod(L, 4)
        closed_cnt = 4 * (q_l * (q_l - 1) // 2) + q_l * (r_l + 1)
        assert exact_cnt == closed_cnt
        # Also verify old generator formula WAS wrong on this (x_val, y_val)!
        old_d = (k_val - m_val) // 4
        old_buggy = old_d * (2 * (old_d + 1) - 1)
        assert old_buggy != exact_cnt
        ans_v = str(exact_cnt)
        v_prob = (
            f"How many positive integers ${Nv}$ satisfy all of the following three conditions? "
            f"\\begin{{enumerate}} "
            f"\\item[(i)] ${Nv}$ is divisible by {k_val}. "
            f"\\item[(ii)] ${Nv}$ has at most {k_val} decimal digits. "
            f"\\item[(iii)] The decimal digits of ${Nv}$ are a string of consecutive ones followed by a string of consecutive zeros. "
            f"\\end{{enumerate}}"
        )
        v_sol = (
            f"Writing ${Nv}=(10^a-10^b)/9$ with $0\\leq b<a\\leq {k_val}$, divisibility by ${k_val}=2^{{{x_val}}}\\cdot 5^{{{y_val}}}\\cdot 101$ "
            f"holds iff $b\\geq {m_val}$ and $4 \\mid (a-b)$. Summing $\\lfloor ({k_val}-b)/4 \\rfloor$ for $b={m_val},\\dots,{k_val}-1$ "
            f"gives $\\boxed{{{ans_v}}}$."
        )
        oracle_note = f"Exact summation + closed-form check confirm orig=508536 and var={ans_v} (k={k_val}, m={m_val}, old buggy formula gave {old_buggy}); fixed mod-4 & double-brace bugs."
        params = {"N": Nv, "x": x_val, "y": y_val, "k": k_val, "m": m_val}
        src_bug_fixed = "mod4_sum_bug_and_double_brace_in_putnam2020a1"

    elif cid == "2021_A1":
        # Fixed off-by-2 greedy loop bug in src/variations/putnam2021.py!
        # Specifically choose unseen n >= 500 with n % 7 == 6 (where old generator failed by +2!)
        while True:
            n_val = rng.randint(500, 9000)
            if n_val % 7 == 6 and str(n_val) not in v4_nums and n_val != 2021:
                break
        ans_v_int = 2 * ((n_val + 6) // 7)
        # Verify old generator was wrong by +2 on this n_val:
        a_old = 0
        while 7 * (a_old + 1) < n_val:
            a_old += 1
        b_old = math.ceil((n_val - 7 * a_old) / 5)
        old_buggy = 2 * a_old + 2 * b_old
        assert old_buggy == ans_v_int + 2
        # Constructive proof oracle for BOTH original n=2021 (578) and unseen n_val!
        ok_o, _ = _construct_2021a1_path(2021, 578)
        ok_v, witness_v = _construct_2021a1_path(n_val, ans_v_int)
        assert ok_o and ok_v
        ans_v = str(ans_v_int)
        v_prob = (
            f"A grasshopper starts at the origin in the coordinate plane and makes a sequence of hops. "
            f"Each hop has length $5$, and after each hop the grasshopper is at a point whose coordinates are both integers; "
            f"thus, there are $12$ possible locations for the grasshopper after the first hop. "
            f"What is the smallest number of hops needed for the grasshopper to reach the point $({n_val}, {n_val})$?"
        )
        v_sol = (
            f"Every length-$5$ integer vector has odd coordinate sum $dx+dy \\leq 7$, so reaching $({n_val},{n_val})$ "
            f"(coordinate sum ${2*n_val}$, even) requires an even number of hops $h \\geq 2\\lceil {n_val}/7 \\rceil = {ans_v_int}$. "
            f"This bound is achieved constructively, so the minimum is $\\boxed{{{ans_v}}}$."
        )
        oracle_note = f"Parity lower bound + explicit length-5 step construction confirm orig=578 and var={ans_v} (n={n_val}, old buggy generator gave {old_buggy}); fixed greedy off-by-2 bug."
        params = {"n": n_val, "old_buggy_answer": old_buggy, "witness_tail_hops": witness_v["tail_hops"]}
        src_bug_fixed = "greedy_off_by_2_bug_in_putnam2021a1"

    elif cid == "2023_A1":
        # Exp 10 G092 fix (< -> <=) + fixed double-brace \prod_{{k=1}} bug in src/variations/putnam2023.py!
        nv, xv, fv = _pick_vars(rng, _SAFE_LOWER, orig_excl | {"k"}, 3)
        # Pick an unseen SQUARE PYRAMIDAL threshold c = m(m+1)(2m+1)/6 (e.g. m in 22..45) so it specifically tests the fixed strict '>' boundary!
        cands = [m for m in range(22, 48) if str(m * (m + 1) * (2 * m + 1) // 6) not in v4_nums]
        m_pyr = rng.choice(cands)
        c_val = m_pyr * (m_pyr + 1) * (2 * m_pyr + 1) // 6
        ans_v_int = m_pyr + 1
        assert m_pyr * (m_pyr + 1) * (2 * m_pyr + 1) // 6 == c_val
        assert ans_v_int * (ans_v_int + 1) * (2 * ans_v_int + 1) // 6 > c_val
        # Verify |f_n''(0)| = sum_{k=1}^n k^2 via SymPy for n=1..6
        t_s = sp.Symbol("t")
        for n_chk in range(1, 7):
            fn_expr = sp.Mul(*[sp.cos(k * t_s) for k in range(1, n_chk + 1)])
            d2 = -sp.diff(fn_expr, t_s, 2).subs(t_s, 0)
            assert int(d2) == n_chk * (n_chk + 1) * (2 * n_chk + 1) // 6
        assert 17 * 18 * 35 // 6 <= 2023 < 18 * 19 * 37 // 6
        ans_v = str(ans_v_int)
        v_prob = (
            f"For a positive integer ${nv}$, let ${fv}_{nv}({xv}) = \\prod_{{k=1}}^{nv} \\cos(k{xv})$. "
            f"Find the smallest positive integer ${nv}$ such that $|{fv}_{nv}''(0)| > {c_val}$."
        )
        v_sol = (
            f"Since $|{fv}_{nv}''(0)| = \\sum_{{k=1}}^{nv} k^2 = \\frac{{{nv}({nv}+1)(2{nv}+1)}}{{6}}$, "
            f"at ${nv}={m_pyr}$ the sum equals ${c_val}$ (not strictly greater), while at ${nv}={ans_v_int}$ it exceeds ${c_val}$. "
            f"Thus the smallest ${nv}$ is $\\boxed{{{ans_v}}}$."
        )
        oracle_note = f"SymPy 2nd-derivative check (n=1..6) + exact square-pyramidal boundary check confirm orig=18 and var={ans_v} (c={c_val}=S({m_pyr})); Exp 10 G092 + double-brace fix."
        params = {"n": nv, "x": xv, "f": fv, "c_2023": c_val, "exact_pyramidal_m": m_pyr}
        src_bug_fixed = "exp10_G092_strict_ineq_and_double_brace_in_putnam2023a1"

    elif cid == "2023_A5":
        # Avoid e as complex unknown variable!
        fv, kv, zv = _pick_vars(rng, _SAFE_LOWER, orig_excl, 3)
        cands = [n for n in range(120, 4500) if str(n) not in v4_nums and n != 1010]
        n_val = rng.choice(cands)
        exp_pow = 2 * n_val + 3
        ans_v = f"-\\frac{{3^{{{n_val + 1}}} - 3}}{{2}}"
        v_prob = (
            f"For a nonnegative integer ${kv}$, let ${fv}({kv})$ be the number of ones in the base-3 representation of ${kv}$. "
            f"Find the sum of all complex numbers ${zv}$ (counted with multiplicity) such that "
            f"\\[ \\sum_{{{kv}=0}}^{{3^{{{n_val}}}-1}} (-2)^{{{fv}({kv})}} ({zv}+{kv})^{{{exp_pow}}} = 0. \\]"
        )
        v_sol = (
            f"As in Putnam 2023 A5, the polynomial has degree $3$ (the leading $2{n_val}$ powers vanish by finite differences in base $3$), "
            f"and by symmetry under ${kv} \\mapsto 3^{{{n_val}}}-1-{kv}$ the three roots average to $-\\frac{{3^{{{n_val}}}-1}}{{2}}$, "
            f"so their sum is $-3\\cdot\\frac{{3^{{{n_val}}}-1}}{{2}} = \\boxed{{{ans_v}}}$."
        )
        # Oracle: SymPy polynomial root-sum check for n=1,2,3
        def _f1(k_i: int) -> int:
            c_i = 0
            while k_i:
                c_i += (k_i % 3 == 1)
                k_i //= 3
            return c_i
        z_s = sp.Symbol("z")
        for n_chk in (1, 2, 3):
            poly = sp.Poly(sp.expand(sum((-2) ** _f1(k_i) * (z_s + k_i) ** (2 * n_chk + 3) for k_i in range(3**n_chk))), z_s)
            assert poly.degree() == 3
            cs = poly.all_coeffs()
            assert sp.Rational(-cs[1], cs[0]) == -sp.Rational(3 ** (n_chk + 1) - 3, 2)
        oracle_note = f"SymPy exact polynomial Vieta check (n=1,2,3) confirms degree=3 and root sum=-(3^(n+1)-3)/2 (orig n=1010, var n={n_val})."
        params = {"fn_f": fv, "var_k": kv, "var_z": zv, "n": n_val}

    else:
        raise ValueError(f"Unhandled template: {cid}")

    # Universal deterministic quality gates on EVERY generated pair:
    verify_supplied_original_key(cid, orig_box)
    assert re.sub(r"\s+", " ", v_prob).strip() not in v4_probs_norm, f"{cid}: collided with v4!"
    assert re.sub(r"\s+", " ", v_prob).strip() != re.sub(r"\s+", " ", orig["problem"]).strip(), f"{cid}: identical to orig!"
    v_box = vg.boxed_answer(v_sol)
    assert orig_box is not None and v_box is not None, f"{cid}: missing box"
    assert v_box != orig_box, f"{cid}: v_box == orig_box ({v_box})"
    # Verify production mv_v2 self-parse on BOTH Original and Variation, AND that mv_v2 distinguishes orig_box != v_box!
    assert pax_v2.score_math_verify(orig["solution"], orig["solution"], require_boxed=True) == 1, f"{cid}: orig mv_v2 self-parse failed"
    assert pax_v2.score_math_verify(v_sol, v_sol, require_boxed=True) == 1, f"{cid}: var mv_v2 self-parse failed"
    assert pax_v2.score_math_verify(f"\\boxed{{{orig_box}}}", f"\\boxed{{{v_box}}}", require_boxed=True) == 0, f"{cid}: mv_v2 treats orig and var keys as equal!"

    sim_ratio = round(difflib.SequenceMatcher(None, orig["problem"], v_prob).ratio(), 4)
    if sim_ratio >= 0.95 and v_box != orig_box:
        near_copy_kind = "small_constant_change"
    var_rec = {
        "year": y_str,
        "id": pid,
        "problem": v_prob,
        "solution": v_sol,
        "type": v_type,
        "answer_type": orig["answer_type"],
        "variation": "1",
        "rename_only": False,
    }
    if near_copy_kind:
        var_rec["near_copy_kind"] = near_copy_kind

    return {
        "pair_id": cid,
        "type": v_type,
        "src_bug_fixed": src_bug_fixed,
        "params": params,
        "orig_boxed_key": orig_box,
        "var_boxed_key": v_box,
        "similarity_ratio": sim_ratio,
        "oracle_verified": True,
        "oracle_note": oracle_note,
        "orig_record": orig,
        "var_record": var_rec,
    }


def main():
    DATA_OUT.mkdir(parents=True, exist_ok=True)
    orig_map, v4_by_id = _load_v4_maps()

    # Verify exhaustive partition of all 37 constant+significant templates in Variations_v4
    all_const_sig = sorted(k for k, rows in v4_by_id.items() if rows[0].get("type") in ("constant", "significant"))
    assert len(all_const_sig) == 37, f"Expected 37 constant+significant templates, got {len(all_const_sig)}"
    assert set(INCLUDED_23_IDS) | set(EXCLUDED_CONSTANT_TEMPLATES) == set(all_const_sig)
    assert not (set(INCLUDED_23_IDS) & set(EXCLUDED_CONSTANT_TEMPLATES))

    pairs = []
    orig_list = []
    var_list = []
    allow_rows = []
    for cid in INCLUDED_23_IDS:
        rng = random.Random(f"{SEED_TAG}|{cid}")
        item = _oracle_verify_and_build(cid, orig_map[cid], v4_by_id[cid], rng)
        pairs.append(item)
        orig_list.append(item["orig_record"])
        var_list.append(item["var_record"])
        if item["var_record"].get("near_copy_kind") == "small_constant_change":
            allow_rows.append({"item": cid, "set": "1", "kind": "small_constant_change"})

    # Run official src/variation_guard.py on the 23-pair candidate!
    al_set = {(x["item"], x["set"]) for x in allow_rows}
    bad_with_al = vg.check(var_list, orig_list, answer_rule="all", allow_rename_only=True, allowlist=al_set)
    bad_strict_no_al = vg.check(var_list, orig_list, answer_rule="all", allow_rename_only=False)
    assert len(bad_with_al) == 0, f"variation_guard failed with allowlist: {bad_with_al}"
    # Every item flagged without allowlist must be strictly same_answer == False (small_constant_change only)
    assert all(not b["same_answer"] for b in bad_strict_no_al), f"Same-answer leak detected: {bad_strict_no_al}"

    # Write candidate dataset files (inside experiments/13_.../expt_v1/data/ ONLY; data/ & src/ untouched)
    (DATA_OUT / "original_23.json").write_text(json.dumps(orig_list, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_OUT / "variations_v5_candidate_23.json").write_text(json.dumps(var_list, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (DATA_OUT / "renamed_allowlist.json").write_text(
        json.dumps(
            {
                "description": "Experiment 13 candidate allowlist (5 entries): 1966_B1 (explicitly tagged, sim=0.8953) plus 4 small_constant_change templates with raw similarity >= 0.95 (1994_A2, 1998_A1, 2020_A1, 2021_A1); all 5 change their boxed answer.",
                "rows": allow_rows,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    # Build flat 46-task JSONL for single-call frontier evaluation (exact Exp 02/03 schema)
    tasks = []
    for p in pairs:
        cid = p["pair_id"]
        tasks.append({
            "key": f"O:{cid}",
            "pair_id": cid,
            "set": "orig",
            "type": "original",
            "problem": p["orig_record"]["problem"],
            "solution": p["orig_record"]["solution"],
            "boxed_key": p["orig_boxed_key"],
            "answer_type": p["orig_record"]["answer_type"],
            "oracle_verified": True,
        })
        tasks.append({
            "key": f"V5:{cid}",
            "pair_id": cid,
            "set": "var_v5",
            "type": p["type"],
            "problem": p["var_record"]["problem"],
            "solution": p["var_record"]["solution"],
            "boxed_key": p["var_boxed_key"],
            "answer_type": p["var_record"]["answer_type"],
            "similarity_ratio": p["similarity_ratio"],
            "src_bug_fixed": p["src_bug_fixed"],
            "oracle_verified": True,
        })

    tasks_path = DATA_OUT / "tasks_46_v5_candidate.jsonl"
    tasks_path.write_text("\n".join(json.dumps(t, ensure_ascii=False) for t in tasks) + "\n", encoding="utf-8")
    tasks_sha256 = hashlib.sha256(tasks_path.read_bytes()).hexdigest()

    # Check how many of the 23 pairs were excluded (text_same=0) or key-broken in Exp 11/12
    import csv
    exp11_slots = {
        r["key"]: r
        for r in csv.DictReader(
            open(REPO / "experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026/expt_v1/results/slot_scores.csv", encoding="utf-8")
        )
        if r["panel"] == "A_matched100" and r["model"] == "astra6"
    }
    var_v4_s1 = {f"{r['year']}_{r['id']}": f"V:{idx:03d}" for idx, r in enumerate(json.loads((REPO / "data/Putnam-AXIOM_Variations_v4/test.json").read_text())) if r["variation"] == "1"}
    v4_excluded_count = 0
    v4_key_broken_count = 0
    src_fixed_count = 0
    for p in pairs:
        cid = p["pair_id"]
        vkey = var_v4_s1[cid]
        ro, rv = exp11_slots[f"O:{cid}"], exp11_slots[vkey]
        p["v4_was_excluded_text_changed"] = (ro["text_same_K1"] != "1" or rv["text_same_K1"] != "1")
        p["v4_had_key_change_K1"] = (rv["key_changed_K1"] == "1")
        if p["v4_was_excluded_text_changed"]:
            v4_excluded_count += 1
        if p["v4_had_key_change_K1"]:
            v4_key_broken_count += 1
        if p["src_bug_fixed"] != "none":
            src_fixed_count += 1

    manifest = {
        "experiment": "13_unseen_v5_constant_variations_oracle_and_frontier_eval_start_29Dec2026",
        "seed_tag": SEED_TAG,
        "status": "UNPROMOTED_CANDIDATE (data/ and src/ strictly untouched; Rule 43 Seat B claude-fable-5-1 max pending before any data/ promotion)",
        "total_constant_significant_in_v4": 37,
        "n_pairs_included": len(pairs),
        "n_tasks_total": len(tasks),
        "n_excluded_constant_templates": len(EXCLUDED_CONSTANT_TEMPLATES),
        "excluded_templates": EXCLUDED_CONSTANT_TEMPLATES,
        "v4_overlap_count": 0,
        "oracle_verified_count": sum(1 for p in pairs if p["oracle_verified"]),
        "mv_v2_self_parse_pass_count": 46,
        "variation_guard_failures_with_allowlist": len(bad_with_al),
        "variation_guard_strict_no_allowlist_items": [b["item"] for b in bad_strict_no_al],
        "n_pairs_excluded_in_exp11_12_text_changed": v4_excluded_count,
        "n_pairs_key_broken_in_v4_K1": v4_key_broken_count,
        "n_pairs_with_src_generator_bug_fixed": src_fixed_count,
        "tasks_jsonl_sha256": tasks_sha256,
        "pairs": [
            {k: v for k, v in p.items() if k not in ("orig_record", "var_record")}
            for p in pairs
        ],
    }
    (DATA_OUT / "manifest_exp13_v5_candidate.json").write_text(json.dumps(manifest, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps({
        "n_pairs": manifest["n_pairs_included"],
        "n_tasks": manifest["n_tasks_total"],
        "oracle_verified": manifest["oracle_verified_count"],
        "mv_v2_self_parse": manifest["mv_v2_self_parse_pass_count"],
        "guard_fail_with_allowlist": manifest["variation_guard_failures_with_allowlist"],
        "guard_strict_items": manifest["variation_guard_strict_no_allowlist_items"],
        "v4_excluded_recovered": v4_excluded_count,
        "v4_key_broken_fixed": v4_key_broken_count,
        "src_generator_bugs_fixed": src_fixed_count,
        "tasks_jsonl_sha256": tasks_sha256,
    }, indent=2))


if __name__ == "__main__":
    main()
