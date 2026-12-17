"""Independent, exact P01–P20 checks of the released boxes. No draft keys or generators.

Run with Python 3.12 and SymPy 1.14.0. The frozen file hashes bind the manually
transcribed problem structures below. A changed template or box must be reviewed.
All comparisons are exact, with no floating-point tolerance. Numeric agreement
on a finite set never implies a universal claim. There is no Lean verdict here.
"""
import csv
import hashlib
import itertools as it
import json
import math
import os
from pathlib import Path
import re
import sys
import time

import sympy as s

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
V1 = HERE.parent / 'expt_v1'
sys.path.insert(0, str(ROOT / 'src'))
import variation_guard  # noqa: E402

if not __debug__:
    raise RuntimeError('Run with Python assertions enabled')


def box(solution):
    """Last boxed expression with balanced inner braces."""
    _, sep, tail = solution.rpartition(r'\boxed{')
    assert sep
    depth = 0
    for i, c in enumerate(tail):
        depth += (c == '{') - (c == '}')
        if depth < 0:
            return tail[:i]
    raise ValueError('unclosed box')


def equal(actual, expected):
    if isinstance(expected, s.MatrixBase):
        return actual.shape == expected.shape and all(equal(a, b) for a, b in zip(actual, expected))
    return s.simplify(actual - expected) == 0


def check(actual, expected, wrong, **details):
    """Challenge each comparison with a different input through the same test."""
    assert not equal(wrong, expected)
    return dict(outcome='AGREES' if equal(actual, expected) else 'CONTRADICTED',
                key_value=str(actual), reference=str(expected),
                control=f'{wrong} rejected', **details)


def invalid(reason, **details):
    return dict(outcome='OPEN', control='No defined comparison', reason=reason, **details)


def match(pattern, text):
    m = re.search(pattern, text)
    assert m, (pattern, text)
    return m.groups()


def integer_groups(pattern, text):
    return tuple(int(x) for x in match(pattern, text))


def p01(q, key):
    a, = match(r'y\^2 = 2(.)x', q)
    assert key == r'3\sqrt{3} |' + a + '|'
    if a == 'y':
        x, y = s.symbols('x y')
        assert equal(y**2 - 2*y*x, y*(y-2*x))
        return invalid('y(y-2x)=0 is two lines. The fifth box uses the coordinate as the parameter.')
    # Parameterize (a*t²/2, a*t). The chord is perpendicular to (t,1).
    b = s.symbols('b', nonzero=True, real=True)
    t, u = s.symbols('t u', real=True)
    chord = s.Matrix([b*(u**2-t**2)/2, b*(u-t)])
    normal = s.factor(chord.dot(s.Matrix([t, 1])) / (u-t))
    other, = s.solve(normal, u)
    length2 = chord.dot(chord).subs(u, other)
    gap = b**2 * (t*t-2)**2 * (4*t*t+1) / t**4
    assert equal(length2 - 27*b*b, gap)
    return check((3*s.sqrt(3)*abs(b))**2, s.simplify(length2.subs(t, s.sqrt(2))),
                 (2*s.sqrt(3)*abs(b))**2, metric='squared length', variable=a)


def p02(q, key):
    x, a = s.symbols('x a', nonzero=True)
    f = x**3
    deriv = s.diff(f, x)
    tangent = f.subs(x, a) + deriv.subs(x, a)*(x-a)
    quotient = s.cancel((f-tangent)/(x-a)**2)
    d, = s.solve(quotient, x)
    assert d == -2*a
    return check(int(key), s.cancel(deriv.subs(x, d)/deriv.subs(x, a)), 3,
                 multiplier=match(r'is \$(.)\$ times', q)[0])


def p03(q, key):
    a, = match(r'radius \$(.)\$', q)
    assert key == r'2\pi ' + a + '^2' and '$3' + a + '$' in q
    t, r = s.symbols('t r', positive=True)
    # Center circles at speed 2r. No slip gives angular speed -2.
    x = 2*r*s.cos(t) + r*s.cos(2*t)
    y = 2*r*s.sin(t) - r*s.sin(2*t)
    area = s.integrate((x*s.diff(y, t)-y*s.diff(x, t))/2, (t, 0, 2*s.pi))
    return check(2*s.pi*r**2, area, 3*s.pi*r**2, variable=a)


