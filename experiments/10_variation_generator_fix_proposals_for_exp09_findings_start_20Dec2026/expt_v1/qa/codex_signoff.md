Putnam-AXIOM reference-data sign-off — 12-20-2026

**Overall: changes are required before blanket sign-off.** Four of the five data patches are acceptable as written; 1940_3 needs its complete answer in the box. Among the seven generator patches, G081 is rejected as written, and G072 and G091 require corrections. Acceptance below concerns the supplied text and mathematical change, subject to the explicit execution limits below.

Review scope: 1 model, 1 stage, with items divided among same-family Codex reviewers. Prior endorsement flags were not treated as evidence. Only files in this signoff directory were read; no network, git operation, paid API, external project import, or data modification was performed. This report is the only file written.

**Five proposed data fixes**

**1940_3 — ACCEPT_WITH_CHANGE.** Let h be an antiderivative of f. The condition is equivalent to (h^n)'=(h')^n, because the integration constants may be chosen. For n=1 every continuous f works. For n>=2, differentiation gives

\[
h'\big((h')^{n-1}-nh^{n-1}\big)=0.
\]

With A=n^{1/(n-1)}, this implies |h'|<=A|h|. If h vanishes at one point, the differential inequality forces h to vanish throughout the connected interval. Otherwise h'/h is continuous and takes values in {0,A} for even n or {0,A,-A} for odd n, so it is constant. The zero value yields f=0; the other values yield f=Ce^{Bx}, B^{n-1}=n. Conversely, taking h=(C/B)e^{Bx} verifies every such f, including C=0.

The proposed key and proof repair are correct, but the only final box still omits n=1, despite the patched question expressly including it. **Reason:** the patch under-edits the answer extracted from the solution box.

Exact required change: replace the proposed passage beginning “Thus, including the zero solution, the answer for $n\ge2$ is” and its display by:

```latex
Combining this with the case $n=1$, the complete answer is
\[
\boxed{\begin{cases}
\text{any continuous }f:I\to\mathbb R,&n=1,\\
Ce^{Bx},\quad C,B\in\mathbb R,\quad B^{n-1}=n,
&n\in\mathbb Z,\ n\ge2.
\end{cases}}. \tag{8}
\]
```

Keep the following explanation of B and C. The added positive-integer and continuity hypotheses explicitly select a scope that was not fully stated in the original question; this acceptance is for that scope, not for arbitrary real exponents.

**1947_12 — ACCEPT.** Put R=x^2+y^2+z^2. Pairwise orthogonality gives R=xu+yv=xu+zc=yv+zc, hence xu=yv=zc and R=2zc. If c=0, P must be the origin and PC is not a line, so the geometric locus is empty. If c!=0 and z=0, P is the origin and nonzero u,v work. Otherwise zc!=0 forces xy!=0. Conversely, any sphere point with xy!=0 works with u=zc/x and v=zc/y. Thus the proposed sphere restricted to xy!=0, together with the origin, is exactly right. **Reason:** the patch replaces the necessary sphere equation by the complete locus without changing the question. It uses the solution's convention that perpendicular lines are nondegenerate; allowing zero vectors as “orthogonal” would change the c=0 case.

**2022_B1 — ACCEPT.** Expanding the product

\[
e^{P(x)}=\prod_{j=1}^n\sum_{m_j\ge0}\frac{a_j^{m_j}x^{jm_j}}{m_j!}
\]

shows that b_k is exactly the proposed sum over nonnegative integer tuples satisfying sum(j m_j)=k. It gives b_0=1, b_1=a_1, and b_2=a_1^2/2+a_2, with absent higher coefficients interpreted as zero. The old boxed expression is only one contribution to k!b_k. **Reason:** the three edits supply the actual coefficient, correct the parity claim to k!b_k, and remove the erroneous competing box. The current “find b_k” question remains unchanged. Restoring the original nonvanishing proof problem would be a separate task change. Minor retained notation: the auxiliary proof reuses n as a summation index and implicitly pads a degree-one polynomial with a_2=0; explicit zero-padding would improve clarity.

