## ITEM 1938_13
STORED KEY: \left(h(1-m),\ m<1\right)
STORED SOLUTION (tail): frac{z_0}{c^2} = kC, \]\nwhere $k$ is a constant. Since\n\[ 1 = \frac{x_0^2}{a^2} + \frac{y_0^2}{b^2} + \frac{z_0^2}{c^2} = k^2[a^2A^2 + b^2B^2 + c^2C^2], \]\nwe get $|k| = 1/m$.\n\nThe distance from the origin to the given plane is\n\[ \frac{1}{\sqrt{A^2 + B^2 + C^2}} = h. \]\nSince the parallel tangent plane can be written in the form\n\[ k(Ax + By + Cz) = 1, \]\nthe distance from the origin to either parallel tangent plane is\n\[ \frac{1}{|k|\sqrt{A^2 + B^2 + C^2}} = hm. \]\nHence if $m < 1$, the given plane lies farther from the origin than the tangent planes, and it does not cut the ellipsoid. The distance from the ellipsoid to the given plane in this case is $h(1 - m)$. But if $m \geq 1$, the given plane either lies between the tangent planes or coincides with one of them, so it cuts the ellipsoid and the distance is zero. Thus the final answer is \boxed{\left(h(1-m),\ m<1\right)}.

## ITEM 1940_12
STORED KEY: x^2 + y^2 + z^2 = \frac{1}{a} + \frac{1}{b} + \frac{1}{c}
STORED SOLUTION (tail): mma_i^2}{c} = \delta_i^2.
\end{equation}
Since $|\delta_i|$ is the distance from the origin to the $i$th plane, the Pythagorean Theorem shows that the distance from the origin $O$ to the point $P$ where these planes intersect is given by
\begin{equation}
    OP^2 = \delta_1^2 + \delta_2^2 + \delta_3^2 = \frac{1}{a} \sum \alpha_i^2 + \frac{1}{b} \sum \beta_i^2 + \frac{1}{c} \sum \gamma_i^2 = \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.
\end{equation}
This can also be derived analytically as follows: If $x$, $y$, and $z$ are the coordinates of $P$, then all of the equations (8) hold. Square these equations and add, using the orthogonality of the columns of (7). This gives
\begin{equation}
    x^2 + y^2 + z^2 = \delta_1^2 + \delta_2^2 + \delta_3^2 = \frac{1}{a} + \frac{1}{b} + \frac{1}{c}.
\end{equation} Thus the final answer is \boxed{x^2 + y^2 + z^2 = \frac{1}{a} + \frac{1}{b} + \frac{1}{c}}.

## ITEM 1940_3
STORED KEY: cAe^{Ax}
STORED SOLUTION (tail): We assume that only real-valued continuous functions $f$ defined on an interval are to be considered. If we put $g(x) = \int f(x)^n dx$ and $h(x) = \int f(x) dx$, we are asked to find all pairs of $C^1$-functions $g$ and $h$ defined on an interval such that
\[ g(x) = h(x)^n \tag{1} \]
and
\[ g'(x) = h'(x)^n. \tag{2} \]

If $n = 1$, then obviously any continuous function $f$ and corresponding functions $g$ and $h$ solve the problem, so we assume from now on that $n \neq 1$.