def p04(q, key):
    anchor, = integer_groups(r'in terms of f\((\d+)\)', q)
    x, y = match(r'= f\((.)\)f\((.)\)', q)
    assert key == f'f({anchor})^{{({x}/{anchor})^2}}'
    # Constant zero is a continuous solution for *any* choices of the free names.
    zero = s.Lambda(s.Symbol('t'), s.Integer(0))
    a, b = s.symbols('a b', real=True)
    assert zero(s.sqrt(a*a+b*b)) == zero(a)*zero(b)
    # For the literal display, the second argument is not quantified.
    # Fix it at zero. If the first letter is free, give it the query value.
    # Distinguish the argument f from the function f in set 3.
    assert y not in ('x', 'y')
    g = s.Lambda(a, 1+a*a)
    assert equal(g(s.sqrt(a*a+0)), g(a)*g(0))
    query = 2*anchor
    proposed = g(anchor)**(s.Rational(query, anchor)**2)
    assert proposed != g(query)
    return check(zero(anchor)**(s.Rational(0, anchor)**2), zero(0), 2,
                 inputs=[x, y], anchor=anchor, witness='f identically zero, all inputs zero, 0^0=1',
                 literal_test={'function': '1+t²', y: 0, x: query, 'query': query,
                               'box': int(proposed), 'function_value': int(g(query))})


def p05(q, key):
    k, radius = integer_groups(r'= (\d+)\$ for every .*?\| = (\d+)\$', q)
    coeff, = match(r'= (\d*)[a-z]\^2', q)
    c = int(coeff or '1')
    assert int(key) == 0
    a, b, u, v = s.symbols('a b u v', real=True)
    def P(z):
        return c*z**2 + (a+s.I*b)*z + u+s.I*v
    mean = sum(s.expand_complex(P(z)*s.conjugate(P(z)))
               for z in (radius, -radius, radius*s.I, -radius*s.I))/4
    minimum = c**2*radius**4
    assert equal(mean, minimum + radius**2*(a*a+b*b) + u*u + v*v)
    if minimum > k*k:
        return invalid('No polynomial can satisfy the hypothesis, regardless of the coefficient sum.',
                       minimum_mean_square=minimum, required=k*k, radius=radius,
                       control_test='sum 1 impossible too')
    assert minimum == k*k and c == radius == 1
    return check(int(key), 0, 1, radius=radius)


def p06(q, key):
    names = q.split(' are ')[0].split(', ')
    assert len(set(names)) == 4 and key == 'a + b + c + d'
    # The only possible set of distinct integral offsets with product 4.
    possibilities = [v for v in it.combinations([-4, -2, -1, 1, 2, 4], 4) if math.prod(v) == 4]
    assert possibilities == [(-2, -1, 1, 2)]
    root = 10
    assignment = dict(zip('abcd', range(1, 5)))
    assignment.update(zip(names, (root-x for x in possibilities[0])))
    variable, = match(r'\((.) - ', q)
    assignment[variable] = root
    assert math.prod(root-assignment[n] for n in names) == 4
    return check(sum(assignment[t] for t in 'abcd'), 4*root, 4*root+1,
                 parameters=names, assignment=assignment, root=root)


def p07(q, key):
    a, b = match(r'radii of the spheres, \$(.)\$ and \$(.)\$', q)
    assert key == rf'\frac{{4\pi}}{{3}} \cdot \frac{{{b}^2{a}^2}}{{{b} + {a}}}'
    # Axial coordinate zero at contact, centers -r and R. Tangency means
    # the difference of squared cross-section radii has a double root.
    r, R = s.symbols('r R', positive=True)
    x = s.Symbol('x')
    cone = ((R-r)*x + 2*R*r)**2/(4*R*r)
    half = 2*R*r/(R+r)
    left = cone - (r**2 - (x+r)**2)
    right = cone - (R**2 - (x-R)**2)
    assert equal(left, (x+half)**2*(R+r)**2/(4*R*r))
    assert equal(right, (x-half)**2*(R+r)**2/(4*R*r))
    vol = s.pi*(s.integrate(left, (x, -half, 0))+s.integrate(right, (x, 0, half)))
    return check(4*s.pi*R**2*r**2/(3*(R+r)), s.factor(vol),
                 4*s.pi*R*r**2/(3*(R+r)), variables=[a, b])


def p08(q, key):
    # Exhaust the reduced numerator/denominator parities and every coefficient
    # parity vector through degree 9, separately allowing degree zero.
    totals = []
    for n in range(10):
        for c in it.product([0, 1], repeat=n+1):
            if c[0] and c[-1] and sum(c) % 2:
                for a, b in ((0, 1), (1, 0), (1, 1)):
                    totals.append(sum(v*a**(n-i)*b**i for i, v in enumerate(c)) % 2)
    assert totals and all(totals)
    return check(int(key), totals.count(0), 1, parity_cases=len(totals))