**1962_11 — ACCEPT, with the task change recorded.** Write S_n=sum_{j=1}^n(j/n)^n. Strict convexity and the composite trapezoidal rule give

\[
\frac1{n+1}<\frac{S_n-1/2}{n},\qquad
S_n>\frac{3n+1}{2n+2}.
\]

Also S_n<=sum_{i=0}^{n-1}e^{-i}<e/(e-1)<2. The two named bounds therefore sum to (7n+5)/(2n+2). **Reason:** explicitly supplying the lower bound resolves the original nonuniqueness, and the fraction replacements repair genuine mathematical notation errors. This changes an underdetermined bound-finding question into summing two specified bounds; it does not establish that those bounds are sharp. The box is correct and unchanged. Apply all occurrences of the five replacement patterns: there are 16 occurrences in total, not just five individual occurrences.

**1938_13 — ACCEPT.** On the ellipsoid, the linear functional Ax+By+Cz ranges over [-m,m], by Cauchy–Schwarz after scaling the coordinates. The distance to the plane is h times the minimum of |1+t| over that interval, namely h max{0,1-m}. Strict exterior separation is equivalent to m<1; m=1 is tangency. **Reason:** the replacement corrects negative “distances” for intersecting planes while preserving the intended exterior condition. The geometric wording presupposes nonzero semiaxes and a nonzero plane normal.

**Six unclear originals: recommended rulings**

**1940_12 — PATCH the stated tangency convention; retain the sphere key under projective tangency.** Set D=diag(1/a,1/b,1/c). For orthonormal plane normals u_i and intersection point p, projective tangency means u_i^T D u_i=(u_i dot p)^2. Summation gives ||p||^2=tr(D). Conversely, D-pp^T then has trace zero and has an orthonormal basis with zero diagonal: choose a unit zero of its quadratic form between extreme eigenvectors, and repeat in the perpendicular two-dimensional subspace, which still has trace zero. This constructs the required planes.

Finite Euclidean tangency additionally requires every u_i dot p to be nonzero. For a=b=1,c=-1/2, the displayed locus is only the origin, but no finite tangent plane passes through the origin. Thus the distinction changes the answer. Add to the problem: “Include asymptotic planes tangent at points at infinity, using projective tangency.” Also replace the erroneous solution identity sum(alpha_i^2/a)=sum(beta_i^2/b)=sum(gamma_i^2/c)=1 by sum(alpha_i^2)=sum(beta_i^2)=sum(gamma_i^2)=1, and add the converse construction above. The supplied solution establishes only necessity. A complete alternative finite-tangency locus was not checked.

**1941_2 — PATCH; remove branch-summing and return the derivative itself.** For phi_k(x)=integral_0^x (x-t)^k e^{nt}/k! dt, repeated differentiation gives D^n phi_k=n^{n-k-1}e^{nx}. Consequently, for positive integer n,

\[
\boxed{e^{nx}\sum_{j=0}^{n-1}n^j}.
\]

Delete “If there are ranges and in turn multiple expressions return their sum.” Replace the key and final box by `e^{nx}\sum_{j=0}^{n-1}n^j`. The old key follows one possible formal aggregation convention, but that convention depends on how the cases are written; it is not the derivative and is undefined at n=1. At n=2,x=0 the derivative is 3 while the stored aggregate is 4. This recommendation intentionally resolves the convention in favor of the original mathematical quantity.

**1941_4 — PATCH the aggregation convention; retain the key under that convention.** After translating b to zero, f=x(x-a)(x-c), and f'(c/2)=-c^2/4, f'(2c/3)=-ac/3. The endpoint cases are b=c and a=b, represented respectively by (x-a)(x-b)^2 and (x-b)^2(x-c). Their formal sum is the existing (x-b)^2(2x-a-c).