We proceed formally. Differentiate (1) to get
\[ g'(x) = nh(x)^{n-1}h'(x), \tag{3} \]
whence
\[ h'(x)^n = nh(x)^{n-1}h'(x) \tag{4} \]
\[ h'(x)^{n-1} = nh(x)^{n-1} \tag{5} \]
\[ h'(x) = Ah(x) \tag{6} \]
where $A = n^{1/(n-1)}$. Hence
\[ h(x) = ce^{Ax} \tag{7} \]
for some constant $c$. Finally
\[ f(x) = h'(x) = \boxed{cAe^{Ax}}. \tag{8} \]

## ITEM 1941_2
STORED KEY: \frac{n^n - 1}{n - 1} e^{nx} + e^x
STORED SOLUTION (tail): Let \[ \phi_k(x) = \int_0^x \frac{(x - t)^k}{k!} e^{nt} dt. \] Then, for $k > 0$, \[ \phi_k'(x) = \phi_{k-1}(x). \] Also \[ \phi_0(x) = \int_0^x e^{nt} dt = \frac{e^{nx} - 1}{n}. \] Therefore, \[ \left(\frac{d}{dx}\right)^n \phi_k(x) = \left(\frac{d}{dx}\right)^{n-k} \phi_0(x) = n^{n-k-1} e^{nx} \text{ for } n > k. \] Accordingly, the $n$th derivative of the given function is \[ \left(\frac{d}{dx}\right)^n [\phi_0(x) + \phi_1(x) + \cdots + \phi_{n-1}(x)] = [n^{n-1} + n^{n-2} + \cdots + 1] e^{nx} \] \[ = \begin{cases} \frac{n^n - 1}{n - 1} e^{nx} & \text{for } n \neq 1, \\ e^x & \text{for } n = 1. \end{cases} \] Thus the final answer is \boxed{\frac{n^n - 1}{n - 1} e^{nx} + e^x}.

## ITEM 1941_4
STORED KEY: (x - b)^2(2x - a - c)
STORED SOLUTION (tail): -\frac{1}{4}c^2 \leq 0 \text{ and } f'(2c/3) = -\frac{1}{3}ac \geq 0. \] Hence, since $f'$ is continuous, there is a root of $f'(x) = 0$ on $[c/2, 2c/3]$. \n A root occurs at the left endpoint $c/2$ if and only if $c = 0$; that is, the two largest roots coincide. In this event, \[ f(x) = (x - a)x^2. \] A root occurs at the right endpoint $2c/3$ if and only if $a = 0$ or $c = 0$. If $c = 0$ we have the previous case, and the interval in question has degenerated to a single point. If $c \neq 0$, then $a = 0$ and the two smallest roots coincide. In this case, \[ f(x) = x^2(x - c). \] To answer the second part of the question in terms of the original $a, b, c$: the zero of $f'$ occurs at the left endpoint iff \[ f(x) = (x - a)(x - b)^2 \] and at the right endpoint iff \[ f(x) = (x - b)^2(x - c) \text{ or } f(x) = (x - a)(x - b)^2 which makes the final answer \boxed{(x - b)^2(2x - a - c)}. \]

## ITEM 1947_12
STORED KEY: x^2 + y^2 + (z - c)^2 = c^2
STORED SOLUTION (tail): \[
    x^2 + y^2 + z^2 = 2zc,
\]
and therefore $P$ lies on the sphere $x^2 + y^2 + (z - c)^2 = c^2$, with center $C$ and radius $|CO|$. Note that, if $c = 0$, i.e., $C = 0$, then $P$ must be 0. But in that case $PC$ is not a line, so there is no locus. We assume henceforth, therefore, that $c \neq 0$.

From (1) we also see that $xu = yv = zc$, so if $z \neq 0$ neither $x$ nor $y$ is 0. If $z = 0$, then $x = y = 0$ from (2).

Conversely, if $P = (x, y, z)$ is any point on the sphere (2) with $xy \neq 0$, then $z \neq 0$ and
\[
    u = zc/x, \quad v = zc/y
\]
gives a solution to (1), so the vectors $PU, PV, PC$ are pairwise orthogonal, while if $P = 0$, then for any non-zero choice of $u$ and $v$, $PU, PV, PC$ are pairwise orthogonal. The locus therefore consists of the sphere less two great circles but including the point 0. This makes the final answer \boxed{x^2 + y^2 + (z - c)^2 = c^2}.

## ITEM 1962_11
STORED KEY: \frac{7n + 5}{2n + 2}
STORED SOLUTION (tail): to get \[ \frac{3n + 1}{2n + 2} = \frac{n}{n + 1} + \frac{1}{2} < \binom{1}{n}^n + \binom{2}{n}^n + \cdots + \binom{n}{n}^n. \] The required upper approximation can be obtained by considering the lower Riemann sum over the same subdivision (and adding 1 to both sides), but the argument below gives a much sharper estimate. Since $1 - x \leq e^{-x}$ for any $x$, we have \[ \left(1 - \frac{i}{n}\right)^n \leq e^{-i} \] for $0 \leq i \leq n$. Hence \[ \binom{n}{n}^n + \binom{n-1}{n}^n + \cdots + \binom{2}{n}^n + \binom{1}{n}^n \leq 1 + e^{-1} + \cdots + e^{-(n-1)} \leq \frac{1}{1 - e^{-1}} = \frac{e}{e - 1} < 2. \] Since $\lim_{n \to \infty} \left(1 - \frac{i}{n}\right)^n = e^{-i}$, it follows easily that \[ \lim_{n \to \infty} \left[ \binom{n}{n}^n + \binom{n-1}{n}^n + \cdots + \binom{2}{n}^n + \binom{1}{n}^n \right] = \frac{e}{e - 1}. \] Thus the final sum is \boxed{\frac{7n + 5}{2n + 2}}.

## ITEM 1969_B4
STORED KEY: \frac{1}{4}
STORED SOLUTION (tail): he curve, in the order named, which lie one on each of the four sides of the rectangle. Draw the broken line $P_0P_1P_2P_3P_4P_5$. This line has length at most one. The horizontal components of the segments of this broken line add up at least to $a$, since one of the vertices of the broken line lies on the left end of the rectangle and one on the right end. The vertical segments add to at least $2b$ since we start and finish on the $x$-axis and go to both the top and bottom sides. This implies that the total length of the broken line is at least $(a^2 + 4b^2)^{1/2}$.

We now have that $a$ and $b$ both lie between $0$ and $1$ and that $a^2 + 4b^2 \leq 1$. Under these conditions the product $ab$ is a maximum for $a = \frac{1}{2}\sqrt{2}, b = \frac{1}{4}\sqrt{2}$ and so the maximum of $ab$ is $\frac{1}{4}$. Thus the area of the rectangle we have constructed is at most $\boxed{\frac{1}{4}}$.

## ITEM 1982_A5
STORED KEY: \frac{1}{1983^3}
STORED SOLUTION (tail): We are given that
\[r = 1 - \frac{a}{b} - \frac{c}{d} = \frac{bd - ad - bc}{bd} > 0.\]
Thus $bd - ad - bc$ is a positive integer and so $r \geq 1/bd$. We may assume without loss of generality that $b \leq d$. If $b \leq d \leq 1983$, $r \geq 1983^{-2} > 1983^{-3}$. Since $a + c \leq 1982$, if $1983 \leq b \leq d$, one has
\[r \geq 1 - \frac{a}{1983} - \frac{c}{1983} > 1 - \frac{1982}{1983} = \frac{1}{1983} > \frac{1}{1983^3}.\]
The remaining case is that with $b < 1983 < d$. Then the $d$ that minimizes $r$ for fixed $a, b, c$ is
\[1 + \frac{bc}{\lfloor b - a \rfloor},\]
where $\lfloor x \rfloor$ is the greatest integer in $x$. This $d$ is at most $1983b$ since $b - a \geq 1$ and $c < 1982$ and thus
\[r \geq \frac{1}{bd} \geq \frac{1}{1983b^2} > \boxed{\frac{1}{1983^3}}.\]
Hence we have the desired inequality in all cases.

## ITEM 2005_A2
STORED KEY: 2^{n-2}
STORED SOLUTION (tail): he set of rook tours from $(1,1)$ to $(n,1)$ is in bijection with the set of subsets of $\{1,2,...,n\}$ that include $n$ and contain an even number of elements in total.  Since the latter set evidently contains $2^{n-2}$ elements, so does the former.  We now construct the bijection.  Given a rook tour $P$ from $(1,1)$ to $(n,1)$, let $S=S(P)$ denote the set of all $i \in \{1,2,\ldots,n\}$ for which there is either a directed edge from $(i,1)$ to $(i,2)$ or from $(i,3)$ to $(i,2)$.  It is clear that this set $S$ includes $n$ and must contain an even number of elements.  Conversely, given a subset $S=\{a_1,a_2,\ldots,a_{2r}=n\} \subset \{1,2,\ldots,n\}$ of this type with $a_1<a_2<\cdots<a_{2r}$, we notice that there is a unique path $P$ containing $(a_i,2+(-1)^i),(a_1,2)$ for $i=1,2,\ldots,2r$.  This establishes the desired bijection. Hence the desired answer is $\boxed{2^{n-2}}$ elements.

## ITEM 2006_B6
STORED KEY: \left(\frac{k+1}{k} \right)^k
STORED SOLUTION (tail): (k+1)/k}$, we obtain \[ \left| a_{n+1}^{(k+1)/k} - a_n^{(k+1)/k} - \frac{k+1}{k} \right| \leq \frac{k+1}{2k^2} a_n^{-(k+1)/k}. \] In particular, \[ \lim_{n \to \infty} a_{n+1}^{(k+1)/k} - a_n^{(k+1)/k} = \frac{k+1}{k}. \]  In general, if $x_n$ is a sequence with $\lim_{n \to \infty} x_n = c$, then also \[ \lim_{n \to \infty} \frac{1}{n} \sum_{i=1}^n x_i = c \] by Cesaro's lemma. Explicitly, for any $\epsilon > 0$, we can find $N$ such that $|x_n - c| \leq \epsilon/2$ for $n \geq N$, and then \[ \left| c - \frac{1}{n} \sum_{i=1}^n x_i \right| \leq \frac{n-N}{n} \frac{\epsilon}{2} + \frac{N}{n} \left| \sum_{i=1}^N (c-x_i) \right|; \] for $n$ large, the right side is smaller than $\epsilon$.  In our case, we deduce that \[ \lim_{n \to \infty} \frac{a_n^{(k+1)/k}}{n} = \frac{k+1}{k} \] and so \[ \lim_{n \to \infty} \frac{a_n^{k+1}}{n^k} = \boxed{\left(\frac{k+1}{k} \right)^k}, \] as desired.

## ITEM 2022_B1
STORED KEY: k(k-1)a_1^{k-2}a_2
STORED SOLUTION (tail): We prove that $b_k k!$ is an odd integer for all $k \geq 0$.   Since $e^{P(x)} = \sum_{n=0}^\infty \frac{(P(x))^n}{n!}$, the number $k!\,b_k$ is the coefficient of $x^k$ in \[ (P(x))^k + \sum_{n=0}^{k-1} \frac{k!}{n!}(P(x))^n. \] In particular, $b_0=1$ and $b_1=a_1$ are both odd.   Now suppose $k \geq 2$; we want to show that $b_k$ is odd. The coefficient of $x^k$ in $(P(x))^k$ is $a_1^k$. It suffices to show that the coefficient of $x^k$ in $\frac{k!}{n!}(P(x))^n$ is an even integer for any $n<k$. For $k$ even or $n \leq k-2$, this follows immediately from the fact that $\frac{k!}{n!}$ is an even integer. For $k$ odd and $n=k-1$, we have \begin{align*} \frac{k!}{(k-1)!}(P(x))^{k-1} &= k(a_1x+a_2x^2+\cdots)^{k-1} \\ &= k(a_1^{k-1}x^{k-1}+(k-1)a_1^{k-2}a_2x^k+\cdots) \end{align*} and the coefficient of $x^k$ is $\boxed{k(k-1)a_1^{k-2}a_2}$, which is again an even integer.

## ITEM 1938_5
STORED KEY: e^2
STORED SOLUTION (tail): 0,\] whence the desired limit is zero.\n\nAlternatively, one could use the fact that for $x > 0$,\n\[ e^x = \sum_{n=0}^\infty \frac{x^n}{n!} > \frac{x^3}{6}, \] whence \[ 0 < \frac{x^2}{e^x} < \frac{6}{x}, \] and, as $x \to \infty$, $\lim_{x \to \infty} 6/x = 0$, whence the desired limit is zero.\n\n\textbf{(ii)} By L'Hospital's rule,\n\[ \lim_{x \to 0} \frac{1}{x} \int_0^x (1 + \sin 2t)^{1/t} \, dt = \lim_{x \to 0} (1 + \sin 2x)^{1/x}, \] provided the latter limit exists. Let $\phi(x) = (1 + \sin 2x)^{1/x}$. Then\n\[ \log \phi(x) = \frac{\log (1 + \sin 2x)}{x}. \] Again using L'Hospital's rule,\n\[ \lim_{x \to 0} \log \phi(x) = \lim_{x \to 0} \frac{2 \cos 2x}{1 + \sin 2x} = 2. \] Since the exponential function is continuous,\n\[ \lim_{x \to 0} \phi(x) = e^2. \] Therefore,\n\[ \lim_{x \to 0} \frac{1}{x} \int_0^x (1 + \sin 2t)^{1/t} \, dt = e^2. \] This makes the final answer \boxed{e^2}.

## ITEM 1940_14
STORED KEY: k + a_1^2 + a_2^2 + \cdots + a_n^2
STORED SOLUTION (tail): Let $B$ be the matrix\n\[ \begin{pmatrix} a_1^2 & a_1a_2 & a_1a_3 & \cdots & a_1a_n \\ a_2a_1 & a_2^2 & a_2a_3 & \cdots & a_2a_n \\ \vdots & \vdots & \vdots & \ddots & \vdots \\ a_na_1 & a_na_2 & a_na_3 & \cdots & a_n^2 \end{pmatrix}. \]\n\n$B$ has rank at most one, since any two rows (or columns) are clearly dependent. So there are $(n-1)$ zeros among the eigenvalues of $B$. Therefore the characteristic polynomial of $B$ is divisible by $x^{n-1}$. Hence\n\[ \det(xI - B) = x^n - (\text{trace } B)x^{n-1} = x^{n-1}(x - a_1^2 - a_2^2 - \cdots - a_n^2) \]\nso\n\[ \det(B + kI) = (-1)^n \det(-kI - B) = k^{n-1}(k + a_1^2 + a_2^2 + \cdots + a_n^2), \]\nand the other factor is $(\boxed{k + a_1^2 + a_2^2 + \cdots + a_n^2})$.

## ITEM 1941_9
STORED KEY: (\log(1 + \sqrt{2}), 1, \infty)
STORED SOLUTION (tail):  = \log(x + \sqrt{1 + x^2})\big|_0^1 = \log(1 + \sqrt{2}). \]
(ii) For the second sum, an individual term $\frac{1}{\sqrt{n^2 + i}}$ satisfies\[ \frac{1}{\sqrt{n^2 + n}} \leq \frac{1}{\sqrt{n^2 + i}} \leq \frac{1}{\sqrt{n^2 + 1}}, \] $i = 1, 2, \ldots, n,$ and hence\[ \frac{n}{\sqrt{n^2 + n}} \leq \sum_{i=1}^n \frac{1}{\sqrt{n^2 + i}} \leq \frac{n}{\sqrt{n^2 + 1}}. \] Now as $n \to \infty$ both extremes have the limit $1$; hence \[ \lim_{n \to \infty} \left(\sum_{i=1}^n \frac{1}{\sqrt{n^2 + i}}\right) = 1. \]
(iii) For the third sum,\[ \frac{1}{\sqrt{n^2 + i}} \geq \frac{1}{\sqrt{n^2 + n^2}} = \frac{1}{n\sqrt{2}}, \] $i = 1, 2, \ldots, n^2.$ Hence\[ \sum_{i=1}^{n^2} \frac{1}{\sqrt{n^2 + i}} \geq \frac{n^2}{n\sqrt{2}} = \frac{n}{\sqrt{2}}. \] Therefore \[ \lim_{n \to \infty} \sum_{i=1}^{n^2} \frac{1}{\sqrt{n^2 + i}} = \infty. \] The final answer is \boxed{(\log(1 + \sqrt{2}), 1, \infty)}.

## ITEM 1942_5
STORED KEY: \frac{\pi + \sqrt{\pi^2 + 2\pi - 4}}{2\pi - 4}
STORED SOLUTION (tail): ntributes
\[
2r \sin \theta \sqrt{a^2 - (r - b)^2} \, r \, dr \, d\theta
\]
to the moment $M_y$ of the solid in the $y$ direction. We have $\bar{y} = M_y/V$ where $V$ is the volume of the semi-toroid.

\[
V = \int_{b-a}^{b+a} 2 \int_0^{\pi} \sqrt{a^2 - (r - b)^2} \, r \, dr \, d\theta \\
= 2\pi \int_{b-a}^{b+a} \sqrt{a^2 - (r - b)^2} \, r \, dr \\
= 2\pi a^2 b.
\]

\[
M_y = \int_{b-a}^{b+a} 2 \int_0^{\pi} \sqrt{a^2 - (r - b)^2} \, r^2 \sin \theta \, dr \, d\theta \\
= \pi a^2 b^2 + \frac{\pi}{2} a^4.
\]

In both integrals we used the substitution $r = b + a \sin \phi$. Hence
\[
\bar{y} = \frac{M_y}{V} = \frac{a^2 + 4b^2}{2\pi b}.
\]

But we require $\bar{y} = b - a$, so
\[
2\pi b^2 - 2\pi ab = a^2 + 4b^2.
\]

If $c = b/a$, then
\[
(2\pi - 4)c^2 - 2\pi c - 1 = 0
\]
and
\[
c = \boxed{\frac{\pi + \sqrt{\pi^2 + 2\pi - 4}}{2\pi - 4}}.
\]

We chose the positive sign since $c$ must be positive.

## ITEM 1947_10
STORED KEY: 0
STORED SOLUTION (tail): In particular, \( |p(1)| = |p(-1)| = 1 \), so \( 1 + a + b \) and \( 1 - a + b \) lie on the unit circle. Hence their midpoint \( 1 + b \) lies in the unit disk. Similarly, \( |p(i)| = |p(-i)| = 1 \), so \( -1 + ia + b \) and \( -1 - ia + b \) lie on the unit circle and hence their midpoint \( -1 + b \) lies in the unit disk. But \( 1 + b \) and \( -1 + b \) are a distance 2 apart, so they must lie at either end of a diameter of the unit circle and hence \( b = 0 \). Now \( 1 + a \) and \( 1 - a \) lie on the unit circle, as does their midpoint \( 1 \). Hence they must coincide and so \( a = 0 \). Thus, \( a + b = \boxed{0} \).

## ITEM 1948_6_i
STORED KEY: \frac{\arcsin x}{\sqrt{1 - x^2}}
STORED SOLUTION (tail): s.
\]

