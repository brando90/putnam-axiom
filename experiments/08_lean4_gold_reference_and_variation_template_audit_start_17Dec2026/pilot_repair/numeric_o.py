"""Independent integer, rational and symbolic checks for P21–P32.

Run via python3 record.py orig_numeric python3 numeric_o.py in pilot_repair.
All arithmetic is exact. Finite tests support but do not certify universal claims.
"""
from datetime import date
from fractions import Fraction as Q
from itertools import product
import json
from math import factorial, prod
import re
import time

from inventory import guard, key, pilot

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check(i, rows):
    boxes = [key(x) for x in rows]
    gold = boxes[0]
    assert len(set(boxes)) == 1
    out = dict(boxes=boxes)

    def result(actual, reference, wrong, **extra):
        assert wrong != reference
        return dict(out, outcome="AGREES" if actual == reference else "CONTRADICTED",
                    key_value=str(actual), reference=str(reference),
                    control=f"{wrong} rejected", **extra)

    if i == 21:
        # Differentiate the two coordinate polynomials coefficient by coefficient.
        def slope(coefs, t):
            return sum(k * c * t**(k-1) for k, c in enumerate(coefs) if k)
        dx, dy = [slope(c, 2) for c in [[0, -1, 0, 1], [0, 1, 0, 0, 1]]]
        v2 = dx*dx + dy*dy
        assert int(gold)**2 < v2 and 13**2 < v2
        return dict(out, outcome="CONTRADICTED", t=2, velocity=[dx, dy], speed_squared=v2,
                    control="13 rejected at t=2", reference="No finite global maximum. The fourth-degree y has an unbounded derivative.")
    if i == 22:
        assert gold == r"\frac{M}{n}"
        # A single endpoint value has zero integral. With the open-interval
        # derivative constraint it can be arbitrary. Test the closed reading
        # separately for f(x)=Mx via exact right-endpoint summation.
        err_endpoint = abs(0 - 2)
        assert err_endpoint > Q(1, 1)
        errors = []
        for n in [1, 2, 3, 10, 100]:
            m = 1
            error = abs(Q(m, 2) - sum(Q(m*k, n) for k in range(1, n+1))/n)
            assert Q(m, 3*n) < error == Q(m, 2*n) < Q(m, n)
            errors.append(str(error))
        return dict(out, outcome="AMBIGUOUS", reference="Open reading lacks f(1). For f=0 on (0,1), f(1)=2, M=n=1 the error is 2. Closed reading with endpoint continuity has no such counterexample.",
                    linear_errors=errors, control="M/(3n) rejected by f(x)=x at n=M=1")
    if i == 23:
        assert gold == "N/400"
        days = [25] + [int(re.search(r"December (\d+)", r["problem"])[1]) for r in rows[1:]]
        def hits(d, start, n):
            return sum(date(y, 12, d).weekday() == 2 for y in range(start, start+n))
        counts = [hits(d, 2000, 400) for d in days]
        assert all(hits(d, 1600, 400) == k and Q(k, 400) not in [1, Q(1, 7)]
                   for d, k in zip(days, counts))
        assert hits(25, 2000, 1) == 0 and hits(25, 2024, 1) == 1
        return dict(out, outcome="CONTRADICTED", december_days=days, hits_2000_to_2399=counts,
                    reference="N=400 sampled years gives these counts divided by 400. N/400 instead gives 1. The solution redefines N to count hits.",
                    control="1/7 rejected in every 400-year cycle tested")
    if i == 24:
        def differences(k):
            # For monic x^k + lower terms, the kth forward difference
            # of values at 0,...,k is independent of the lower terms.
            vals = [x**k + sum((-2)**j*x**j for j in range(k)) for x in range(k+1)]
            for _ in range(k):
                vals = [b-a for a, b in zip(vals, vals[1:])]
            return vals[0]
        seq = [differences(k) for k in range(26)]
        assert seq == [factorial(k) for k in range(26)]
        k = next(j for j, v in enumerate(seq) if v % 10**6 == 0)
        assert all(prod(x+i for i in range(k)) % 10**6 == 0 for x in range(-50, 51))
        assert seq[24] % 10**6 != 0
        return result(int(gold), k, 24, difference_mod_million=[v % 10**6 for v in seq], product_inputs=101)
    if i == 25:
        # Boundary vertices from the two horizontal edges and the kinks at y=0.
        vertices = [(-2,-1), (2,-1), (1,0), (2,1), (-2,1), (-1,0)]
        assert all(abs(x) - abs(y) == 1 and abs(y) <= 1 for x,y in vertices)
        area = abs(Q(sum(x*v-y*u for (x,y),(u,v) in zip(vertices, vertices[1:]+vertices[:1])), 2))
        return result(int(gold), area, 4, vertices=vertices)
    if i == 26:
        assert gold == "n! + 2^n"
        seq = [2, 3, 6]
        for n in range(3, 101):
            seq.append((n+4)*seq[-1] - 4*n*seq[-2] + (4*n-8)*seq[-3])
        assert all(t == factorial(n)+2**n for n,t in enumerate(seq))
        assert seq[4] != factorial(4)+3**4
        return dict(out, outcome="AGREES", reference="Recurrence agrees with n! + 2^n for 0 through 100",
                    control=f"n! + 3^n rejected at n=4, got {seq[4]} instead of 105")
    if i == 27:
        # Rational parametrization of unit circle, adding the missing pole.
        points = [(Q(-1), Q(0))]
        for i0 in range(-8, 9):
            t = Q(i0, 4)
            points.append(((1-t*t)/(1+t*t), 2*t/(1+t*t)))
        distances_sq = set()
        for (x,y), (u,v) in product(points, repeat=2):
            assert x*x+y*y == u*u+v*v == 1
            distances_sq.add(((x+10+3*u)/2-5)**2 + ((y+3*v)/2)**2)
        assert min(distances_sq) == 1 and max(distances_sq) == 4
        return result(int(gold), 1, 3, midpoint_samples=len(points)**2, attained_radii=[1,2],
                      reference_argument="Triangle and reverse triangle inequalities bound the norm of half the vector sum between (3-1)/2 and (3+1)/2.")
    if i == 28:
        # Enumerate every affine map for all prime/dimension pairs with p+n < 6.
        # One witness at weight 6 suffices for the fourth weight, including ties.
        def full_orbit(p, n, coefficients):
            cur = (0,)*n
            seen = set()
            for _ in range(p**n):
                cur = tuple((coefficients[i] + sum(coefficients[n+n*i+j]*x
                             for j,x in enumerate(cur))) % p for i in range(n))
                if cur in seen:
                    return False
                seen.add(cur)
            return True
        counts, weights = {}, []
        for p in [2,3]:
            for n in range(1, 6-p):
                total = p**(n+n*n)
                passing = sum(full_orbit(p,n,c) for c in product(range(p),repeat=n+n*n))
                counts[f"{p},{n}"] = [passing,total]
                if passing:
                    weights.append(p+n)
        assert len(weights) == 3 and full_orbit(5, 1, (1,1))
        weights = sorted(weights+[6])
        return result(int(gold), sum(weights), 14, weights=weights,
                      passing_and_total=counts, witness_weight_six="x -> x+1 over F5",
                      limitation="First four weights only. No general orbit classification claimed.")
    if i == 29:
        # Polynomial coefficients in ascending order. Differentiate the vectors
        # directly, not via the factorial formula used in Lean.
        def diff(cs, j):
            for _ in range(j):
                cs = [(i+1)*c for i,c in enumerate(cs[1:])]
            return cs
        remainders = [diff([0]*j+[1], j)[0] % 2016 for j in range(1, 9)]
        assert all(remainders[:-1]) and remainders[-1] == 0
        tested = 0
        for m in range(41):
            cs = diff([0]*m+[1], 8)
            for k in range(-10,11):
                assert sum(c*k**i for i,c in enumerate(cs)) % 2016 == 0
                tested += 1
        return result(int(gold), remainders.index(0)+1, 7, tests=tested,
                      degree_j_monomial_remainders=remainders)
    if i == 30:
        pairs = set()
        # WLOG a <= b, then 3/2018 <= 2/a, so a <= floor(4036/3).
        for a in range(1, 4036//3 + 1):
            r = Q(3,2018) - Q(1,a)
            if r > 0 and r.numerator == 1 and a <= r.denominator:
                b = r.denominator
                pairs.update([(a,b),(b,a)])
        assert all(Q(1,a)+Q(1,b) == Q(3,2018) for a,b in pairs)
        sums = [sum(values) for values in zip(*sorted(pairs))]
        assert len(pairs) == 6 and sums == [1702521,1702521]
        return result(Q(gold), Q(*sums), 1/Q(gold), pairs=sorted(pairs), sums=sums,
                      variation_note="All five rows rename the two ordered coordinates.")
    if i == 31:
        # For a nonconstant triple, the sum of squared pairwise differences
        # is at least 2, so the cubic is at least a+b+c. Equal triples give 0.
        values = set()
        for a in range(50):
            for b in range(50-a):
                for c in range(50-a-b):
                    z = a**3 + b**3 + c**3 - 3*a*b*c
                    if z < 50:
                        values.add(z)
        return result(int(gold), sum(values), sum(range(50)), values=sorted(values))
    if i == 32:
        assert gold == r"2 \ln\left(2 - \frac{2}{a}\right) - 2"
        a = Q(1,2)
        arg = 2-2/a
        wrong_arg = 2+2/(-a)
        assert arg < 0 and wrong_arg < 0
        # At a=3/5 both stationary points are rational. Their product inside
        # the combined log is 100/9; the key has a negative log argument.
        u,v = Q(1,3), Q(3)
        slope = Q(3,5)
        assert all(2*t/(1+t*t) == slope for t in [u,v])
        assert (1+u*u)*(1+v*v) == Q(100,9) and slope*(u+v) == 2
        return dict(out, outcome="CONTRADICTED", slope=str(a), log_argument=str(arg),
                    reference="The expression is undefined for positive a in (0,1). At a=3/5 the two tangent intercepts sum to log(100/9)-2.",
                    control="Flipping the minus to plus gives a negative log argument at a=-1/2.")
    raise ValueError(i)


if __name__ == "__main__":
    guard()
    report = {}
    for i, k, rows in pilot():
        if 21 <= i <= 32:
            start = time.perf_counter()
            report[k] = check(i, rows)
            report[k]["seconds"] = round(time.perf_counter()-start, 7)
    assert len(report) == 12
    print(json.dumps(report, indent=2))