Replace the final instruction by: “For the endpoint cases $b=c$ and $a=b$, respectively, write the repeated factor as $(x-b)^2$, and add these two case expressions once each as formal expressions before imposing either equality.” This fixes representation dependence and counting overlapping endpoint cases. The aggregate has leading coefficient 2; it is not itself the monic polynomial f. Correct the solution's missing factor by replacing `f(x) = (x - a)(x - c)` with `f(x) = x(x - a)(x - c)`, and move “which makes the final answer” outside the displayed math. Include the degenerate fourth subinterval when b=c, as the solution already does.

**1969_B4 — RECLASSIFY as proof.** Restore: “Show that any curve of unit length can be covered by a closed rectangle of area $\frac14$.” The construction gives a^2+4b^2<=1, so 4ab<=a^2+4b^2<=1; a smaller cover can be enlarged to area exactly 1/4. Covering rectangles themselves have no finite maximum area because they can be enlarged indefinitely. The convention at stake is a sufficient universal covering bound versus an extremal area. Replacing “maximum” by “minimum” would ask a different problem whose sharpness this proof does not establish. If the current literal question were retained instead, its answer would be “no finite maximum.”

**1982_A5 — RECLASSIFY as proof.** Restore the supplied original request to prove r>1/1983^3. The stored number is a valid strict lower bound, but “the lowerbound” does not distinguish that from the greatest lower bound.

The claimed sharper minimum can also be verified independently. Assume b<=d. For b>=1983, r>=1/1983. Otherwise put t=b-a>=1 and E=td-bc>=1. Then

\[
r=\frac{tE}{b(bc+E)}\ge\frac{t}{b(bc+1)}
\ge\frac1{b^2(1983-b)+b},\qquad 2\le b\le1982.
\]

The last inequality follows from c<=1982-b+t and t>=1. The denominator has its integer maximum 1155220446 at b=1322, attained with (a,b,c,d)=(1321,1322,661,873843). Thus the exact minimum is 1/1155220446, not the boxed bound. A minimum-finding rewrite would substantially change the task.

The retained proof needs additional corrections: replace `1 + \frac{bc}{\lfloor b-a\rfloor}` by `1+\left\lfloor\frac{bc}{b-a}\right\rfloor`; replace the strict inequality before 1-1982/1983 by a nonstrict one; and explicitly use the minimizing denominator d_0 and r(d)>=r(d_0)>=1/(b d_0), rather than bounding an arbitrary d. Remove the unmatched trailing `\]` from the modified problem if that text is retained.

**2005_A2 — PATCH the key and final box to include n=1.** The answer is

\[
\boxed{\begin{cases}0,&n=1,\\2^{n-2},&n\ge2.\end{cases}}
\]

For n=1 the first and last vertices would both be (1,1), contradicting unique visitation. The proposal list's “count is 1/2” is false: 1/2 is the defective formula's value, whereas the count is zero. For n>=2, the even-cardinality subsets containing n give 2^{n-2}. Independent exhaustive path enumeration for n=1,...,6 gave 0,1,2,4,8,16. The convention is whether an unstated n>=2 restriction can be introduced only in a solution; it cannot remove the problem's n=1 case. The inverse-bijection sentence also needs `(a_i,2)` instead of `(a_1,2)` and should specify directed consecutive vertices rather than merely points contained in the path.

**Seven generator patches and their oracles**

**G045 / 1973_A1 — ACCEPT.** With side fractions x,y,z in [0,1/2], the area ratio is 1-x-y-z+xy+yz+zx. Each partial derivative, such as -1+y+z, is nonpositive, so the minimum is 1/4, attained at the three midpoints. The new request for the largest universally guaranteed n is correct. The coordinate-area grid oracle is computationally independent, checks the box and wording, and is adequate regression evidence for this change when supplemented by this proof; its finite floating-point grid alone cannot prove a universal minimum. No substantive residual defect identified in the supplied hunk.

