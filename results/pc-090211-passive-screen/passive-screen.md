# Passive wave uniqueness through a screening layer with a positive-measure zero set

**Partial result.** Use the three-dimensional whole-space experiment in [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2187), with arbitrary nonzero signed smooth compactly supported pressures. Write $n_j=c_j^{-2}$ and $d=n_1-n_2$, interchanging labels if needed. Suppose for some $0<r_0<r_1<r_2<1$:

* $d\ge0$ for $|x|\ge r_0$;
* on the annulus $S=\{r_1<|x|<r_2\}$ there are $a,b>0$ with $a+b<1$ such that every sufficiently small ball $B_h(x)\subset S$ contains a ball of radius $\exp(-h^{-a})$ throughout which
$$
d\ \ge\ \exp[-\exp(h^{-b})]. \tag{1}
$$

Then the two measurements cannot be identical. Thus in the class of pairs either identical in speed or satisfying this comparison, the measurement determines speed and pressure. There is no restriction on the signs or behavior in the core. The proof does not require nontrapping. This does not resolve the unrestricted smooth problem.

The [continuation](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/c191e84dd1b6aaca76f120b0c8a2ac792f04b1b9/passive/continuation.md) and [energy comparison](https://github.com/DelicateNorman/pc-open-questions-20261216/blob/c191e84dd1b6aaca76f120b0c8a2ac792f04b1b9/passive/layers.md) are from Zhang and Cui. Their layer argument assumes an integrable power $p>2$ of $\log^-d$. Here even a positive-volume zero set is possible. Unlike [their radial inclusion theorem](https://github.com/OpenRSI-Foundation/physics-commons/issues/2392), we impose no radial or interior analyticity assumption. Compare also [Kian and Uhlmann, Theorem 2.1](https://arxiv.org/abs/2302.03457) on separate ordered inclusions. The additional ingredients below are a finite-order growth bound along selected positive parameters, uniform frequency monotonicity, and iteration between small observable balls and a larger buffer.

## 1. Matched fields and their growth

Assume a common record. With $B$ the unit ball, put $U(z)=z^{-1}\int_0^\infty e^{-zt}u(t)\,dt$ initially for positive $z$. Conservation of energy gives at most linear $L^2$ growth. For each model, on $L^2(B)$,
$$
(I+K(z))U(z)=G_z(nf),\quad K(z)=z^2G_z(n-1),\qquad
G_z(x,y)=\frac{e^{-z|x-y|}}{4\pi|x-y|},
$$
where coefficients inside operators act by multiplication. This follows by free inversion. The kernels are entire Hilbert–Schmidt families on bounded sets. Analytic Fredholm continuation from zero, followed by the same potential formula and interior elliptic regularity, gives meromorphic continuation locally in space. Exterior Dirichlet uniqueness and continuation give equal exterior fields. Therefore $W_j(z)=U_j(z)-U_j(-z)$ satisfy
$$
(-\Delta+z^2 n_j)W_j=0
$$
with common exterior data, including both boundary traces, away from poles.

Recall why $W_1$ is a nonzero germ. Otherwise $U_1(i\tau)=U_1(-i\tau)$ for all small positive $\tau$ is simultaneously incoming and outgoing, hence zero outside $B$ by spherical Hankel expansion. Thus $U_1$ vanishes outside for positive $z$ by continuation. Inside it is the Dirichlet resolvent $(A+z^2)^{-1}f_1$, $A=-n_1^{-1}\Delta$ in $L^2(B,n_1dx)$, with zero normal derivative. Residues in the spectral variable give zero normal derivatives for every Dirichlet eigenprojection of $f_1$ (resolvent expansion in the operator domain). Extension by zero and elliptic unique continuation force all projections to vanish, a contradiction. The same argument recovers the source difference at identical speed.

**Growth lemma.** For each large $R$ there is a common regular $z\in[R,2R]$ such that
$$
\|W_1(z)\|_{L^2(B)}\le \exp(CR^{21})\|W_1(z)\|_{L^2(B_{r_0})},
\qquad \|W_1(z)\|_{L^2(B_{r_0})}>0 . \tag{2}
$$
The exponent is deliberately crude. We prove this using only a finite matrix on each parameter disk. Below use model one.

On $|z|\le100R$ choose a common orthogonal projection $P$ of rank $O(R^{18})$ such that $\|(I-P)K(z)\|<1/2$. Here are details. Include piecewise constants on a grid of side $\ell=R^{-6}$ clipped to $B$. For $\Re z\ge0$, approximating the kernel of $G_z$ by its cell averages in $x$ costs $O(\sqrt\ell+R\ell)$ in Hilbert–Schmidt norm. Indeed for fixed $y$ discard cells within $3\ell$ of $y$ at squared cost $O(\ell)$; on the others the oscillation is at most $C\ell(|x-y|^{-2}+R|x-y|^{-1})$, of squared integral $O(\ell+R^2\ell^2)$. Multiplication by $z^2(n-1)$ thus gives $o(1)$ error. For $\Re z<0$ use $G_{-z}$ plus $G_z-G_{-z}$. The difference has the series
$$
-\frac{1}{2\pi}\sum_{j\ge0}\frac{z^{2j+1}|x-y|^{2j}}{(2j+1)!}.
$$
Include all polynomials in $x$ of degree at most $2\lceil1000R\rceil$ in the same projection space. Truncation at $j=\lceil1000R\rceil$ has exponentially small uniform error by $|x-y|\le2$ and the factorial bound $l!\ge(l/e)^l$. This proves the assertion.

Let $A_0=I+(I-P)K$, $T=PK A_0^{-1}$, so $I+K=(I+T)A_0$. The inverse of $A_0$ is analytic of norm at most two. With $D(z)=\det((I+T)|_{\operatorname{ran}P})$, both $D$ and $D U$ are holomorphic on the disk and bounded in modulus or $L^2$ norm by $\exp(CR^{19})$. Indeed in the splitting by $P$, $I+T$ is upper triangular with identity bottom block; multiply its inverse by $D$ and use the adjugate of the top block. All entries and operator norms before taking minors are at most $\exp(CR)$, and the matrix size is $O(R^{18})$. Also $D(0)=1$.

Let $k$ be the first nonzero Taylor degree of $W_1$ at zero. That coefficient is harmonic by the equation, hence detected by a fixed bounded linear functional $L$ supported in $B_{r_0}$, normalized to return one. Then
$$
F(z)=z^{-k}D(z)D(-z)W_1(z)
$$
is holomorphic, bounded by $\exp(CR^{19})$ by the maximum principle, and $LF(0)=1$. To see that $LF$ is not too small everywhere in $[R,2R]$, truncate its Taylor series at degree $p=\lceil R^{20}\rceil$. On the interval the error is at most $2\exp(C'R^{19})50^{-p}$. Interpolation of the truncation at $p+1$ equally spaced points there evaluates its value at zero with absolute weight sum at most $(4e)^p$: the $j$th denominator has modulus $(R/p)^p j!(p-j)!$ and each numerator is at most $(2R)^p$. Thus somewhere $|LF|\ge (4e)^{-p}/2$. By continuity take half that bound at a point avoiding zeros of the determinants and all poles of either model and their reflected branches. Comparing the full norm and the inner norm of $F$ and cancelling its scalar factor gives (2).

## 2. A scale-independent three-ball estimate

At such a real $z$ normalize both fields by the inner norm in (2), and write $w$ for the first normalized field. Energy minimization at common Dirichlet data and equality of the boundary pairings give
$$
\int_B d|w|^2\le0,\qquad
\int_S d|w|^2\le\|d_-\|_\infty . \tag{3}
$$
Indeed the second model's minimizing energy is the first model's energy at $w$ and is at most the second model's energy at $w$. If $d_-=0$, unique continuation already contradicts (1).

For any ball sufficiently small inside $B$ centered at $y$, write $V=z^2 n_1$, $H(r)=\int_{\partial B_r(y)}|w|^2$ and $D_r=\int_{B_r(y)}(|\nabla w|^2+V|w|^2)$. Then $H>0$ by Dirichlet uniqueness and unique continuation, and
$$
\frac{d}{d\log r}\log(H/r^2)=2rD_r/H.
$$
The right hand side is nondecreasing, uniformly in the sense that the admissible radius is independent of $z$. In fact integration by parts gives $D_r=\Re\int_{\partial B_r}\bar w\,\partial_\nu w$. The divergence of $(x-y)|\nabla w|^2-2\Re(((x-y)\cdot\nabla\bar w)\nabla w)$ and $\Delta w=Vw$ give
$$
rD_r'=D_r+2r\int_{\partial B_r}|\partial_\nu w|^2+
\int_{B_r}(2V+(x-y)\cdot\nabla V)|w|^2.
$$
The final integrand is nonnegative for $r\|\nabla n_1\|_\infty\le2\inf n_1$. Differentiating $rD_r/H$ now gives nonnegativity by Cauchy–Schwarz. Thus the spherical mean is log convex in log radius, and so is the ball mean $M_y(r)=\fint_{B_r(y)}|w|^2$: integrate spherical means at radii $tr$ against $3t^2dt$ and apply Hölder.

## 3. Iteration and contradiction

Choose $1/(1-a)<p<1/b$, $h=(\log R)^{-p}$ and $\rho=\exp(-h^{-a})$. Choose a fixed closed subannulus $K$ of positive thickness inside $S$. For $x$ near $K$, take the observation ball $B_\rho(y)\subset B_h(x)$ from (1). By (3),
$$
\log^+ M_y(\rho)\le C+3h^{-a}+\exp(h^{-b})=o(R).
$$
Subharmonicity of $|w|^2$ gives $|w(x)|^2\le8M_y(2h)$ by inclusion of $B_h(x)$. Interpolate between $\rho$ and $4h$ using Section 2. The inner weight $\theta=\log 2/\log(4h/\rho)$ is at least $c h^a$. Consequently for $K_j=\{x:\operatorname{dist}(x,K)\le 5jh\}$ and $L_j=\log^+\sup_{K_j}|w|^2$,
$$
L_j\le\log 8+\theta o(R)+(1-\theta)L_{j+1}
$$
for $j<J=\lfloor\operatorname{dist}(K,\partial S)/(10h)\rfloor$, with uniform $o(R)$ as displayed above. By (2) and subharmonicity on a fixed buffer, $L_J=O(R^{21})$. Hence
$$
L_0\le(\log8)/\theta+o(R)+O(R^{21})\exp(-c' h^{a-1})=o(R)
$$
because $p(1-a)>1$ and $pb<1$.

But the spherical mean $A(r)$ of $|w|^2$ about zero satisfies $(rA)''\ge 2z^2(\inf_B n_1)rA$, by $\Delta|w|^2\ge2z^2(\inf_B n_1)|w|^2$. The mean is nondecreasing, and $A(r_0)\ge1/|B_{r_0}|$ by normalization. Comparison with the hyperbolic cosine starting at $r_0$ gives $A(r)\ge c\exp(c'R)$ at any fixed radius of $K$, contradicting $L_0=o(R)$. This proves range separation.

## 4. Scope of the layer condition

For an explicit class with positive-measure zeros, take on $S^2$ a maximal $2^{-j}$-separated net at each $j\ge j_0$. Around each net point put a nonnegative smooth bump of height $e^{-2^j}$ supported within angular radius $2^{-2j}$ and equal to that height on the concentric half-radius cap. Use a fixed scaled smooth radial cutoff. Their sum $A$ is smooth by the derivative bounds $O_k(2^{2kj}e^{-2^j})$ per bump and $O(2^{2j})$ centers. The union of caps has area $O(2^{-2j_0})$, but the positivity set is dense. Take
$$
d(x)=\varepsilon\,A(x/|x|)\,\chi(|x|)(|x|-r_0)
$$
with a nonnegative smooth cutoff supported in $(0,1)$, positive on an interval containing $[r_0,r_2]$. In $S$, every radius-$h$ ball contains a radius-$c h^2$ ball with $d\ge c'\exp(-C/h)$: choose a net spacing between $h/8$ and $h/4$ and move its center angularly at fixed radial distance. Thus (1) holds, for example with $a=b=1/4$. Yet the contrast vanishes on a positive fraction of rays through the whole layer, so no positive power of its negative logarithm is integrable there. Moreover the closures of both signs meet on the entire sphere $|x|=r_0$, excluding a split into disjoint compact ordered inclusions. Set $n_2=1,n_1=1+d$. For small positive $\varepsilon$ these speeds are admissible: along a nonzero Hamiltonian trajectory $\frac{d}{dt}(x\cdot\xi)=(c^2-\tfrac12 x\cdot\nabla c^2)|\xi|^2$ is bounded below by a positive constant depending on the conserved energy, forcing escape in both directions. This example illustrates the sufficient condition, not nonuniqueness.