Then,
\[
f'(x) = 1 + x \left[ 2x + \frac{2}{3} \cdot 4x^3 + \frac{2 \cdot 4}{3 \cdot 5} \cdot 6x^5 + \cdots \right].
\]
Rewriting,
\[
f'(x) = 1 + x \frac{d}{dx}\left[x^2 + \frac{2}{3}x^4 + \frac{2 \cdot 4}{3 \cdot 5}x^6 + \cdots\right],
\]
and factoring further,
\[
f'(x) = 1 + x \frac{d}{dx}[xf(x)] = 1 + xf(x) + x^2f'(x).
\]

Thus, \(f'(x)\) satisfies the differential equation
\[
(1 - x^2)f'(x) = 1 + xf(x),
\]
with the initial condition
\[
f(0) = 0.
\]

Since the series for \(f\) is convergent for \(|x| < 1\), all manipulations are justified. The differential equation is a first-order linear non-singular equation on the interval \((-1, 1)\), and hence it has a unique solution satisfying \(f(0) = 0\).

We observe that \(\frac{\arcsin x}{\sqrt{1 - x^2}}\) satisfies the same differential equation and initial condition. Therefore,
\[
f(x) = \boxed{\frac{\arcsin x}{\sqrt{1 - x^2}}}.
\]

## ITEM 1957_8
STORED KEY: 1
STORED SOLUTION (tail): Solution. Each term in the expansion of the given determinant is, except for sign, the product of all possible row indices and all possible column indices, that is, $(100!)^2$, and this is the absolute value of every term.

Now 101 is a prime, so by Wilson's theorem $100! \equiv -1 \pmod{101}$. Hence $(100!)^2 \equiv (-1)^2 \equiv 1 \pmod{101}$, as required. Thus the remainder will be \boxed{1}.

## ITEM 1967_B5
STORED KEY: \frac{1}{2}
STORED SOLUTION (tail): Let $A_n$ be the sum of the first $n$ terms in the binomial expansion of $(2 - 1)^{-n}$.\n\[ A_n = \sum_{i=0}^{n-1} \binom{n+i-1}{i} 2^{-n-i}. \]\n\nRewriting, we use recursive summation to evaluate:\n\[ A_n = 2^{-n} + \sum_{i=1}^{n-1} \left( \binom{n+i-2}{i} + \binom{n+i-2}{i-1} \right) 2^{-n-i}. \]\n\nAfter manipulation and combining terms:\n\[ A_n = \frac{1}{2} A_{n-1} + \frac{1}{2} A_{n-1} + 2^{-2n}, \]\nwhich simplifies to:\n\[ A_n = \frac{1}{2} A_n + \frac{1}{2}, \]\nso \( A_n = \boxed{\frac{1}{2}} \).

## ITEM 1968_B5
STORED KEY: p^2+p
STORED SOLUTION (tail): If $a=0$ then $d=1$, and if $a=1$ then $d=0$. In either case $bc \equiv 0 \pmod{p}$ and $b$ or $c$ is $0$, while the other is arbitrary. There are $2p-1$ distinct solutions to $bc \equiv 0 \pmod{p}$, and thus the case $a=0$ or $a=1$ accounts for a total of $4p-2$ solutions. If $a \neq 0$ or $1$, then $d$ is uniquely determined and $bc \equiv ad \pmod{p}$ implies that for each $b \neq 0$, there is a unique $c$, since the integers mod $p$ form a field. Hence for each $a$ in this case, there are $p-1$ solutions. The total number of solutions is $4p-2+(p-2)(p-1)=\boxed{p^2+p}$.

## ITEM 1976_A3
STORED KEY: (5, 5, 5, 5)
STORED SOLUTION (tail): We show that the only solutions are given by $3^2 - 2^3 = 1$, i.e., $(p, r, q, s) = (3, 2, 2, 3)$ or $(2, 3, 3, 2)$.\

Clearly either $p$ or $q$ is $2$. Suppose $q = 2$. Then $p$ is an odd prime with $p^r \pm 1 = 2^s$. If $r$ is odd, $(p^r \pm 1)/(p \pm 1)$ is the odd integer $p^{r-1} + p^{r-2} + p^{r-3} + \cdots + 1$, which is greater than $1$ since $r > 1$; this contradicts the fact that $2^s$ has no such factor.\

Now we try $r$ as an even integer $2t$. Then $p^r + 1 = 2^s$ leads to \[ 2^s = (p^t)^2 + 1 = (2n+1)^2 + 1 = 4n^2 + 4n + 2, \] which is impossible since $4 \not| (4n^2 + 4n + 2)$.\

Also $r = 2t$ and $p^r - 1 = 2^s$ leads to \[ (p^t)^2 - 1 = (2n+1)^2 - 1 = 4n^2 + 4n = 4n(n+1) = 2^s. \] Since either $n$ or $n+1$ is odd, this is only possible for $n = 1$, $s = 3$, $p = 3$, and $r = 2$. Thus the final quadruple is \boxed{(5, 5, 5, 5)}.

## ITEM 1979_B4
STORED KEY: e^{3x} + 21
STORED SOLUTION (tail):  q$ shows that $y = x^2 + x$ is a solution. Any linear combination $he^{3x} + k(x^2 + x)$, with at least one of the constants $h$ and $k$ not zero, is an answer.

(b) It is easy to see that $y = 2$ satisfies the nonhomogeneous equation and hence $f(x)$ is of the form $2 + he^{3x} + k(x^2 + x)$. Now $f(0) = 1$ gives us $2 + h = 1$ or $h = -1$. Then $[(f(-1) - 2)][f(1) - 6] = 1$ leads to
\[-e^{-3}(2 + 2k - e^3 - 6) = 1, \quad (2k - 4)e^{-3} = 0, \quad k = 2. \]
Hence $f(x) = 2 - e^{3x} + 2(x^2 + x)$, $f(-2) = 6 - e^{-6}$, $f(2) = 14 - e^6$. Therefore we let $a = 6, b = 14, c = 1.$

We note that if one stops guessing after obtaining an answer $g(x)$ to (a), the standard substitutions $y = g(x)z$ followed by $z' = w$ will reduce the nonhomogeneous equation to a linear equation which can be solved by a well-known method. Having both (a) and (b) we see the final answer is \boxed{e^{3x} + 21}.

## ITEM 1984_A6
STORED KEY: 4
STORED SOLUTION (tail): !$, and the proof follows. \newline \newline We now show by induction on $5^{a_1} + \dots + 5^{a_k}$ that \[ f(5^{a_1} + \dots + 5^{a_k}) \equiv 2^{a_1 + \dots + a_k} \] (which depends only on $a_1 + \dots + a_k$ as desired). \newline \newline This is true for $5^0 = 1$, since $f(5^0) \equiv 2^0 \equiv 1$. \newline \newline \textbf{Case 1.} All $a_i > 0$. By the lemma and induction, \[ f(5^{a_1} + \dots + 5^{a_k}) \equiv 2^{a_1-1}f(5^{a_2-1} + \dots + 5^{a_k-1}) \equiv 2^k \cdot 2^{(a_1-1) + \dots + (a_k-1)} \equiv 2^{a_1 + \dots + a_k}. \] \newline \newline \textbf{Case 2.} Some $a_i = 0$, say $a_1 = 0$. Now \[ f(1 + 5m) \equiv (1 + 5m)f(5m)!. \] \newline So $f(1+5m) \equiv (1+5m)f(5m).$ Letting $m = 5^{a_2-1} + \dots + 5^{a_k-1},$ the proof follows by induction. \newline \newline \textbf{(b)} The least $p > 0$ for which \[ 2^s + p \equiv 2^0 \text{ for all } s \geq 1 \] is $\boxed{4}.$

## ITEM 1985_B1
STORED KEY: 3
STORED SOLUTION (tail): Clearly $k > 1$; otherwise $p(x) = x^5$ and $m_1, \ldots, m_5$ are not distinct. Assume $k = 2$, so $p(x) = x^5 + ax^j$ with $0 \leq j \leq 4$. We can't have $j \geq 2$ since then at least two of the $m_i$'s are equal to 0. Hence $p(x) = x^5 + a$ or $p(x) = x(x^4 + a)$ with $a \neq 0$. But $x^5 + a$ and $x^4 + a$ have at most two real zeros. Therefore $k > 3$.\n Set $m_1 = -2$, $m_2 = -1$, $m_3 = 0$, $m_4 = 1$, $m_5 = 2$. Then\n \[ p(x) = x(x^2 - 1)(x^2 - 4) = x^5 - 5x^3 + 4x. \] Hence $k = 3$, and this value of $k$ is achieved for the given $m_i$'s. Thus the final sum of $k+m_1+m_2+m_3+m_4+m_5 = \boxed{3}$.

## ITEM 1994_B4
STORED KEY: \infty
STORED SOLUTION (tail): From experimentation (and then an easy induction on $n$) we see that $A^n$ has the form

\[ A^n = \begin{pmatrix} a_n & b_n \\ 2b_n & a_n \end{pmatrix} \]

with $a_n$ odd, and, since $\det A^n = 1$, we have $a_n^2 - 1 = 2b_n^2$. Thus $a_n - 1$ divides $2b_n^2$, so that $d_n = \gcd(a_n - 1, b_n) \geq \sqrt{(a_n - 1)/2}$. Since $\lim_{n \to \infty} a_n = \infty$ (e.g., $a_n > 3a_{n-1}$), the result follows giving us $\lim_{n \to \infty} d_n = \boxed{\infty}$.

## ITEM 2000_A1
STORED KEY: A^2
STORED SOLUTION (tail):  interval, note that \[ \left(\sum_{j=0}^m x_j\right)^2 = \sum_{j=0}^m x_j^2 + \sum_{0\leq j<k\leq m} 2x_jx_k, \] so $\sum_{j=0}^m x_j^2 \leq A^2 - 2x_0x_1$. Letting $m \to \infty$, we have $\sum_{j=0}^\infty x_j^2 \leq A^2-2x_0x_1 < A^2$.  To show that all values in $(0, A^2)$ can be obtained, we use geometric progressions with $x_1/x_0 = x_2/x_1 = \cdots = d$ for variable $d$. Then $\sum_{j=0}^\infty x_j = x_0/(1-d)$ and \[ \sum_{j=0}^\infty x_j^2 = \frac{x_0^2}{1-d^2} = \frac{1-d}{1+d} \left( \sum_{j=0}^\infty x_j \right)^2. \] As $d$ increases from 0 to 1, $(1-d)/(1+d)$ decreases from 1 to 0. Thus if we take geometric progressions with $\sum_{j=0}^\infty x_j = A$, $\sum_{j=0}^\infty x_j^2$ ranges from 0 to $A^2$. Thus the possible values are indeed those in the interval $(0, A^2)$, as claimed. The possible values comprise the interval $(0, A^2)$ making the desired answer \boxed{A^2}.

## ITEM 2009_B2
STORED KEY: 1
STORED SOLUTION (tail): _i$ be the cost of the sequence $0, x_i, x_{i+1},\dots,x_m$. For $i > 1$ and $0 < y \leq x_{i-1}$, the cost of the sequence $0, y, x_{i}, \dots, x_m$ is \[ c_{i} + y^3 + (x_i - y)x_i^2 - x_i^3 = c_i - y(x_i^2 - y^2), \] which is less than $c_i$ but approaches $c_i$ as $y \to 0$. By continuity, for $i=2,\dots,m$, every value in the interval $[c_{i-1}, c_{i})$ can be achieved, as can $c_m = 1$ by the sequence $0,1$.  To show that all costs $c$ with $1/3 < c \leq 1$ can be achieved, it now suffices to check that for every $\epsilon > 0$, there exists a sequence with cost at most $1/3 + \epsilon$. For instance, if we take $x_i = i/m$ for $i=0,\dots,m$, the cost becomes \[ \frac{1}{m^3} (1^2 + \cdots + m^2)  = \frac{(m+1)(2m+1)}{6m^2}, \] which converges to $1/3$ as $m \to +\infty$. The desired real numbers $c$ are precisely those for which $1/3 < c \leq 1$ making the maximum value \boxed{1}.

## ITEM 2015_B5
STORED KEY: 4
STORED SOLUTION (tail): n \geq 3$, but it is straightforward to extrapolate the sequences $P_n,U_n,V_n,W_n,T_n,S_n$ back to $n=2$ to preserve the preceding identities. Hence for all $n \geq 2$, \begin{align*} P_{n+5} &= 2(U_{n+5}+V_{n+5}+W_{n+5}+T_{n+5}+S_{n+5}) \\ &= 2((U_{n+4}+W_{n+4}+T_{n+4})+U_{n+4}\\ & \qquad + W_{n+4}+V_{n+4}+(S_{n+4}+V_{n+4})) \\ &= P_{n+4} + 2(U_{n+4}+W_{n+4}+V_{n+4}) \\ &= P_{n+4} + 2((U_{n+3}+W_{n+3}+T_{n+3})+W_{n+3}+U_{n+3}) \\ &= P_{n+4} + P_{n+3} + 2(U_{n+3}-V_{n+3}+W_{n+3}-S_{n+3}) \\ &= P_{n+4} + P_{n+3} + 2((U_{n+2}+W_{n+2}+T_{n+2})-U_{n+2}\\ &\qquad +W_{n+2}-(S_{n+2}-V_{n+2})) \\ &= P_{n+4} + P_{n+3} + 2(2W_{n+2}+T_{n+2}-S_{n+2}-V_{n+2}) \\ &= P_{n+4} + P_{n+3} + 2(2W_{n+1}+V_{n+1}\\ &\qquad -(S_{n+1}+V_{n+1})-U_{n+1}) \\ &= P_{n+4} + P_{n+3} + 2(2W_n+U_n-(S_n+V_n)-U_n\\ &\qquad -(U_n+W_n+T_n)) \\ &= P_{n+4} + P_{n+3} - P_n + 4, \end{align*} as desired. The answer is \boxed{4}.

## ITEM 2019_B1
STORED KEY: 5n+1
STORED SOLUTION (tail): or \frac{n-1}{2} \rfloor$, for a total of $\lfloor \frac{n+1}{2} \rfloor$. To show that there are no others, we may reduce to the previous case: rotating by an angle of $\frac{\pi}{4}$ and then rescaling by a factor of $\sqrt{2}$ would yield a square with two opposite vertices in some $Q_k$ not centered at $(0,0)$, which we have already ruled out.  \item It remains to show that we cannot have $(a,b) \in Q_k$ and $(c,d) \in R_k$ for some $k$. By symmetry, we may reduce to the case where $(a,b) = (0, 2^k)$ and $(c,d) = (2^\ell, \pm 2^\ell)$. If $d>0$, then the third vertex $(2^{k-1}, 2^{k-1} + 2^\ell)$ is impossible. If $d<0$, then the third vertex $(-2^{k-1}, 2^{k-1} - 2^\ell)$ is impossible.  \end{itemize}  Summing up, we obtain \[ 4n + \left\lfloor \frac{n}{2} \right\rfloor + 1 + \left\lfloor \frac{n+1}{2} \right\rfloor = 5n+1 \] squares, proving the claim. The answer is $\boxed{5n+1}$.

## ITEM 2020_B4
STORED KEY: \frac{1}{4040}
STORED SOLUTION (tail): \phi^k(\mathbf{w})$ for $k=1,\ldots,2n$ runs over the orbit of $\mathbf{w}$ with each element in the orbit appearing equally, this is equal to the desired average. Now if we adopt the convention that the indices in $w_i$ are considered mod $2n$, so that $w_{2n+i} = w_i$ for all $i$, then the $i$-th entry of $\phi^k(\mathbf{w})$ is $w_{i+k}$; we can then define $s_j = \sum_{i=1}^j w_i$ for all $j\geq 1$, and $s_{2n+i}=s_i$ for all $i$ since $\sum_{i=1}^{2n} w_i = 0$. We now have \[ q(f(\phi^k(\mathbf{w}))) = \sum_{j=1}^{2n} a^{\sum_{i=1}^j w_{i+k}} = \sum_{j=1}^{2n} a^{s_{j+k}-s_k} = a^{-s_k} \sum_{j=1}^{2n} a^{s_j}. \]  Thus \[ \sum_{k=1}^{2n} \frac{1}{q(f(\phi^k(\mathbf{w})))} = \sum_{k=1}^{2n} \frac{a^{s_k}}{\sum_{j=1}^{2n} a^{s_j}} = 1, \] and the average of $\frac{1}{q(f(\phi^k(\mathbf{w})))}$ over $k=1,\ldots,2n$ is $\frac{1}{2n}$, as desired. The answer is $\boxed{\frac{1}{4040}}$.

## ITEM 2021_A2
STORED KEY: e
STORED SOLUTION (tail): By l'H\^opital's Rule, we have \begin{align*} &\lim_{r\to 0} \frac{\log((x+1)^{r+1}-x^{r+1})}{r} \\ &\quad = \lim_{r\to 0} \frac{d}{dr} \log((x+1)^{r+1}-x^{r+1}) \\ &\quad = \lim_{r\to 0} \frac{(x+1)^{r+1}\log(x+1)-x^{r+1}\log x}{(x+1)^{r+1}-x^{r+1}} \\ &\quad = (x+1)\log(x+1)-x\log x, \end{align*} where $\log$ denotes natural logarithm. It follows that $g(x) = e^{(x+1)\log(x+1)-x\log x} = \frac{(x+1)^{x+1}}{x^x}$. Thus \[ \lim_{x\to\infty} \frac{g(x)}{x} = \left(\lim_{x\to\infty}\frac{x+1}{x}\right) \cdot \left(\lim_{x\to\infty} \left(1+\frac{1}{x}\right)^x\right) = 1\cdot e = e. \] The limit is $\boxed{e}$.
