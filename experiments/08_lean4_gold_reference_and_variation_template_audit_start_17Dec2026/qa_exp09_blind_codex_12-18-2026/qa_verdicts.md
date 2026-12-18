# Stage B verdicts — 12-18-2026

The completed Stage A answers were saved before stageB_keys.md was opened; verdicts assess the literal statements and stored final keys, with statement ambiguity taking precedence over key disagreement.

1938_13 | KEY_DEFECT | The general distance is h max(0,1-m), with strict exterior condition m<1, whereas the stored pair omits the zero-distance case for m≥1.
1940_12 | KEY_DEFECT | The sphere equation needs the condition 1/a+1/b+1/c>0 and otherwise the locus is empty, since at zero sum the equation incorrectly includes the origin through which no tangent plane passes.
1940_3 | PROBLEM_DEFECT | The quantifier and domain of n are unspecified; for fixed integer n>1 the answer is C exp(λx) with λ^(n-1)=n, including a negative λ branch for odd n that the key also omits.
1941_2 | MATCH | The key equals the explicitly requested formal sum of the n=1 and n>1 derivative formulas, although it is not itself a valid derivative formula for each n.
1941_4 | PROBLEM_DEFECT | Six equal parts require b<c, in which case the lower endpoint is impossible and only (x-b)²(x-c) occurs, whereas the key sums in a form obtained from the degenerate case b=c.
1947_12 | KEY_DEFECT | For c≠0 the exact locus is {0} together with the sphere points having xy≠0, and for c=0 it is empty, so the full sphere key includes unattainable points.
1962_11 | PROBLEM_DEFECT | The problem does not specify which bounds to add, so the key's chosen nonsharp n-dependent bounds are not uniquely determined; the sharp uniform bounds instead sum to 5/4+e/(e-1).
1969_B4 | PROBLEM_DEFECT | Covering rectangles have unbounded area, whereas 1/4 is a guaranteed upper bound from a particular covering construction rather than the requested maximum.
1982_A5 | PROBLEM_DEFECT | The key 1/1983³ is a valid nonsharp lower bound, but the wording does not distinguish any lower bound from the greatest lower bound, which is the attained value 1/1155220446.
2005_A2 | KEY_DEFECT | The corrected count is 0 for n=1 and 2^(n-2) for n≥2, since the key otherwise gives the nonintegral count 1/2 at n=1.
2006_B6 | PROBLEM_DEFECT | The stated recurrence starts at n>0 and leaves a_1 unspecified despite only initializing a_0, while changing the start to n≥0 gives the key ((k+1)/k)^k.
2022_B1 | KEY_DEFECT | The corrected coefficient is Σ_{m_1+2m_2+...+nm_n=k} ∏_{j=1}^n a_j^(m_j)/m_j!, whereas the key is just one contribution to k!b_k and already fails for P(x)=x at k=2.
1938_5 | MATCH | The two limits are 0 and e², whose sum is e².
1940_14 | MATCH | The determinant is k^(n-1)(k+Σa_i²), giving the stored other factor.
1941_9 | MATCH | The independently derived triple is (log(1+sqrt(2)),1,+∞).
1942_5 | MATCH | The centroid equation gives [π+sqrt(π²+2π-4)]/[2(π-2)], algebraically identical to the key.
1947_10 | MATCH | The unit-circle mean of |P|² forces a=b=0 and hence sum zero.
1948_6_i | MATCH | The series equals arcsin(x)/sqrt(1-x²) on its real convergence interval |x|<1.
1957_8 | MATCH | Each absolute determinant term is (100!)² and has remainder 1 modulo 101.
1967_B5 | MATCH | The negative-binomial symmetry calculation gives 1/2.
1968_B5 | MATCH | Counting ordered complementary image and kernel lines gives p(p+1)=p²+p.
1976_A3 | MATCH | The two solutions (2,3,3,2) and (3,2,2,3) sum componentwise to (5,5,5,5).
1979_B4 | MATCH | The solution e^(3x) and constants (6,14,1) give e^(3x)+21.
1984_A6 | MATCH | For s≥1, g(s) is the last digit of 2^s and has least period 4.
1985_B1 | MATCH | The minimum is three nonzero coefficients and a minimizing root set has sum zero, giving 3.
1994_B4 | MATCH | The independently obtained Pell expressions for d_n diverge along both parity subsequences, giving +∞.
2000_A1 | MATCH | The infimum and supremum are 0 and A², so their sum is A².
2009_B2 | MATCH | Every cost is at most 1 and the single jump from 0 to 1 attains 1.
2015_B5 | MATCH | Independent exact counts give the stated constant 4, with the general-independence proof limitation recorded in Stage A.
2019_B1 | MATCH | The shell count gives 5n+1, agreeing also with exhaustive checks for n=0 through 11.
2020_B4 | MATCH | Averaging over cyclic rotations gives M(n)=1/(2n), hence M(2020)=1/4040.
2021_A2 | MATCH | The limit reduces to (1+1/x)^(x+1) and equals e.

Counts: MATCH = 21; KEY_DEFECT = 5; PROBLEM_DEFECT = 6; UNSURE = 0; TOTAL = 32.