**G047 / 1975_B5 — ACCEPT, with an inadequate output oracle.** Applying x d/dx to monomials gives f_n(p)=sum_k k^n p^k/k!, hence sum_n f_n(p)/n!=exp(pe); the double series is absolutely convergent for finite real p. The corrected f_{n+1}=xf_n' recurrence is right. The oracle evaluates the series for p=1,2,3 but never compares the returned solution box with the answer, so it could pass a wrong boxed output. It is an independent numerical identity check, not an adequate generator-answer test. Residual text: “all terms are positive” should be “nonnegative” for positive p, and requires an absolute-convergence argument if negative p is permitted; the question's summation is also outside math delimiters. Full parameter ranges were not supplied.

**G070 / 2014_B2 — ACCEPT for the supplied mathematical correction.** Under the intended assumptions k>1, |f|<=1, integrability, and integral_1^k f=0, let m=(k+1)/2 and let g be +1 before m and -1 after m. For h=g-f, integral h=0 and h(x)(1/x-1/m)>=0, proving

\[
\int_1^k f(x)/x\,dx\le\int_1^k g(x)/x\,dx
=\log\frac{(k+1)^2}{4k}.
\]

The optimizer g attains equality. The patch correctly repairs both the half-integer switch point and denominator. The 59 formula comparisons reuse the target formula; the six linear programs are a genuinely independent optimization check, with the midpoint aligned to the mesh. Together with the proof, this is adequate regression coverage of the parity bug, although LP checks remain numerical and their failure does not affect `wrong`. Residual text: one differential remains hard-coded `dx` when the integration variable is customizable. Full question assumptions and `replace_map` rendering could not be executed from these excerpts.

**G072 / 2015_A2 — ACCEPT_WITH_CHANGE.** Normalization ensures a positive multiplier m coprime to six. Odd-power factorization shows a_5=362 divides a_{5m}, so 181 is a factor. The output proof stops there, but the question asks for the smallest odd prime factor.

Complete modular recurrence cycles independently give the following exhaustive list of odd primes below 181 that have any zero term:

| Prime | Period of (a_n,a_{n+1}) | Zero indices modulo period |
|---|---:|---|
| 7 | 8 | 2, 6 |
| 13 | 12 | 3, 9 |
| 31 | 32 | 8, 24 |
| 37 | 36 | 9, 27 |
| 61 | 60 | 15, 45 |
| 73 | 36 | 9, 27 |
| 79 | 80 | 20, 60 |
| 97 | 16 | 4, 12 |
| 103 | 104 | 26, 78 |
| 109 | 108 | 27, 81 |
| 127 | 128 | 32, 96 |
| 151 | 152 | 38, 114 |
| 157 | 156 | 39, 117 |

These cycles were obtained by iterating (u,v)->(v,4v-u) modulo each prime from (1,2) until the initial pair returned. Every zero index is even or divisible by three, so none can be 5m with gcd(m,6)=1.

Exact required solution addition before “The answer is”: “Iterating the recurrence modulo each odd prime below 181 gives the periods and zero residues in the following table [insert the table above]. Primes not listed have no zero residue. Every listed zero index is divisible by 2 or 3. Since the chosen multiplier k satisfies gcd(5k,6)=1, no odd prime below 181 divides a_{5k}. Therefore 181 is the smallest odd prime factor.” Render this mathematical text with the generator's chosen sequence-variable name.

The existing oracle independently computes exact recurrence values and trial-divides by smaller primes. It adequately checks its 101 examples, but does not establish the general result or validate the proof. Its exceptions and hard-coded-403 flag do not contribute to `wrong`. The normalization silently changes requested inputs; it is a domain restriction, not just a wording repair. Replace the comment claiming “holds exactly ... (checked for 1..100)” by “Choose a positive multiplier coprime to 6; the divisibility and modular-period arguments establish that the smallest odd prime factor is 181.” A bounded experiment alone cannot justify “exactly.”