def p09(q, key):
    a, b = map(int, re.findall(r'\\sqrt\{(\d+)\}', q))
    assert s.isprime(a) and s.isprime(b) and a != b
    # Express the three numbers in the same rational basis, then compute nullity.
    numbers = [s.Integer(1), s.sqrt(a), s.sqrt(b)]
    K = s.QQ.algebraic_field(*numbers[1:])
    vectors = [K.from_sympy(t).to_list() for t in numbers]
    width = K.ext.minpoly.degree()
    mat = s.Matrix([[0]*(width-len(v)) + v for v in vectors])
    assert mat.rank() == 3
    return check(int(key), 0, 1, primes=[a, b], rank=mat.rank())


def p10(q, key):
    name, = match(r'from 1 to \$(.)\$', q)
    assert key == '2^{' + name + '-1}'
    counts = []
    for n in range(1, 9):
        counts.append(sum(all(x-1 in p[:j] or x+1 in p[:j] for j, x in enumerate(p) if j)
                          for p in it.permutations(range(1, n+1))))
    return check(s.Matrix([2**(n-1) for n in range(1, 9)]), s.Matrix(counts),
                 s.Matrix([2**n for n in range(1, 9)]), variable=name)


def p11(q, key):
    assert key == r'\frac{1}{r^2}'
    sides = match(r'Let \$(.), (.), (.)\$', q)
    if 'r' in sides:
        # Inradius is strictly less than the altitude to a neighboring side.
        return invalid('r is both a side and the inradius, impossible for a triangle.')
    a, b, c = 3, 4, 5
    semi = (a+b+c)//2
    r = s.Rational(a*b, 2*semi)
    lhs = sum(s.Rational(1, (semi-x)**2) for x in [a, b, c])
    assert lhs > 1/r**2 > 0
    # A small triangle angle also makes r² times the expression unbounded:
    # set semi minus sides to (1/k,1,1). Then r²=(1/k)/(2+1/k).
    k = s.Symbol('k', positive=True)
    assert s.limit((k**2+2)/(2*k+1), k, s.oo) == s.oo
    return dict(outcome='CONTRADICTED', witness=dict(zip(sides, (a, b, c))), r=str(r),
                lhs=str(lhs), bound=str(1/r**2), control='upper bound 0 rejected by same witness')


def p12(q, key):
    side, = integer_groups(r'of side (\d+)', q)
    # Use a strict interior square of side L-1, so "contained" is unambiguous.
    h = s.Rational(1, 2)
    corners = list(it.product((h, side-h), repeat=2))
    corners[2], corners[3] = corners[3], corners[2]
    edges = zip(corners, corners[1:]+corners[:1])
    lhs = sum((a-c)**2+(b-d)**2 for (a, b), (c, d) in edges)
    assert lhs > int(key) > 0
    return dict(outcome='CONTRADICTED', side=side, interior_square_side=side-1,
                squared_sum=int(lhs), control='upper bound 0 rejected by same witness')


def p13(q, key):
    names = match(r'\((.) > (.) > (.)\)', q)
    assert key == 'b'
    if {'x', 'y', 'z'}.intersection(names):
        return invalid('The middle semiaxis x is also a coordinate. The symbol b is unbound.')
    # A circle in the span of (0,1,0) and u, with |u|=1 and u^T Q u=1/9.
    Q = s.diag(s.Rational(1, 25), s.Rational(1, 9), s.Rational(1, 4))
    t = s.Symbol('t')
    d, = s.solve(t/25 + (1-t)/4 - s.Rational(1, 9), t)
    U = s.Matrix([[0, s.sqrt(d)], [1, 0], [0, s.sqrt(1-d)]])
    assert U.T*U == s.eye(2) and U.T*Q*U == s.eye(2)/9
    # Any two-plane contains a unit direction v with first coordinate zero.
    # Averaging Q on the two ends of that diameter gives radius²/9 <= 1.
    assignment = {'b': 2, **dict(zip(names, (5, 3, 2)))}
    return check(assignment[key], 3, 1, assignment=assignment, direction_x_squared=str(d))


