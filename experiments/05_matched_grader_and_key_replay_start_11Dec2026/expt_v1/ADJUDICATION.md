# Putnam-AXIOM answer audit • 12-11-2026

As of 12-11-2026. This is a computational and mathematical review by Codex. The release still requires independent review of its labels. [Rows and identifiers](results/item_audit.csv) · [Arithmetic checks](key_checks.py) · [74 checked expressions or values](results/key_checks.json) · [Draft changes](https://github.com/brando90/putnam-axiom/tree/89dacaf89da1a234b508ab2ffa5ba519979d6598/experiments/02_frontier_models_original_vs_variations_nov2026/audit_2026-12-10)

## All ten key differences used in the fixed-prompt 100-pair comparison

Only one original and nine first variations have a different normalized draft key with byte-identical problem text. Other edited keys require responses to different questions. All row indices are zero-based. Here $O$ and $V$ identify the archived original and variation.

| Item | Assessment and independent check |
|---|---|
| V:060 | The four distinct signed integer factors of 4 must be $-2,-1,1,2$. Their sum is zero. The requested value $4l$ is $j+n+p+s$ in the question's variables. The frozen key used other letters. |
| V:145 | The enclosing square gives $4\cdot46^2=8464$, disproving the old upper bound 184. For any inscribed convex polygon, total horizontal variation is at most twice the side length $s$. Every horizontal displacement has magnitude at most $s$, so the sum of squared horizontal displacements is at most $2s^2$. The vertical contribution obeys the same bound, and the square attains the sum. |
| V:195 | Under the conventional positive-semiaxis interpretation, the middle length $a$ is the maximum radius. Any plane direction contains a line perpendicular to the long axis, on which a chord has length at most $2a$. Rotate a central plane about the middle axis until its other radius equals $a$. The question states the ordering without explicit positivity. |
| O:1975_A4 and V:230 | With $u=m$ or $u=d$ odd, $\theta^u=-1$. Thus $(1-\theta)\sum_{j=0}^{(u-1)/2}\theta^{2j}=(1+\theta)/(1+\theta)=1$. The historical answer gives the same series with an implicit upper index. The change makes its endpoint explicit. Multiple integer polynomials can represent the same value, so a single normalized string can still miss valid answers. |
| V:260 | An alternating numeral with $k$ ones in base $b=64$ equals $(b^{2k}-1)/(b^2-1)$. The value is 1 for $k=1$. Even $k$ gives a multiple of $b^2+1=17\cdot241$. Odd $k\ge3$ gives the product $(b^k-1)/(b-1)$ times $(b^k+1)/(b+1)$, both integers greater than 1. The count is 0. |
| V:275 | The right intersection $x=t$ satisfies $v=63t-28t^3$. Equality of the two areas gives $vt=\int_0^t(63x-28x^3)\,dx$, so $t^2=3/2$ and $v=21\sqrt6/2$. |
| V:300 | At height $s$ the radius of the cone is $284(1-s/28)$. Equating this to the half-diagonal $s/\sqrt2$ gives $s=284\cdot28/(284+28/\sqrt2)$. The proposed key agrees algebraically. Its solution text also contains an unmatched parenthesis. |
| V:310 | Affine side fractions satisfy the cyclic equations $u=1/(1+v)$, $v=1/(1+w)$, $w=1/(1+u)$ by the midpoint conditions. This decreasing map iterated three times has a unique positive fixed point $u=v=w=(\sqrt5-1)/2$. Subtracting three triangles of area $15u/2$ from 15 gives $(105-45\sqrt5)/4$. The old key was negative. |
| V:385 | The ordered solutions are closed under exchanging the two integers, so both coordinate sums agree. The sums are positive because $(1009,2018)$ is a solution. The ratio is 1. The short-answer grader does not check the enumerated pairs. |

These checks support the draft values on the named items. There are ten changed normalized strings, including two representations of a finite series. A changed string alone does not establish that a mathematical answer was wrong.

## Disputed labels and pairing

- **1976 A3/A4.** V:240–244 ask about prime powers and the same summed ordered quadruple as 1976 A3. The frozen ID maps them to A4, which concerns a cubic polynomial. Seven archived runs include A3. The eight 200-output runs contain only A4. Replacing the item silently would treat an unavailable response as a wrong answer. The corrected-family diagnostic uses 99 or 100 available original IDs and reports which one is missing.
- **2021 B6.** For the rewritten question the sharp constant is $1/4$. The case $n=0$ forces $C\le E|U-1/2|=1/4$ for uniform $U$. The median-of-three map on cumulative probabilities, $g(u)=3u^2-2u^3$, fixes $1/2$ and has derivative at most $3/2$. Its inverse therefore expands distance from $1/2$ by at least $2/3$. Integrating the quantiles gives $\mu_n\ge(2/3)\mu_{n-1}$. Here $2/3$ is a step factor. The frozen question asks about a single expectation at a fixed depth. Applying the revised constant to its responses would change the target.
- **2023 A6.** The rewritten upper limit is $n$. Bob can force even parity for even game size by pairing adjacent labels. For odd size he can force odd parity by induction. If Alice starts with 1 or 2 he takes its partner and reduces the size by two. Otherwise she chooses $k>2$, Bob chooses 2, and he matches successive odd fixed choices with even fixed choices before $k$. When $k$ falls on the next even move, Bob chooses 1 and reduces to the remaining odd-length game. If Alice deviates earlier or encounters an unavailable odd label, Bob preempts the next odd label whenever available and otherwise avoids his own. This preserves odd parity. Every $q$ contributes, so the sum is $n(n+1)/2$. The original lacks a finite upper limit.
- **V:445.** Interpreting $a,c,e$ as coordinates gives the proposed answer 3. In a centered regular tetrahedron the four vectors sum to zero and their pairwise dot products are $-D/3$, necessarily integers. Vertices $(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)$ attain $D=3$. The draft's proof claims cube side $\sqrt{D/3}$, yet this witness has side 2. The correct side is $2\sqrt{D/3}$. Keep the value and repair the reasoning.
- **V:050–054.** The identically zero continuous function satisfies the functional equation. At $x=0$ the displayed power becomes $0^0$. Specify the zero-function exception before accepting that key.

## Other evidence and open issues

The [calculation script](key_checks.py) checks 74 chosen entries against independent arithmetic, recurrences, direct enumerations or formulas conditional on their mathematical derivations. This is purposive coverage. The tests do not estimate a population defect rate. Additional examples include all five square side lengths, each base in the alternating-digit family, Gregorian calendar frequencies, and the grasshopper jumps. The grasshopper lower bound follows because a jump adds at most seven to the coordinate sum and changes its parity. The script constructs a path attaining the smallest admissible even bound for both revised targets.

Several other items need attention before accepting the draft. In O:1938_13, the distance is $h\max(1-m,0)$, including intersection, while the box covers only the exterior case. O:1939_11 gives vertex $(16/25,22/25)$ in the solution, which fails its own axis equation $2x-y=6/5$. Its derived vertex is $(16/25,2/25)$. O:2007_B3's final Fibonacci expression agrees with exact integer recurrence through 2007 iterations. The derivation uses a minus sign where odd-index Binet requires a plus sign. O:1962_11 asks for bounds without identifying a unique pair of them. A grader cannot infer a unique sum from those instructions.

## Review of the remaining proposed key changes

The following checks, together with the open items above, cover the 56 normalized key changes outside the calculation script. They evaluate the wording in the draft. Any of these items that changed wording are ineligible for key substitution on the archived answer.

| Original IDs | Check on the proposed answer |
|---|---|
| 1938_3, 1938_9 | At zero the velocity is $(-1,1)$ and squared speed starts $2-6t^2+O(t^3)$. For the second problem $(1/y)''=0$ where $y\ne0$. Thus $y=1/(1-C(x-1))$, whose pole gives the draft endpoints. |
| 1938_13, 1939_11, 1962_11 | See the missing distance case, inconsistent vertex and unspecified choice of bounds above. The parabola and axis in the revised box do have the required tangencies and symmetry. |
| 1941_9 | The first limit integrates $1/\sqrt{1+x^2}$ from 0 to 1. The second is squeezed between $1/\sqrt{1+1/n}$ and 1. The third exceeds or equals $n/\sqrt2$. |
| 1942_4 | Orthogonality gives $xy'=3x+2y$. Generic trajectories are $y+3x=kx^2$ with slopes $-3$ at zero. The original tangent has slope $-1$, giving $\tan\theta=1/2$. The exceptional vertical trajectory described in the solution is missing from the box. |
| 1947_8 | The integral of $M$ times distance to the right endpoint over all $n$ equal intervals is $M/(2n)$, attained by $f(x)=Mx$. |
| 1948_10 | Two derivatives give $\lambda f''=-f$ and the endpoints require $f(0)=f'(1)=0$. This gives the half-odd multiples of $\pi$ used for the sine functions and reciprocal-square eigenvalues. |
| 1953_10, 1954_14 | Set $u=y+z$ to get $u'=u^{n+1}$ and $u(0)=1$, giving $(1-nx)^{-1/n}$ on the positive branch. Reindex the second sum by $j=n-s$. Each term tends to $e^{a-j}$ and is bounded by that summable quantity. |
| 1956_4, 1960_8 | Each real factor $D-r$ allows one application of Rolle's theorem to $e^{-rx}f$. Taking $P(z)=z^n$ and a polynomial with $n+1$ simple roots shows one remaining zero is sharp for the universal bound. In 1960 the pairs $(2,4)$ and $(4,2)$ and their negatives cancel, giving $(0,0)$. |
| 1969_A3, 1970_A6 | Divide the angle sum by $\pi$ to count triangles. For the minimum of three independent uniforms integrate $\prod_{i=1}^3(1-x/L_i)$ from zero to $L_1$, the shortest upper limit. This yields the three terms in the revised box. |
| 1970_B1, 1971_A3 | The log limit is $\int_0^2 \log(1+x^2)\,dx=2\log5-4+2\arctan2$. Exponentiating gives the revised value. The triangle identity $abc=4R\Delta$ and minimum lattice area $1/2$ give sharp constant 2. |
| 1971_B5 | The complex solution has coefficients $2z(0)/5,3z(0)/5$ at frequencies $3,-2$. The two rolling radii sum to the fixed radius $\lvert z(0)\rvert$, giving total $2\lvert z(0)\rvert$. |
| 1974_A3, 1974_A6, 1974_B6 | Reduce the two square decompositions modulo 8, using $(2x+y)^2+4y^2$ in part (b). For the factorial criterion the $k$th forward difference is $k!$ and the falling factorial attains the bound. Six factors of 5 first occur at $25!$. For the binomial sums the roots-of-unity filter gives $(2^n+2\cos(\pi(n-2i)/3))/3$. |
| 1975_A4, 1989_B3, 1992_A4 | See the finite series above. Integration by parts in the moment recurrence gives $n\mu_{n-1}=3(1-2^{-n})\mu_n$. A smooth difference from $1/(1+x^2)$ vanishes along $1/n$ approaching zero, so all its derivatives at zero vanish by repeated Rolle's theorem and continuity. Odd derivatives are zero. |
| 1995_B3, 1996_A1 | The one-digit sum is 45. For two-by-two determinants the difference in totals is $45^2(100-90)=20250$. Swapping the last two rows cancels larger determinants. The rectangle area is $(1+t)/(1+t^2)$ for side ratio $t\le1$, maximized at $\sqrt2-1$. |
| 2012_A5 | A full orbit forces the affine matrix in homogeneous coordinates to have order $p^n$. Its unipotent blocks have dimension at most $n+1$, giving order at most $p^{\lceil\log_p(n+1)\rceil}$. This excludes $n>1$ except $(2,2)$, where $(x,y)\mapsto(x+1,y+x)$ works. The four smallest sums are 3, 4, 4 and 6. |
| 2022_A1 | At tangencies $t_1t_2=1$ and $t_1+t_2=2/a$. Adding the two intercepts gives $\ln(4/a^2)-2$. |

| Variation IDs | Check on the proposed answer |
|---|---|
| 006, 009 | For the parabola $y^2=2kx$ parameterized by $(ku^2/2,ku)$, a normal chord has squared length $4k^2(1+u^2)^3/u^4$. The minimum occurs at $u^2=2$, giving $3\sqrt3\,\lvert k\rvert$ with the appropriate parameter. |
| 020, 024 | Integrating half the signed area element for $2r e^{it}+r e^{-2it}$ over one period gives $2\pi r^2$. |
| 050, 052–054 | See the zero-function case above. For the nonzero branch the log of $f(\sqrt x)$ is additive on nonnegative arguments and continuous. |
| 066, 134 | Subtracting the two spherical caps of height $2Aq/(A+q)$ from the tangent frustum gives $4\pi A^2q^2/(3(A+q))$. For the ordering problem, reverse a valid ordering. Each removal chooses an interval endpoint, giving $2^{b-1}$ choices. |
| 200–204, 218 | Use the survival integral for 1970 A6 with renamed lengths. For the particle, concave velocity lies above its chord, giving $a_0\ge t_0u_0/2$, with equality under constant acceleration for positive final velocity. |
| 230–234 | The same finite series argument as 1975 A4 with the corresponding odd parameter. |
| 335–337, 339 | The upper-bound variable replacement makes the middle index well-defined. The draft's uniqueness argument for the winning move still needs independent game-theoretic verification. |
| 350–352 | With zero mean on $[1,B]$ the maximizing function takes $+1$ on the first half and $-1$ on the second because the weight is decreasing. The resulting integral is $\log((B+1)^2/(4B))$. |

The available draft [describes](https://github.com/brando90/putnam-axiom/blob/89dacaf89da1a234b508ab2ffa5ba519979d6598/data/Putnam-AXIOM_Variations_v4_1_corrected/README.md) provisional reviewer decisions. Its changelogs track actual changes. They cannot reconstruct every reviewer's raw flags, nor establish human sign-off. The full release remains an open adjudication task.