**G081 / 2018_B6 — REJECT.** The patch still prints literal `|S|` instead of substituting the set name. More seriously, it fixes the length L and sum M, then asks for the smallest c for that fixed set; this is not the universal quantification that would give 1009/1024. At the oracle's L=7,M=11, the true cardinality is binomial(10,6)=210, so the smallest nonnegative c is (210/2048)^{1/7}=0.7222681722, while 1009/1024 gives the loose bound approximately 1847.00648. If L is even and c is not restricted to be nonnegative, there is no smallest real c. The unchanged solution also incorrectly calls its bound a “maximum value,” and proves no optimality.

A suitable replacement aligned with the proposal's bound-only intent is the following generated question text:

```python
functional_q = f'Let ${S}$ be the set of sequences of length ${length}$ with entries in $\\{{1,2,3,4,5,6,10\\}}$ and sum ${total_sum}$. Using the weights $2^{{-s}}$ for the allowed entries $s$, find the upper bound on $|{S}|$ obtained by summing the weights of all sequences of this length.'
```

Replace the solution's faulty induction and “maximum” language with the weighted-sum argument. If a(L,M) is the count, then

\[
\sum_M a(L,M)2^{-M}
=\left(\sum_{s\in\{1,2,3,4,5,6,10\}}2^{-s}\right)^L
=\left(\frac{1009}{1024}\right)^L.
\]

Any single summand is at most the total, yielding the existing boxed bound 2^M(1009/1024)^L. For positive L it is strictly smaller, since other sums occur. This also avoids the induction's unhandled empty-sequence base case. Alternatively, an explicitly universal optimal-c question needs a further proof: there are at most 9L+1 sums, so some weighted count is at least (1009/1024)^L/(9L+1); taking L-th roots proves optimality as L grows.

The oracle is independent dynamic programming but **inadequate for the patched question**: after generating a fixed L=7,M=11 instance, it studies all sums at K=2000. It never checks the returned box, substituted name, fixed-instance minimum, or proof. A 1.5% numerical tolerance cannot certify an exact optimal constant. Its zero `wrong` result is not sign-off evidence for this patch.

**G091 / 2021_B6 — ACCEPT_WITH_CHANGE.** For fixed triplets independent of their values, the median CDF map is G(t)=3t^2-2t^3. Since G'<=3/2 on [0,1/2], the inverse-CDF integral gives mu_k>=(2/3)mu_{k-1}. Therefore mu_n(3/2)^n is nondecreasing. The range includes n=0, where mu_0=1/4, so the largest C is exactly 1/4.

The revised question and boxed constant are correct, but the solution still defines mu_k as E[X_k-1/2], which is zero by symmetry. Exact required edit inside the Python f-string:

```text
before: expected value of ${var_X}_k - \\frac{{1}}{{2}}$
after:  expected value of $|{var_X}_k - \\frac{{1}}{{2}}|$
```

Also replace `Partition the sequence into ${var_N} triplets` by `Partition the sequence into ${var_N} consecutive triplets` to state the grouping assumed by the independence argument. If c_2021=0 is allowed, the preamble must say that no trimming occurs; the current instruction to produce 3^{-1} numbers is invalid. The parameter domain is unavailable here.

The oracle's CDF quadrature is a useful independent numerical expectation check, although it shares the median recurrence and has no certified error bound. It tests n=0,...,24 and only one generated question/key. It is adequate numerical regression support after the analytic proof, but cannot catch the wrong expectation definition or grouping ambiguity.

**G092 / 2023_A1 — ACCEPT for the loop correction; full problem-level sign-off remains conditional.** For g(n)=n(n+1)(2n+1)/6, the new loop stops at the least positive n with g(n)>c. In particular, c=g(m) now returns m+1 rather than m. The oracle's separate `next(...)` enumeration checks 3000 inputs and detects equality boundaries; it is adequate for this local loop defect. It shares the square-sum characterization and does not independently derive that characterization from the original problem, which is absent from the diff. There are 66 exact boundaries in the reported range 1..100000, since g(66)=98021 and g(67)=102510; the supplied test does not cover all of them. No residual defect in the shown comparison change was found.

