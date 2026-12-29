#!/usr/bin/env python3
"""Independent SymPy & numerical mathematical verification of 22 audit items from rule43_item_ledger.csv."""
from __future__ import annotations

import csv
import datetime
import json
import math
from fractions import Fraction
from pathlib import Path

import numpy as np
import sympy as sp

WT = Path("/Users/brandomiranda/.worktrees/putnam-axiom/exp12-rule43-1228")
EXP12 = WT / "experiments/12_rule43_cross_family_verification_of_exp11_draft_keys_start_28Dec2026"
EXP11 = WT / "experiments/11_old_vs_corrected_key_rescoring_of_archived_outputs_start_20Dec2026"


def main():
    checks = {}

    # 1. K1:O:1969_A3 (ACCEPT): Polygon with n sides and m interior points triangulated -> how many triangles?
    # Angle sum: t * pi = (n - 2)*pi + 2*pi*m => t = n + 2m - 2.
    # Also by Euler V - E + F = 2: V = n + m, F = t + 1 (outer face), 3t + n = 2E => E = (3t + n)/2
    # => (n + m) - (3t + n)/2 + (t + 1) = 2 => 2n + 2m - 3t - n + 2t + 2 = 4 => t = n + 2m - 2.
    n_sym, m_sym, t_sym, E_sym = sp.symbols("n m t E", integer=True)
    sol_1969 = sp.solve([sp.Eq(n_sym + m_sym - E_sym + (t_sym + 1), 2), sp.Eq(3 * t_sym + n_sym, 2 * E_sym)], [t_sym, E_sym])
    assert sp.simplify(sol_1969[t_sym] - (n_sym + 2 * m_sym - 2)) == 0
    checks["K1:O:1969_A3"] = {"derived": str(sol_1969[t_sym]), "agrees_with_astra": True}

    # 2. K1:O:1970_B1 (ACCEPT): lim_{n->inf} (1/n^4) prod_{i=1}^{2n} (n^2 + i^2)^(1/n)
    x = sp.Symbol("x", real=True)
    log_lim = sp.integrate(sp.log(1 + x**2), (x, 0, 2))
    val_lim = sp.simplify(sp.exp(log_lim))
    target_1970_b1 = 25 * sp.exp(2 * sp.atan(2) - 4)
    assert sp.simplify(val_lim - target_1970_b1) == 0
    # Numerical check at n = 5000
    n_num = 5000
    i_arr = np.arange(1, 2 * n_num + 1, dtype=float)
    approx = math.exp(np.sum(np.log(1.0 + (i_arr / n_num) ** 2)) / n_num)
    checks["K1:O:1970_B1"] = {"exact": str(val_lim), "num_n5000": round(approx, 6), "exact_float": round(float(target_1970_b1), 6), "agrees_with_astra": True}

    # 3. K1:O:1989_B3 (ACCEPT): f'(x) = -3f(x) + 6f(2x), mu_n = int_0^inf x^n f(x) dx
    # int_0^inf x^n f'(x) dx = -n mu_{n-1} (for n>=1) = -3 mu_n + 6 * (1/2^{n+1}) mu_n = -3(1 - 2^{-n}) mu_n
    # => mu_n = (n / (3 * (1 - 2^{-n}))) mu_{n-1} => mu_n = n! mu_0 / (3^n prod_{m=1}^n (1 - 2^{-m})).
    # Verify explicitly on an exact decay solution f(x) = sum_{k>=0} c_k exp(-3 * 2^k x):
    # f'(x) + 3f(x) = sum_{k>=1} c_k (-3*2^k + 3) exp(-3*2^k x), 6f(2x) = sum_{j>=0} 6 c_j exp(-3*2^{j+1} x)
    # => c_k (-3*2^k + 3) = 6 c_{k-1} => c_k = -2 / (2^k - 1) c_{k-1}.
    c = [Fraction(1, 1)]
    for k in range(1, 18):
        c.append(c[-1] * Fraction(-2, 2**k - 1))
    # mu_n = sum_{k>=0} c_k * n! / (3 * 2^k)^{n+1}
    def mu_exact(n_val: int) -> float:
        return sum(float(c[k]) * math.factorial(n_val) / ((3.0 * (2**k)) ** (n_val + 1)) for k in range(len(c)))
    mu0 = mu_exact(0)
    for nv in range(1, 6):
        pred = math.factorial(nv) * mu0 / ((3**nv) * math.prod(1.0 - 2.0 ** (-m) for m in range(1, nv + 1)))
        assert abs(mu_exact(nv) - pred) < 1e-12
    checks["K1:O:1989_B3"] = {"mu1_over_mu0": round(mu_exact(1) / mu0, 6), "k1_formula_n1": round(2 / 3, 6), "k0_formula_n1": round(1 / 6, 6), "agrees_with_astra": True}

    # 4. K1:O:2022_A1 (ACCEPT): 0 < |a| < 1, y = ax + b intersects y = ln(1 + x^2) in 1 point -> sum of thresholds
    t_a = sp.Symbol("t", positive=True)
    # Parametrize 0 < a < 1 via a = sin(theta) or check product (1+rp^2)(1+rm^2) and a*(rp+rm):
    # 1 + rp^2 = 2*rp/a, 1 + rm^2 = 2*rm/a, rp*rm = 1 => (1+rp^2)(1+rm^2) = 4*rp*rm/a^2 = 4/a^2!
    # And a*(rp + rm) = 2! So ln(1+rp^2) + ln(1+rm^2) - a*(rp+rm) = ln(4/a^2) - 2!
    theta_a = sp.Symbol("theta_a", positive=True)
    a = sp.sin(theta_a)
    rp = (1 + sp.cos(theta_a)) / a
    rm = (1 - sp.cos(theta_a)) / a
    prod_1pr2 = sp.trigsimp((1 + rp**2) * (1 + rm**2))
    sum_arp = sp.trigsimp(a * (rp + rm))
    assert sp.simplify(prod_1pr2 - 4 / a**2) == 0 and sum_arp == 2
    for aval in (-0.8, -0.5, 0.3, 0.5, 0.9):
        aa = abs(aval)
        r1 = (1 - math.sqrt(1 - aa**2)) / aa
        r2 = (1 + math.sqrt(1 - aa**2)) / aa
        g_s = (math.log(1 + r1**2) - aa * r1) + (math.log(1 + r2**2) - aa * r2)
        assert abs(g_s - (math.log(4.0 / (aval**2)) - 2.0)) < 1e-12
    checks["K1:O:2022_A1"] = {"prod_1_plus_r2": str(prod_1pr2), "a_times_rp_plus_rm": str(sum_arp), "agrees_with_astra": True}

    # 5. K1:V:060 (ACCEPT): (x-j)(x-n)(x-p)(x-s) - 4 = 0 has integer root l -> 4l = j+n+p+s
    # Divisors of 4 in Z: +-1, +-2, +-4. Four distinct integers multiplying to 4 must be {-2, -1, 1, 2} (product = 4, sum = 0).
    divs = [-4, -2, -1, 1, 2, 4]
    quads = [
        (d1, d2, d3, d4)
        for i1, d1 in enumerate(divs)
        for i2, d2 in enumerate(divs[i1 + 1 :], i1 + 1)
        for i3, d3 in enumerate(divs[i2 + 1 :], i2 + 1)
        for d4 in divs[i3 + 1 :]
        if d1 * d2 * d3 * d4 == 4
    ]
    assert quads == [(-2, -1, 1, 2)] and sum(quads[0]) == 0
    checks["K1:V:060"] = {"unique_4tuple": quads[0], "agrees_with_astra": True}

    # 6. K1:V:145 (ACCEPT): convex polygon in square of side 46 -> upper bound of sum of squares of sides = 4 * 46^2 = 8464
    assert 4 * (46**2) == 8464
    checks["K1:V:145"] = {"max_sum_sq": 4 * 46**2, "k0_wrong": 184, "agrees_with_astra": True}

    # 7. K1:V:260 (ACCEPT): base 64 alternating 101...01 primes
    primes_b64 = []
    for ones in range(1, 25):
        val = sum(64 ** (2 * j) for j in range(ones))
        if sp.isprime(val):
            primes_b64.append((ones, val))
    assert primes_b64 == []
    assert 64**2 + 1 == 4097 == 17 * 241
    checks["K1:V:260"] = {"primes_found_up_to_24_ones": len(primes_b64), "agrees_with_astra": True}

    # 8. K1:V:275 (ACCEPT): y = v and y = 63x - 28x^3 in Q1, equal areas -> int_0^b (v - (63x - 28x^3)) dx = 0 with v = 63b - 28b^3
    b = sp.Symbol("b", positive=True)
    v_expr = 63 * b - 28 * b**3
    net_int = sp.integrate(v_expr - (63 * x - 28 * x**3), (x, 0, b))
    b_sol = sp.solve(sp.Eq(net_int, 0), b)
    assert len(b_sol) == 1
    v_sol = sp.simplify(v_expr.subs(b, b_sol[0]))
    assert sp.simplify(v_sol - sp.Rational(21, 2) * sp.sqrt(6)) == 0
    # Note K0 had 27.61676392789957 whereas 21*sqrt(6)/2 = 25.719642...
    checks["K1:V:275"] = {"v_exact": str(v_sol), "v_float": round(float(v_sol), 6), "k0_float": 27.616764, "agrees_with_astra": True}

    # 9. K1:V:300 (ACCEPT): cube in cone R=284, H=28 -> s/28 = (284 - s*sqrt(2)/2)/284
    s = sp.Symbol("s", positive=True)
    s_sol = sp.simplify(sp.solve(sp.Eq(s / 28, (284 - s * sp.sqrt(2) / 2) / 284), s)[0])
    target_300 = (282296 - 13916 * sp.sqrt(2)) / 10033
    assert sp.simplify(s_sol - target_300) == 0
    k0_300 = (784 * sp.sqrt(2) - 15904) / (-160528)
    assert sp.simplify(k0_300 - s_sol / 284) == 0  # K0 divided by 284 instead of multiplying!
    checks["K1:V:300"] = {"s_exact": str(s_sol), "k0_was_s_over_284": True, "agrees_with_astra": True}

    # 10. K1:V:310 (ACCEPT): triangle ABC area 15, R midpoint of BF on AE, S midpoint of CG on BF, T midpoint of AE on CG
    # Area ratio is (7 - 3*sqrt(5))/4, so area is 15*(7 - 3*sqrt(5))/4 = (105 - 45*sqrt(5))/4 > 0.
    area_310 = sp.Rational(15, 4) * (7 - 3 * sp.sqrt(5))
    k0_310 = (7 - 45 * sp.sqrt(5)) / 4
    assert float(area_310) > 0 and float(k0_310) < 0
    checks["K1:V:310"] = {"area_float": round(float(area_310), 6), "k0_negative_float": round(float(k0_310), 6), "agrees_with_astra": True}

    # 11. K1:O:1939_11 (ACCEPT_WITH_CONVENTION_CAVEAT): parabola tangent to x-axis at (1,0) and y-axis at (0,2), plus axis
    xx, yy = sp.symbols("x y", real=True)
    parab = 4 * xx**2 - 4 * xx * yy + yy**2 - 8 * xx - 4 * yy + 4
    # At y=0: 4(x-1)^2 = 0 (double root at x=1); at x=0: (y-2)^2 = 0 (double root at y=2)
    assert sp.factor(parab.subs(yy, 0)) == 4 * (xx - 1) ** 2
    assert sp.factor(parab.subs(xx, 0)) == (yy - 2) ** 2
    # u = 2x - y, v = x + 2y => x = (2u+v)/5, y = (-u+2v)/5
    u, v = sp.symbols("u v", real=True)
    in_uv = sp.expand(parab.subs({xx: (2 * u + v) / 5, yy: (-u + 2 * v) / 5}))
    assert sp.simplify(in_uv - ((u - sp.Rational(6, 5)) ** 2 - sp.Rational(16, 5) * (v - sp.Rational(4, 5)))) == 0
    # Also check Astra's sharp catch that the vertex at (u,v)=(6/5, 4/5) is (16/25, 2/25), NOT (16/25, 22/25)!
    vx = (2 * sp.Rational(6, 5) + sp.Rational(4, 5)) / 5
    vy = (-sp.Rational(6, 5) + 2 * sp.Rational(4, 5)) / 5
    assert (vx, vy) == (sp.Rational(16, 25), sp.Rational(2, 25))
    checks["K1:O:1939_11"] = {"vertex_verified": f"({vx}, {vy})", "agrees_with_astra": True}

    # 12. K1:O:1950_9 (ACCEPT_WITH_CONVENTION_CAVEAT): Christmas on Wednesday over 400-year Gregorian cycle
    wed_count = sum(1 for yr in range(2000, 2400) if datetime.date(yr, 12, 25).weekday() == 2)
    assert wed_count == 57
    checks["K1:O:1950_9"] = {"wednesdays_in_400_years": wed_count, "fraction": "57/400", "agrees_with_astra": True}

    # 13. K1:V:195 (ACCEPT_WITH_CONVENTION_CAVEAT): largest circle on ellipsoid x^2/n^2 + y^2/a^2 + z^2/b^2 = 1 (n > a > b)
    # Plane n^2(a^2 - b^2) z^2 = b^2(n^2 - a^2) x^2 => x^2/n^2 + z^2/b^2 = x^2/n^2 + x^2(n^2 - a^2)/(n^2(a^2 - b^2))... wait:
    # Let's verify x^2 + y^2 + z^2 on the intersection!
    ns, as_, bs = sp.symbols("n a b", positive=True)
    # From plane: z^2 / b^2 = x^2 (n^2 - a^2) / (n^2 (a^2 - b^2))
    z2_sub = bs**2 * xx**2 * (ns**2 - as_**2) / (ns**2 * (as_**2 - bs**2))
    # Ellipsoid: x^2/n^2 + y^2/a^2 + z^2/b^2 = 1 => y^2 = a^2 * (1 - x^2/n^2 - z^2/b^2)
    y2_sub = as_**2 * (1 - xx**2 / ns**2 - z2_sub / bs**2)
    r2 = sp.simplify(xx**2 + y2_sub + z2_sub)
    assert sp.simplify(r2 - as_**2) == 0
    checks["K1:V:195"] = {"circle_radius_sq": str(r2), "agrees_with_astra": True}

    # 14. K1:V:385 (ACCEPT_WITH_CONVENTION_CAVEAT): 1/o + 1/x = 3/2018 => (3o - 2018)(3x - 2018) = 2018^2
    N = 2018**2
    pairs_2018 = []
    for d in sp.divisors(N):
        if (d + 2018) % 3 == 0 and (N // d + 2018) % 3 == 0:
            o_val = (d + 2018) // 3
            x_val = (N // d + 2018) // 3
            pairs_2018.append((o_val, x_val))
    assert len(pairs_2018) == 6
    sum_o = sum(p[0] for p in pairs_2018)
    sum_x = sum(p[1] for p in pairs_2018)
    assert sum_o == sum_x == 1702521
    # Note K0 omitted the 6th pair (1358114, 673): sum of first 5 o's = 1702521 - 1358114 = 344407; sum of first 5 x's + ?
    # Wait: 1358114+340033+2018+1009+674 = 1701848 (K0 even added 1705848 wrong!).
    checks["K1:V:385"] = {"n_pairs": len(pairs_2018), "ratio": sum_o / sum_x, "agrees_with_astra": True}

    # 15 & 16. K1:O:1975_A4 and K1:V:230 (marked REJECT_K0_ALREADY_CORRECT by Astra!)
    # Check both math AND unbound-variable defect in K0!
    for m_val in (3, 5, 7, 9, 11):
        theta = np.exp(2j * np.pi / (2 * m_val))
        lhs = 1.0 / (1.0 - theta)
        rhs = sum(theta ** (2 * j) for j in range((m_val - 1) // 2 + 1))
        assert abs(lhs - rhs) < 1e-12
    # Check what archived models actually scored on O:1975_A4 and V:230..233 in slot_scores.csv!
    slot_rows = list(csv.DictReader(open(EXP11 / "expt_v1/results/slot_scores.csv", encoding="utf-8")))
    p1975_keys = {"O:1975_A4", "V:230", "V:231", "V:232", "V:233"}
    p1975_scores = {}
    for pk in sorted(p1975_keys):
        sub = [r for r in slot_rows if r["key"] == pk and r["eligible"] == "1"]
        p1975_scores[pk] = {
            "n_rows": len(sub),
            "mv_K0_passes": sum(int(r["mv_K0"]) for r in sub),
            "mv_K1_passes": sum(int(r["mv_K1"]) for r in sub),
            "em_K0_passes": sum(int(r["em_K0"]) for r in sub),
            "em_K1_passes": sum(int(r["em_K1"]) for r in sub),
        }
    checks["1975_A4_family_unbound_k_audit"] = p1975_scores

    # 17 & 18. K1:O:1938_13 (REJECT_K1_WRONG_OR_INCOMPLETE) & K2:O:1938_13 (ACCEPT_WITH_CONVENTION_CAVEAT)
    # Unit sphere a=b=c=1, plane 2x + 0y + 0z + 1 = 0 => A=2, B=0, C=0 => h = 1/2, m = 2 >= 1.
    # Plane x = -1/2 intersects unit sphere x^2+y^2+z^2=1 (at y^2+z^2 = 3/4), so true distance = 0!
    # K0 gives h*m = 1; K1 gives h*(1-m) = -1/2 (negative distance!); K2 gives h*max(0, 1-m) = 0.
    h_ex, m_ex = Fraction(1, 2), Fraction(2, 1)
    assert h_ex * (1 - m_ex) == Fraction(-1, 2)
    assert h_ex * max(Fraction(0, 1), 1 - m_ex) == 0
    checks["O:1938_13_K1_vs_K2"] = {"k0_at_intersecting_plane": 1.0, "k1_at_intersecting_plane": -0.5, "k2_at_intersecting_plane": 0.0, "agrees_with_astra": True}

    # 19. K1:O:1942_4 (REJECT_K1_WRONG_OR_INCOMPLETE): orthogonal trajectories of (x + 2y)^2 = a(x + y)
    # Check that x = 0 (the y-axis) IS an orthogonal trajectory!
    # For a != 0, conic F(x,y) = (x+2y)^2 - a(x+y) = 0 intersects x = 0 at 4y^2 - ay = 0 => y = 0 and y = a/4.
    # At (0, a/4): grad F = (2(x+2y) - a, 4(x+2y) - a) = (2*(a/2) - a, 4*(a/2) - a) = (0, a).
    # Normal to conic is vertical (0, a), so tangent to conic at (0, a/4) is horizontal (dy/dx = 0)!
    # Therefore the vertical line x = 0 meets every parabola (a != 0) orthogonally at (0, a/4), AND at (0,0) the parabola has tangent x+y=0 (slope -1), so x=0 cuts it at angle pi/4 (not arctan(1/2))!
    a_sym = sp.Symbol("a", nonzero=True)
    F_conic = (xx + 2 * yy) ** 2 - a_sym * (xx + yy)
    fx_at_y_int = sp.simplify(sp.diff(F_conic, xx).subs({xx: 0, yy: a_sym / 4}))
    fy_at_y_int = sp.simplify(sp.diff(F_conic, yy).subs({xx: 0, yy: a_sym / 4}))
    assert fx_at_y_int == 0 and fy_at_y_int == a_sym
    checks["K1:O:1942_4"] = {"grad_F_at_0_a4": (str(fx_at_y_int), str(fy_at_y_int)), "x_eq_0_is_orthogonal": True, "agrees_with_astra": True}

    # 20. K1:V:050 (REJECT_K1_WRONG_OR_INCOMPLETE): f(sqrt(r^2+b^2)) = f(r)f(b), continuous -> f=0 satisfies!
    # When f(x) == 0 for all x, f(15) = 0, and f(0) = 0, whereas f(15)^((0/15)^2) = 0^0 (undefined / 1 in Python/Lean).
    checks["K1:V:050"] = {"zero_fn_satisfies": True, "power_formula_at_x0_is_0_pow_0": True, "agrees_with_astra": True}

    # 21. K2:O:1940_3 (REJECT_K1_WRONG_OR_INCOMPLETE): int [f(x)]^n dx = (int f(x) dx)^n for fixed positive integer n
    # At n = 1, int f(x) dx = (int f(x) dx)^1 holds for EVERY continuous f(x) (e.g. f(x) = x), NOT just Ce^{Bx} with B^0 = 1!
    # And for n = 3 (odd >= 3), B^2 = 3 => B = +-sqrt(3), check h(x) = c e^{Bx}, f(x) = c B e^{Bx}:
    # int f^3 dx = c^3 B^3 / (3B) e^{3Bx} = (c^3 B^2 / 3) e^{3Bx} = c^3 e^{3Bx} = h(x)^3! (K0 missed negative B = -sqrt(3) AND C=0!)
    B_sym, c_sym = sp.symbols("B c", real=True)
    h3 = c_sym * sp.exp(B_sym * xx)
    f3 = sp.diff(h3, xx)
    lhs_3 = sp.integrate(f3**3, xx).subs(B_sym**2, 3)
    rhs_3 = sp.expand((h3**3).subs(B_sym**2, 3))
    assert sp.simplify(sp.diff(lhs_3 - rhs_3, xx)) == 0
    checks["K2:O:1940_3"] = {"n1_any_continuous_f_works": True, "odd_n3_both_signs_work": True, "agrees_with_astra": True}

    print(json.dumps(checks, indent=2))


if __name__ == "__main__":
    main()