def p14(q, key):
    name, = match(r'\[0, (.)_i\]', q)
    assert key == (r'\frac{1}{2} L_1^2 L_2 L_3 - \frac{1}{6} L_1^3 (L_2 + L_3) + '
                   r'\frac{1}{12} L_1^4').replace('L', name)
    t = s.Symbol('t')
    def compare(a, b, c):
        raw = s.Rational(1, 2)*a*a*b*c - s.Rational(1, 6)*a**3*(b+c) + s.Rational(1, 12)*a**4
        integral = s.integrate(math.prod(1-t/x for x in (a, b, c)), (t, 0, min(a, b, c)))
        return raw, integral
    first = compare(1, 2, 3)
    swapped = compare(2, 1, 3)
    assert first[1] == swapped[1] and first[0] != swapped[0]
    return check(*first, swapped[0], lengths=[1, 2, 3], swapped_lengths=[2, 1, 3])


def p15(q, key):
    base, = integer_groups(r'base (\d+)', q)
    # m ones: even m>=4 splits into sums of first and second halves.
    # Odd m>=3 factors as (b^m-1)/(b-1) times (b^m+1)/(b+1).
    # Both factors are integers >1. One 1 gives 1, so only m=2 can be prime.
    for m in range(3, 15):
        number = sum(base**(2*i) for i in range(m))
        factor = (base**m-1)//(base-1) if m % 2 else base**m + 1
        assert 1 < factor < number and number % factor == 0
    candidate = base**2+1
    factors = s.factorint(candidate)
    assert math.prod(p**e for p, e in factors.items()) == candidate
    return check(int(key), int(s.isprime(candidate)), 2, base=base, factors=str(factors))


def p16(q, key):
    a, b = integer_groups(r'= (\d+)x - (\d+)x\^3', q)
    t, z = s.symbols('t z', positive=True)
    curve = a*t - b*t**3
    height = curve.subs(t, z)
    signed_area = s.integrate(curve-height, (t, 0, z))
    endpoint, = s.solve(signed_area, z)
    assert s.diff(curve, t).subs(t, endpoint) < 0 and height.subs(z, endpoint) > 0
    expected = s.simplify(height.subs(z, endpoint))
    assert abs(s.Rational(key)-expected) > s.Rational(3, 4)
    return check(s.Rational(key), expected, 0, coefficients=[a, -b], endpoint=str(endpoint))


def p17(q, key):
    r, h = integer_groups(r'radius (\d+) and height (\d+)', q)
    a, b, c = integer_groups(r'^\((\d+)\\sqrt\{2\} - (\d+)\)/(-?\d+)$', key)
    actual = (a*s.sqrt(2)-b)/c
    x = s.Symbol('x', positive=True)
    # At height x the cone radius is exactly the circumradius of the top square.
    constraint = r*(1-x/h) - x/s.sqrt(2)
    expected, = s.solve(constraint, x)
    assert 0 < expected < h and not equal(constraint.subs(x, actual), 0)
    return check(s.simplify(actual), expected, h, radius=r, height=h)


def p18(q, key):
    area, = integer_groups(r'area of (\d+)', q)
    assert key == rf'\frac{{7 - 3*{area} \sqrt{{5}}}}{{4}}'
    actual = (7-3*area*s.sqrt(5))/4
    assert actual < 0
    A, B, C = (s.Matrix(x) for x in ([0, 0], [1, 0], [0, 2*area]))
    z = (s.sqrt(5)-1)/2
    assert 0 < z < 1
    E, F, G = (z*a+(1-z)*b for a, b in [(B, C), (C, A), (A, B)])
    R, S, T = (B+F)/2, (C+G)/2, (A+E)/2
    for start, middle, end in ((A, R, E), (B, S, F), (C, T, G)):
        ratio = 1/(2*z)
        assert 0 < ratio < 1 and equal(middle-start, ratio*(end-start))
    rst = s.simplify(abs(s.Matrix.hstack(R-T, S-T).det())/2)
    return check(actual, rst, -1, area=area, domain='explicit triangle witness')


def p19(q, key):
    n, limit = integer_groups(r'multiple of (\d+).*?does not exceed (\d+)', q)
    factors = s.factorint(n)
    zeros = max(factors.pop(2, 0), factors.pop(5, 0))
    assert factors == {101: 1}
    # Repunits are coprime to 10. The recurrence starts at R0=0 and
    # returns there after four digits, so only multiples of four work.
    residues = [0]
    for _ in range(4):
        residues.append((10*residues[-1]+1) % 101)
    assert residues == [0, 1, 11, 10, 0]
    k = (limit-zeros)//4
    first = limit-4-zeros+1
    last = limit-4*k-zeros+1
    assert 1 <= last <= 4 and k*(first+last) % 2 == 0
    expected = k*(first+last)//2
    return check(int(key), expected, expected-1, divisor=n, min_zeros=zeros, terms=k)