**The extra putnam2022.py.diff is not a mathematical sign-off.** It removes the shown conflict markers and retains the branch using two-decimal rounding. No supplied oracle covers this generator. The subsequent uses of rounded square-root thresholds, the full resulting function, and whether other conflict markers exist cannot be checked from the excerpt. Treat it as an unverified merge resolution outside the seven-fix acceptance table.

**Verification and limits**

In-memory checks against the supplied originals established that every proposed before-string matches and every edit agrees exactly between patches.json and changelog_proposed.csv. Global application leaves one box in each of the five patched solutions; only 1940_3 fails to put its complete proposed key in that box. All 16 malformed binomial occurrences in 1962_11 are removed by global replacement. Exact rational checks verified its inequalities and bound sum for n=2,...,100. Independently derived coefficient recurrences agreed with the 2022_B1 multinomial expression for 55 cases covering k=0,...,10 and five polynomials, including negative and zero coefficients. Additional in-memory checks covered the geometric identities, the six small rook-tour counts, the sharp 1982_A5 bound, modular cycles for G072, and the G081 counterexample. These computations supplement the mathematical arguments above.

The provided verification script parses, but was **not executed**: it imports a `variations` package that is not supplied in this directory and writes another output file. `verify_after.json` is historical supplied evidence referring to `/tmp/pa10_work`; it has no source hashes, so I cannot establish that those reported passes used these exact patches. The script also exits successfully even when checks report wrong answers or errors. In particular, G070's LP flag and G072's exceptions/hard-coded-text flag are not folded into their `wrong` counts, and G047/G081 do not compare the generated boxed answers to their numerical expectations.

I could not check full generator imports, registry behavior, actual parameter ranges, full rendering, released rows, the application script, separate stored key fields, Lean statements or compilation, repository state or landing, upstream historical sources, or the provenance of previous model reviews. These materials are not present in the permitted directory. The originals JSON supplies problem/solution text rather than an independently inspectable key database. No external model setting was inspected; the exact runtime model identifier and effort are not exposed to this reviewer, so the model line below does not claim the requested master-model pin was verified.

| Item | Verdict / recommendation | Decisive reason or condition |
|---|---|---|
| Data 1940_3 | ACCEPT_WITH_CHANGE | Include n=1 in the final box. |
| Data 1947_12 | ACCEPT | Complete locus, with nondegenerate-line convention. |
| Data 2022_B1 | ACCEPT | Correct coefficient sum and unique correct box. |
| Data 1962_11 | ACCEPT | Valid specified bounds; task narrowing acknowledged. |
| Data 1938_13 | ACCEPT | Correct distance for intersecting and exterior planes. |
| Unclear 1940_12 | PATCH | State projective tangency, fix identity, prove converse. |
| Unclear 1941_2 | PATCH | Remove representation-dependent branch sum. |
| Unclear 1941_4 | PATCH | Specify formal aggregation and fix solution typos. |
| Unclear 1969_B4 | RECLASSIFY | Restore sufficient-cover proof; no finite maximum. |
| Unclear 1982_A5 | RECLASSIFY | Restore proof of a valid nonsharp bound; repair proof. |
| Unclear 2005_A2 | PATCH | Include the actual n=1 count, zero. |
| Generator G045 | ACCEPT | Universal minimum area ratio is 1/4. |
| Generator G047 | ACCEPT | Recurrence fixed; output oracle remains inadequate. |
| Generator G070 | ACCEPT | Correct optimizer and formula in intended domain. |
| Generator G072 | ACCEPT_WITH_CHANGE | Add proof that 181 is the smallest odd prime factor. |
| Generator G081 | REJECT | Wrong quantifiers, unbound name, and maximum/bound confusion. |
| Generator G091 | ACCEPT_WITH_CHANGE | Correct absolute value and specify fixed grouping. |
| Generator G092 | ACCEPT, local change | Strict-boundary loop fixed; full problem not supplied. |
| putnam2022 merge resolution | NOT CERTIFIED | Full function and mathematical oracle absent. |

MODEL: GPT-6 (exact runtime model ID unavailable) effort unavailable
