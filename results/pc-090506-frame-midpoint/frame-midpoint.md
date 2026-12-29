# A midpoint obstruction for real frame energies through the cubic exponent

Partial solution to [PC-90506](https://github.com/OpenRSI-Foundation/physics-commons/issues/3730).

**Theorem.** In every finite dimension $d\ge2$, for every rational $2<p=a/b\le3$ in lowest terms, **every** minimizing probability measure for the real spherical $p$-frame energy has finite support. In fact, putting
$$
M=1+\binom{d+2a-1}{2a},
$$
the number of support points, counting antipodes separately, is at most $2\sum_{j=0}^{d-1}\binom{M-1}{j}$.

[Park, Corollaries 1.1–1.2](https://arxiv.org/abs/2610.40475) gives finite replacement for rational exponents and universal finiteness for $b\ge d$. [The boundary-denominator result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5984) reaches $b=d-1\ge2$, with dimension bounds below. [The irrational result](https://github.com/OpenRSI-Foundation/physics-commons/issues/4410) concerns different exponents. Here there is no denominator or design hypothesis in the rational interval above; in particular this treats the cubic in arbitrary dimension. The proof uses the finite-rank idea of Park but exploits **ambient** potential minimality, not merely positivity on the support.

## Preserving every contact in the original support

Let $S=\operatorname{supp}\mu$, $m=I_p(\mu)$ and $K(x,y)=|x\cdot y|^p$. The potential of a minimizer is at least $m$ everywhere on the unit sphere, by varying toward a point mass, and equals $m$ on its support by averaging and continuity. Also $m>0$, since a sufficiently small neighborhood of any support point has positive mass and kernel bounded below by a positive constant on its square.

For completeness, the restriction of $K$ to $S$ is positive semidefinite. Second variation with density $1+t f$ for bounded real mean-zero $f$ gives nonnegative quadratic form; constants are orthogonal to those $f$ for this form and have nonnegative energy. Approximate point masses on $S$ by normalized restrictions of $\mu$ to shrinking balls to obtain the finite matrix assertion.

Write $K(x,y)=h_x\cdot h_y$ on $S$ via unit Gram vectors. These depend continuously on $x$ by the squared distance formula. The families $h_x^{\otimes 2b}$ and $x^{\otimes 2a}$ have identical Gram matrices, so the former span a space of dimension at most $M-1$. A finite independent list remains independent after taking positive tensor powers, by testing with tensor powers of dual functionals. Thus already the $h_x$ span a space of dimension at most $M-1$.

By compactness and Carathéodory, choose $y_i\in S$ and positive weights $w_i$ summing to one, $1\le i\le k\le M$, with
$$
\sum_i w_i h_{y_i}=\int h_y\,d\mu(y).
$$
The discrete measure $\nu=\sum_i w_i\delta_{y_i}$ has energy $m$ by squaring this identity, so it too is a global minimizer. Pairing instead with each $h_x$ shows that
$$
P(x)=\sum_i w_i |x\cdot y_i|^p=m\quad(x\in S).
$$
Crucially, $P(z)\ge m\|z\|^p$ for **all** $z\in\mathbb R^d$ by minimality of $\nu$ and homogeneity. At each unit contact $x$ we therefore have $\nabla P(x)=pm x$.

## One contact per closed sign chamber

For nonnegative $u,v$ and $2<p\le3$,
$$
\frac{u^p+v^p}{2}-\left(\frac{u+v}{2}\right)^p
\ge \frac p8 (u-v)(u^{p-1}-v^{p-1}). \tag{1}
$$
Indeed set $g(t)=((1-t)u+tv)^p$. The left side is $\frac12\int_0^1\min(t,1-t)g''(t)\,dt$ by integration by parts. The second derivative is concave since $0<p-2\le1$. Its symmetrization $(g''(t)+g''(1-t))/2$ is nondecreasing on $[0,1/2]$ by concavity. Thus the integral of the product of the tent and $g''$ is at least the product of their integrals, by the integral Chebyshev inequality on the half interval after symmetrizing. The tent has integral $1/4$, giving (1), including when one argument vanishes.

Suppose two distinct unit contacts $x,z$ satisfy $(x\cdot y_i)(z\cdot y_i)\ge0$ for every $i$. Flip each $y_i$ if needed so both projections are nonnegative. Apply (1) to these projections and sum with weights $w_i$. Stationarity at both points gives
$$
m-P((x+z)/2)
\ge \tfrac18(x-z)\cdot(\nabla P(x)-\nabla P(z))
=\frac{pm}{8}\|x-z\|^2 .
$$
But setting $s=\|x-z\|^2/4\in(0,1]$ gives
$$
P((x+z)/2)\ge m(1-s)^{p/2}>m(1-ps/2)
$$
by strict convexity above the tangent at $s=0$. This contradicts the preceding inequality. Even at $p=3$, where (1) is an equality, the last comparison is strict.

Each point of the sphere lies in the closure of a chamber of the central hyperplanes $y_i^\perp$, and two points in the same closure have compatible signs. Hence the entire contact set, in particular $S$, has at most as many points as chambers. The standard bound for $k$ central hyperplanes is $2\sum_{j=0}^{d-1}\binom{k-1}{j}$: adding a hyperplane splits at most as many old chambers as there are chambers of the induced arrangement on it, giving Pascal's recurrence with two chambers for one hyperplane or in dimension one. This proves the theorem.

The chamber argument itself only needs a finite sum with the stated global lower bound and contacts. For $p>3$ the second derivative used in (1) becomes convex and this comparison reverses. The remaining small-denominator rational cases above three outside known windows are not settled here.
