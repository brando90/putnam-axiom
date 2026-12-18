# Independent Stage A answers

Completed without opening stageB_keys.md. Date: 12-18-2026.

## ITEM 1938_13
Answer: distance = h max(0,1-m); the plane is strictly outside precisely when m<1 (equivalently a²A²+b²B²+c²C²<1). The linear functional Ax+By+Cz ranges from -m to m on the ellipsoid.
Confidence: high, with the usual positive semiaxes and nonzero plane normal.

## ITEM 1940_12
Answer: x²+y²+z²=1/a+1/b+1/c, provided this right side is positive; otherwise there is no such finite intersection. For an orthonormal triple of tangent-plane normals u, summing (u·X)²=uᵀdiag(1/a,1/b,1/c)u gives the equation; a traceless quadratic form admits an orthonormal basis with zero diagonal, yielding the converse. A zero right side would force X=0, through which no tangent plane to this nonsingular central quadric passes.
Confidence: high for the necessary equation; medium for the full converse across indefinite quadrics.

## ITEM 1940_3
Answer: for a fixed integer n>1 and differentiable real functions, f(x)=C exp(λx), where λ^(n-1)=n, including C=0. Differentiating with F'=f gives f^n=nF^(n-1)f; taking F=f/λ verifies the result. If n=1 every integrable function works; if the identity is required simultaneously for all positive integers n, only f=0 works. The prompt does not specify this quantifier or the domain of n.
Confidence: high under the stated fixed-integer interpretation; ambiguous as written.

## ITEM 1941_2
Answer: e^(nx)(n^n-1)/(n-1) for n>1, and e^x for n=1. Each convolution term contributes n^(n-1-j)e^(nx), for j=0,...,n-1. If the artificial instruction to add the two range formulas is literal, the requested sum is e^x+e^(nx)(n^n-1)/(n-1), rather than the derivative at one n.
Confidence: high.

## ITEM 1941_4
Answer: for b<c the critical point lies in (b+(c-b)/2,b+2(c-b)/3]; only the upper endpoint can occur, and it requires a=b, giving f(x)=(x-b)²(x-c). Writing d=b-a and L=c-b, f'(b+L/2)=-L²/4 and f'(b+2L/3)=dL/3 proves this. The lower endpoint is impossible for a genuine interval. If b=c is admitted, the interval has zero length and its six parts are undefined; the formal repeated-root polynomial is (x-a)(x-b)². Thus adding two endpoint forms is not a well-defined request for a nondegenerate interval.
Confidence: high.

## ITEM 1947_12
Answer: if C=(0,0,c), the algebraic locus is x²+y²+z²=2cz. Indeed the three orthogonality equations imply xu=yv=cz and x²+y²+z²=2cz, where U=(u,0,0), V=(0,v,0). Strictly, when c≠0 and orthogonal segments are nonzero, the attainable locus is the origin together with the points on this sphere having xy≠0; the other points require infinite u or v. If C is the origin there is no nondegenerate configuration.
Confidence: high; the sphere alone describes the closure, not every attainable point.

## ITEM 1962_11
Answer: the usual elementary bounds are 1<S_n<2 and their sum is 3. If sharp bounds are intended, inf S_n=5/4 (attained at n=2) and sup S_n=e/(e-1), giving 5/4+e/(e-1). Reindexing S_n=Σ_{j=0}^{n-1}(1-j/n)^n shows monotonicity and convergence to Σ e^(-j). The prompt does not specify sharpness, so a uniquely determined sum of arbitrary bounds is not defined.
Confidence: high.

## ITEM 1969_B4
Answer: there is no finite maximum area as worded. Once a rectangle covers a curve, arbitrarily large rectangles also cover it; even a fixed square of side 2 covers every translated unit-length curve. A least universal upper bound on the area of a chosen covering rectangle is a different minimization problem.
Confidence: high about the wording defect; no claim about the intended minimax constant.

## ITEM 1982_A5
Answer: r≥1/1155220446, attained at (a,b,c,d)=(1321,1322,661,873843), or by swapping the two fractions. To exclude a smaller r, order a/b≥c/d; then b≤2a, write b=a+k with 1≤k≤a, and minimize d at floor(bc/k)+1. The integer numerator gives r≥1/[b(floor(bc/k)+1)]≥1/[(a+1)²c+(a+1)]. Maximizing the final denominator over a+c≤1982 gives 1155220446 at a=1321,c=661. Here b≤2a follows from a/b≥(1-r)/2 and the hypothetical r<1/1155220446<1/(2a+1).
Confidence: high.

## ITEM 2005_A2
Answer: 2^(n-2) for n≥2, and 0 for n=1. The usual three-row frontier path count doubles with each added column after n=2. Direct exhaustive counts for n=2,...,9 are 1,2,4,8,16,32,64,128. For n=1 the requested first and last vertices coincide, contradicting the unique-visit condition.
Confidence: medium-high; general recurrence not fully proved here.

## ITEM 2006_B6
Answer: under the intended recurrence for n≥0, ((k+1)/k)^k. With b_n=a_n^((k+1)/k), the mean value theorem gives b_(n+1)-b_n→(k+1)/k, hence b_n/n→(k+1)/k. Literally n>0 leaves a_1 unspecified and a_0 unused; positivity or the start index needs correction.
Confidence: high for the intended limit; high about the missing initialization.

## ITEM 2022_B1
Answer: b_k=Σ_{m_1+2m_2+...+nm_n=k} ∏_{j=1}^n a_j^(m_j)/m_j!, where all m_j are nonnegative integers. This follows by multiplying exp(a_j x^j); b_0=1. The oddness assumption is unnecessary for this coefficient formula.
Confidence: high.

