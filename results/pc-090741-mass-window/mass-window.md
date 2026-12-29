# A logarithmic obstruction to square-root mass scaling in the planar quartic field

Partial result for [PC-90741](https://github.com/OpenRSI-Foundation/physics-commons/issues/5744). Fix any positive quartic coupling. Use exactly the half-Dirichlet state, Wick mass one and coefficient $\sigma/2$ of the Wick square in that question. Write $G_t(r)$ for its two-point function at $\sigma_c+t$, $m_t$ for the question's inverse length and $\chi_t=\int_{\mathbb R^2}G_t(|x|)\,dx$. Set $L=\lim_{r\to\infty}G_0(r)$; we do **not** assume $L=0$.

For every $0\le s<t$,
$$
0\le m_t^2-m_s^2\le (t-s)m_t^2\chi_t .
$$
Moreover
$$
\limsup_{t\downarrow0}\log(1/m_t)\,m_t^2\chi_t\le 2\pi L.
$$
Consequently
$$
\limsup_{t\downarrow0}\log(1/t)\sup_{0\le s<t}
\frac{m_t^2-m_s^2}{t-s}\le 4\pi L .
$$
In particular $m_t=O(\sqrt{t/\log(1/t)})$. This excludes even a subsequence with $m_t\ge c\sqrt t$ for fixed $c>0$. Saturation of the logarithmically reduced scale along any subsequence would force positive critical long-range order.

## Transport of an exponential moment

We use [McBryan and Rosen](https://www.math.csi.cuny.edu/~rosen/5-critical-point.pdf), pp. 97–103, with their quadratic coefficient equal to half ours. In particular $m_0=0$, $m_t>0$ for $t>0$, $m_t\to0$, and the finite-volume kernels increase to the plane kernels. The local integrals of the latter are uniformly bounded on compact parameter intervals by the field bound (4.8) and monotonicity. For positive $t$, the liminf definition therefore gives finite
$$
H_t(a)=\int e^{a x_1}G_t(|x|)\,dx,\qquad 0\le a<m_t .
$$
Conversely $H_s(a)=\infty$ if $a>m_s$: the radial kernels are decreasing (at zero parameter distance also by right continuity, p. 98). Choose $m_s<b<a$ and radii $r_j\to\infty$ with $G_s(r_j)\ge e^{-br_j}$. On the annulus $r_j-1<|x|<r_j$ take a fixed sector with $a\cos\theta>b+\epsilon$ for some $\epsilon>0$; its contribution grows without bound.

Let $K_u$ be the finite-square covariance at parameter distance $u$. The finite-volume Lebowitz inequality used in (4.5), before taking the pseudomass derivative, gives
$$
0\le -\partial_u K_u(x,y)\le\int K_u(x,z)K_u(z,y)\,dz.
$$
Indeed the Wick subtraction cancels in the covariance with the integrated square, and the two cross pairings cancel the factor $1/2$. This is the kernel inequality off the diagonal, equivalently integrated against nonnegative tests, not an assertion about pointwise field squares. The volume and parameter monotonicity bounds by $G_s$ and local integrability justify integrating the inequality in $u$ and the spatial variables on the finite square.

For $0\le v\le t-s$ take $F(v)$ to be the essential supremum over $x$ of the row integral of $e^{a(y_1-x_1)}K_{t-v}(x,y)$. This is bounded for fixed volume by the preceding local estimate. The exponential factors multiply through $z$, hence
$$
F(v)\le H_t(a)+\int_0^v F(w)^2\,dw .
$$
Taking the reciprocal of the right side and differentiating gives $F(v)\le H_t(a)/(1-vH_t(a))$ while the denominator is positive. If $(t-s)H_t(a)<1$, exhaustion along integer squares gives $H_s(a)<\infty$ by monotone convergence of the rows for almost every fixed $x$. Thus
$$
1\le(t-s)H_t(a)\qquad(m_s<a<m_t).
$$

## The planar spectral estimate

Use the standard Källén–Lehmann two-point representation in the massive single phase (the spectral formula used on p. 98 of McBryan–Rosen, here with the two-dimensional free kernel). With spectral variable **mass**, not mass squared, it reads
$$
G_t(r)=\frac1{2\pi}\int K_0(qr)\,d\rho_t(q),\qquad
H_t(a)=\int\frac{d\rho_t(q)}{q^2-a^2}.
$$
Here $K_0$ is the modified Bessel function and the measure is positive. The bottom of its support is $m_t$: the free kernel has tilted integral $(q^2-a^2)^{-1}$ for $a<q$ and infinity for $a\ge q$ (integrate its heat kernel first in space), so Tonelli and the moment threshold above identify the bottom. No pole or spectral-weight normalization is needed. For $a<m_t$,
$$
(m_t^2-a^2)H_t(a)\le m_t^2\chi_t
$$
by comparison at each $q\ge m_t$. Letting $a\downarrow m_s$ proves the first assertion when the masses differ; otherwise it is immediate. In particular $\chi_t\ge1/t$.

Fix $R>0$ and $0<\alpha<1$. Write $m=m_t<1$. The contribution of $q\le m^\alpha$ to $m^2\chi_t$ is at most
$$
\rho_t([m,m^\alpha])\le\frac{2\pi G_0(R)}{K_0(Rm^\alpha)}.
$$
For the complementary masses use
$$
\int_{|x|\le1}G_t(|x|)\,dx\ge c\int\min(1,q^{-2})\,d\rho_t(q)
$$
by restricting each free kernel to $|x|\le\min(1,1/q)$. Thus their contribution is $O(m^{2-2\alpha})$ uniformly as $t\downarrow0$. Since $K_0(z)=\log(1/z)+O(1)$ at zero, multiplying by $\log(1/m)$ and taking the upper limit gives at most $2\pi G_0(R)/\alpha$. Now send $\alpha\uparrow1$ and then $R\to\infty$. Finally $m_t\le C\sqrt t$ by (1.3) of McBryan–Rosen, so $\log(1/t)/\log(1/m_t)\le2+o(1)$.

## Scope

[Glimm and Jaffe](https://doi.org/10.1103/PhysRevD.10.536) studied the mass derivative and classical exponent inequalities; McBryan–Rosen pp. 98–100 explain the vanishing-mass hypothesis and establish the unconditional square-root bound (1.3). The comparison here is to that explicit bound, not a claim of priority over all derivative inequalities. The improvement is a vanishing bound for the squared-mass slopes on **all** shrinking subintervals and a link between borderline saturation and critical order, without identifying a periodic critical state or assuming critical spin scaling. This does not raise the known lower bound $1/2$ for the logarithmic exponent: logarithmic suppression alone is compatible with that exponent. Neither the asserted limit one nor its negation follows.