def p20(q, key):
    x, y = integer_groups(r'coordinates \$\((\d+), (\d+)\)', q)
    assert x == y
    jumps = [(a, b) for a, b in it.product(range(-5, 6), repeat=2) if a*a+b*b == 25]
    assert len(jumps) == 12 and max(a+b for a, b in jumps) == 7
    assert all((a+b) % 2 == 1 for a, b in jumps)
    # Enumerate a bounded suffix. The remaining pairs advance (7,7) each.
    lower = 2*((x+6)//7)
    for length in (2, 4, 6, 8):
        pairs = (lower-length)//2
        remainder = x-7*pairs
        for moves in it.combinations_with_replacement(jumps, length):
            if sum(a for a, b in moves) == sum(b for a, b in moves) == remainder:
                assert pairs >= 0 and 2*pairs+len(moves) == lower
                return check(int(key), lower, lower-1, target=x, pairs_34_43=pairs, suffix=moves)
    raise ValueError('lower bound not attained by the search')


NOTES = [
    ('1938_11', 'For nonzero parameter b, the squared normal chord minus 27b² factors as b²(t²−2)²(4t²+1)/t⁴, attained at t²=2. The vertex gives no second endpoint.',
     'Rename the colliding y parameter in set 5. Retain the absolute value for nonzero parameters.'),
    ('1939_2', 'The tangent residual factors as (x−a)²(x+2a). A distinct intersection excludes a=0. The derivative ratio is 4.',
     'No box change. Read y in set 1 as the requested scalar, separate from the curve coordinate.'),
    ('1939_6_i', 'Integrate half the oriented area determinant of the no-slip trajectory over one revolution. The result is 2πr².',
     'No box change under the standard no-slip interpretation.'),
    ('1947_2', 'The continuous zero function satisfies the displayed equation. At zero the box gives 0^0, totalized to 1 by Lean and SymPy, or undefined in ordinary partial arithmetic. With the free second argument fixed at zero, 1+t² also satisfies the displayed equation but fails the key at twice the anchor. This literal check separates the colliding names in set 3.',
     'Quantify the actual arguments, use the requested x in the exponent and split off the identically zero solution.'),
    ('1947_10', 'At the four axial points the mean squared modulus is c²R⁴ + R²|a|² + |b|². With c=R the minimum R⁶ exceeds R² unless R=1.',
     'Restore the unit input circle if intended. Four sets have no admissible polynomial.'),
    ('1947_11', 'The offsets −2,−1,1,2 give a root at 10 and require 40. The frozen sum uses symbols outside the problem. See the explicit assignments.',
     'Sum the four displayed integer parameters. The distinct integer divisor sets of product 4 exhaust to one with sum zero.'),
    ('1948_2', 'Integrate cone cross-sectional area minus the two spherical disks, checking double roots at tangency. The result is 4πr²R²/(3(r+R)).',
     'No box change for positive unequal radii and an external common tangent cone. Equal radii give the cylinder limit.'),
    ('1952_1', 'Exhaust coefficient and reduced fraction parities through degree 9. Every admissible cleared value is odd. This finite check alone does not cover arbitrary degrees.',
     'No box change. Read the summation index as local and distinguish function names from degrees.'),
    ('1955_1', 'The common algebraic number field gives rational rank three for 1 and the two square roots in each set. No nonzero integer relation exists.',
     'No box change for these five pairs.'),
    ('1965_A5', 'Enumerate every permutation for sizes 1 through 8 and test each prefix against the stated adjacency rule. Counts double from 1 to 128. Larger sizes are untested here.',
     'No box change in the tested range.'),
    ('1966_A2', 'A 3,4,5 triangle gives 49/36 > 1 at inradius 1. With semiperimeter gaps (1/k,1,1), the expression times r² is (k²+2)/(2k+1), unbounded even after rescaling.',
     'There is no finite upper bound. Ask for the sharp lower bound if retaining 1/r². Rename the colliding side in set 4.'),
    ('1966_B1', 'A strictly interior square of side L−1 has sum 4(L−1)², greater than every frozen 4L for these L.',
     'Investigate 4L². The witness disproves the stored bound but does not prove the candidate upper bound.'),
    ('1970_A5', 'For semiaxes (5,3,2), an orthonormal plane restricts the quadratic form to I/9, giving radius 3. Every circle plane contains a unit direction with first coordinate zero, so averaging its two diameter endpoints bounds the radius by 3.',
     'Use the middle positive semiaxis. Rename the x parameter in set 3. Elsewhere b is the shortest axis or unbound.'),
    ('1970_A6', 'Lengths (1,2,3) give 3/8 by integrating the survival probability. The box gives 9/4, above the maximum possible minimum. Swapping the first two lengths also changes the key.',
     'Integrate the product of (1−t/L_i) from zero to the shortest length. Normalize by the product of lengths if integrating the raw volumes.'),
    ('1989_A1', 'With m ones and base b, even m≥4 splits into two equal blocks. Odd m≥3 gives factors (b^m−1)/(b−1) and (b^m+1)/(b+1), both integers above 1. Only b²+1 can be prime. All five are composite.',
     'Return the primality indicator of b²+1, zero for these bases.'),
    ('1993_A1', 'Solve the exact signed-area equation at the descending intersection of ax−bx³. Each decimal differs from the required height by more than 3/4.',
     'Use height (a/3)√(2a/(3b)).'),
    ('1998_A1', 'The top square must have circumradius equal to the cone radius at that height. Every frozen expression fails the equality.',
     'For radius R and height h solve s/√2=R(1−s/h), giving s=√2Rh/(h+√2R).'),
    ('2001_A4', 'Each box is negative. In coordinates A=(0,0), B=(1,0), C=(0,2K), cyclic side division at z=(√5−1)/2 satisfies all three midpoint conditions and gives a positive determinant area.',
     'The witness gives K(7−3√5)/4. Prove uniqueness before accepting the general formula.'),
    ('2020_A1', 'Separate trailing zeros needed for factors 2 and 5. The remaining factor 101 requires a multiple of four ones by the exact remainder cycle. Sum the arithmetic series of available zero counts.',
     'Use z=max(v₂(N),v₅(N)), k=floor((N−z)/4), count k(N+1−z)−2k(k+1) for these divisors.'),
    ('2021_A1', 'All 12 jumps change the coordinate sum by an odd integer at most 7. Each even minimum 2 ceil(d/7) is attained by the logged number of (3,4),(4,3) pairs and explicit suffix.',
     'Use the witnessed minima in sets 2 and 3. The suffix search establishes these five targets only.'),
]


def main():
    manifest = json.loads((V1/'data/inventory_manifest.json').read_text())['datasets']
    def load(field):
        spec = manifest[field]
        data = (ROOT/spec['path']).read_bytes()
        assert hashlib.sha256(data).hexdigest() == spec['sha256']
        return json.loads(data)

    path = ROOT/'data/Putnam-AXIOM_Variations_v4'
    os.environ.setdefault('VARIATION_GUARD_LOG', str(HERE/'logs/lean_gold_check/numeric_v_override.log'))
    bad = variation_guard.require_clean(str(path/'test.json'), str(path/'original.json'), override=True)
    assert len(bad) == 198
    with (V1/'results/results.csv').open() as file:
        assert [row['id'] for row in it.islice(csv.DictReader(file), 20)] == [n[0] for n in NOTES]
    tests = load('main_variations_v4_test')
    originals = load('main_original_v3')
    results = {}
    durations = {}
    for n, (identifier, evidence, correction) in enumerate(NOTES, 1):
        start = time.perf_counter()
        items = [row for row in tests if row['year']+'_'+row['id'] == identifier]
        assert [int(i['variation']) for i in items] == [1, 2, 3, 4, 5]
        if n == 14:
            original, = [row for row in originals if row['id'] == identifier]
            items.append(original)
        rows = []
        for item in items:
            key = box(item['solution'])
            test = globals()[f'p{n:02d}'](item['problem'], key)
            rows.append({'set': item.get('variation', 'original'), 'key': key, **test})
        outcomes = {row['outcome'] for row in rows}
        result = next(x for x in ['CONTRADICTED', 'OPEN', 'AGREES'] if x in outcomes)
        results[identifier] = dict(outcome=result, evidence=evidence, correction=correction, rows=rows)
        durations[identifier] = round(time.perf_counter() - start, 6)
    print('numeric_v_elapsed_s', json.dumps(durations), file=sys.stderr)
    assert len(results) == 20 and sum(len(v['rows']) for v in results.values()) == 101
    print(json.dumps(results, ensure_ascii=False))


if __name__ == '__main__':
    main()