## ITEM 1938_5
Answer: e². The first limit is 0 and the second is e², since log(1+sin(2t))/t→2 and averaging preserves this limit.
Confidence: high.

## ITEM 1940_14
Answer: k+Σ_{i=1}^n a_i². The matrix kI+aaᵀ has determinant k^(n-1)(k+aᵀa), as a polynomial identity also valid at k=0.
Confidence: high.

## ITEM 1941_9
Answer: (log(1+sqrt(2)), 1, +∞). The first is a Riemann sum for ∫₀¹(1+t²)^(-1/2)dt; the second has n terms asymptotic uniformly to 1/n; the third has n² terms, each at least 1/(sqrt(2)n).
Confidence: high.

## ITEM 1942_5
Answer: b/a=[π+sqrt(π²+2π-4)]/[2(π-2)]. The half-torus centroid is at radial distance (2/π)(b+a²/(4b)); setting this equal to its inner surface radius b-a gives the stated positive root greater than 1.
Confidence: high, assuming a uniform solid generated by the circular disk.

## ITEM 1947_10
Answer: a=b=0, so a+b=0. The constant Fourier coefficient of |z²+az+b|² on the unit circle is 1+|a|²+|b|², which must equal 1.
Confidence: high.

## ITEM 1948_6_i
Answer: arcsin(x)/sqrt(1-x²), for real |x|<1. This function satisfies (1-x²)y'=1+xy and y(0)=0, giving exactly the displayed coefficient recurrence. The series diverges at x=±1.
Confidence: high.

## ITEM 1957_8
Answer: 1. Every unsigned determinant term equals (100!)², and Wilson's theorem gives (100!)²≡1 (mod 101).
Confidence: high.

## ITEM 1967_B5
Answer: 1/2, interpreting the expansion as 2^(-n)(1-1/2)^(-n). The first n terms sum to the probability that the nth success in fair Bernoulli trials occurs by trial 2n-1, which is 1/2 by symmetry.
Confidence: high.

## ITEM 1968_B5
Answer: p(p+1). Each matrix is a rank-one idempotent with complementary image and kernel lines; there are p+1 choices for the image and p other choices for the kernel.
Confidence: high.

## ITEM 1976_A3
Answer: (5,5,5,5), from (p,q,r,s)=(2,3,3,2) and (3,2,2,3). One prime must be 2. For q odd, q^s=2^r+1 forces s even by factoring q^s-1 when s is odd; factoring (q^(s/2)-1)(q^(s/2)+1) then forces factors 2 and 4. The alternative q^s=2^r-1 rules out odd s by factoring q^s+1, and even s by reduction modulo 8 (r=2 is immediate).
Confidence: high.

## ITEM 1979_B4
Answer: e^(3x)+21, with (a,b,c)=(6,14,1). A homogeneous basis is e^(3x), x²+x, and a particular solution is 2. The conditions give f(x)=2+2x²+2x-e^(3x), so (f(-2)-6)(f(2)-14)=1.
Confidence: high.

## ITEM 1984_A6
Answer: p=4. The last-nonzero-digit recurrence D(5m+r)≡D(m)D(r)2^m mod 10 gives g(s)≡2^s mod 10 for s≥1, whose least period is 4. Each base-5 digit 1 at position a contributes exponent (5^a-1)/4≡a mod 4.
Confidence: high.

## ITEM 1985_B1
Answer: 3, achieved by roots {-2,-1,0,1,2}, whose polynomial is x⁵-5x³+4x. A two-term polynomial cannot have five distinct real roots; with three terms, Descartes' rule applied to p(x) and p(-x) forces exponents 5,3,1, so every minimizing set has root sum zero.
Confidence: high.

## ITEM 1994_B4
Answer: +∞. Set λ=3+2sqrt(2). The Pell identities give d_n=λ^(n/2)-λ^(-n/2) for odd n, and d_n=(λ^(n/2)-λ^(-n/2))/sqrt(2) for even n; both diverge.
Confidence: medium-high; the gcd identities need an elementary coprimality argument for a full proof.

## ITEM 2000_A1
Answer: A². The infimum of the square sum is 0 and its supremum is A², with neither attained by an infinite strictly positive sequence. Geometric sequences approach both bounds.
Confidence: high.

## ITEM 2009_B2
Answer: 1. For jumps with endpoints 0=t₀<...<t_m=1, the cost is Σ t_i²(t_i-t_(i-1))≤Σ(t_i-t_(i-1))=1; a single jump attains equality.
Confidence: high.

## ITEM 2015_B5
Answer: 4. Exact Hamilton-path enumeration in the graph on {1,...,n} with edges of length 1 or 2 gives P₂,...,P₁₀=2,6,12,20,34,56,88,136,208, giving 4 for all four directly checked differences. The problem's asserted independence then determines its value already from n=2.
Confidence: high for the constant; this does not independently prove the asserted general independence.

## ITEM 2019_B1
Answer: 5n+1. There is one origin-centered square per shell, and four additional squares per consecutive pair of shells, each having the origin as one vertex. Classifying the available axis/diagonal coordinates excludes other squares. Exhaustive enumeration for n=0,...,11 gives 1,6,11,...,56.
Confidence: medium-high; coordinate classification is summarized rather than fully expanded.

## ITEM 2020_B4
Answer: 1/4040. Rotate a bridge's 2n increments and recenter: the reciprocal q for rotation at i is 3^(s_i)/Σ_{j=0}^{2n-1}3^(s_j). The sum over all 2n rotations is 1; rotation preserves the uniform set of bridges, so M(n)=1/(2n).
Confidence: high.

## ITEM 2021_A2
Answer: e. Taking the logarithmic limit gives g(x)=(x+1)^(x+1)/x^x, hence g(x)/x=(1+1/x)^(x+1)→e.
Confidence: high.
