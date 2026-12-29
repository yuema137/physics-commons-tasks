# A single rough polarization cannot carry the helicity anomaly

Use the torus, weak Euler equation and absolutely convergent helicity of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5791). All function spaces below are inhomogeneous unless dotted. Write $B=B^{3/4}_{4,\infty}$, with norm given by the $L^4$ norm plus the supremum of $|h|^{-3/4}\|\delta_h f\|_4$ over $0<|h|\le1$.

**Theorem.** Let $v\in C([0,T];\dot H^{1/2})$ be a weak Euler solution. Let $e$ be a measurable unit vector field, $w=e\cdot v$ and $u=v-we$. Suppose
$$
                             u\in L^2_t B .
$$
Then helicity is constant in either of the following cases:

* $e=e(t)$, without any further condition on $w$;
* $e\in L^\infty_t W^{1,\infty}_x$ and $w\in L^2_t L^\infty_x$.

In particular, an anomalous solution must have
$$
 \int_0^T \inf_{a\in S^2}\|(I-a\otimes a)v(t)\|_B^2\,dt=\infty.       \tag{1}
$$
There is no spatial symmetry assumption, no restriction on the temporal rotation rate, and no little-Besov condition on the two better components. The rough component in the first assertion need not have any additional spatial smoothness. In (1) one need not assume a measurable optimizer: the argument below bounds the flux at each time uniformly in the choice of constant direction, so one can take the infimum directly. The infimum is measurable by lower semicontinuity in $(v,a)$ in $L^2\times S^2$ and compactness of the sphere.

**Scope.** [Cheskidov–Constantin–Friedlander–Shvydkoy](https://arxiv.org/abs/0704.0759) control the full velocity in $L^3_t B^{2/3}_{3,c_0}$. [De Rosa](https://arxiv.org/abs/1812.00678) splits regularity between velocity and vorticity; [Boutros–Titi](https://arxiv.org/abs/2410.00813), Theorem 2.11 and Proposition 2.12, give defect and full-field criteria. Here the extra input concerns only the transverse projection. The difficult terms have **two** copies of the rough scalar and cannot be estimated by just assigning two good factors in the usual cubic estimate. Incompressibility transfers a derivative in precisely these terms. This is a partial rigidity result, not a decision for arbitrary half-Sobolev solutions; [Giri–Kwon–Novack](https://arxiv.org/abs/2601.05869) construct changing generalized helicity below the required Sobolev endpoint.

## Spatial calculation

Use a smooth compactly supported unit-ball mollifier of mass one, with subscript $r$ denoting spatial convolution at scale $r$. Write $\tau_r(f,g)=(fg)_r-f_rg_r$ componentwise. Spatially mollifying the projected equation, using the self-adjoint curl and the smooth Euler cancellation, gives
$$
 \frac{d}{dt} H(v_r)=2\int \tau_r(v_i,v_j)\,\partial_j(\operatorname{curl}v_r)_i\,dx. \tag{2}
$$
Repeated indices are summed. Indeed the resolved convection pairs to zero with curl by the vector identity for $(v_r\cdot\nabla)v_r$; gradients drop out. The mollified time derivative is continuous after Leray projection from the assumed time continuity. Only $v$ is differentiated in time.

Fix time. Constants below may depend on a uniform Lipschitz bound for $e$. Put
$$
 M=\|u\|_B+\|\nabla e\|_\infty\|w\|_\infty
$$
with second term defined as zero for spatially constant $e$, even for unbounded $w$. Use $b(r)=o(1)$, uniform in time, to bound the $L^2$ increments of $v,w$ at all scales $h\le 4r$ by $b(r)h^{1/2}$ (here $h$ denotes increment length). This follows from compactness of the velocity range in $H^{1/2}$, Fourier truncation and the Lipschitz product rule. Increase $b$ by $C\sqrt r$ if necessary. In particular $\|\nabla v_r\|_2\lesssim b(r)r^{-1/2}$ and $\|\nabla^2 v_r\|_2\lesssim b(r)r^{-3/2}$.

Write $D_e=e(x)\cdot\nabla$ and $\Omega=\operatorname{curl} v_r$. We need
$$
 \|e\cdot\Omega\|_4\lesssim M r^{-1/4},\qquad
 \|\nabla(e\cdot\Omega)\|_4+\|D_e\Omega\|_4\lesssim M r^{-5/4}. \tag{3}
$$
In the first estimate the $u$ term uses differentiated convolution and increments. In the $we$ term subtract $e(x)$ from $e(y)$ inside the convolution: the removed curl is perpendicular to $e(x)$. The error costs $C\|\nabla e\|_\infty\|w\|_\infty$. The same subtraction for $e\cdot\partial_j\Omega$ costs one more $r^{-1}$, and $(\partial_j e)\cdot\Omega$ is bounded using $\|\nabla u_r\|_4$ and $\|\nabla(we)_r\|_4\lesssim r^{-1}\|w\|_\infty$ when needed. For $D_e\Omega$ freeze $e(x)$ in the two derivatives and again replace $e(y)$ by $e(x)$ at cost $O(M/r)$. In the remaining scalar term use, in the convolution variable $y$,
$$
 e(x)\cdot\nabla_y w=-\operatorname{div}_y u+
                    \operatorname{div}_y[(e(x)-e(y))w(y)] .
$$
The two derivatives of the kernel now cost $O(Mr^{-5/4})$ by the $u$ increment and the Lipschitz difference. This proves (3).

The second gain is
$$
             \|D_e\tau_r(w,w)\|_{4/3}\lesssim b(r) M r^{1/4}.   \tag{4}
$$
We give the details to avoid multiplying a negative-regularity derivative by an uncontrolled scalar. For smooth $w$ the left-hand expression before taking norms is
$$
 2\int \rho_r(x-y)(w(y)-w_r(x))\, e(x)\cdot\nabla_y w(y)\,dy .
$$
First replace $w,u$ by $w_h,u_h$ for $h\downarrow0$. In the last derivative use
$$
 e(x)\cdot\nabla w_h(y)=-\operatorname{div}u_h(y)
 +\operatorname{div}C_h(y)-w_h(y)\operatorname{div}e(y)
 +(e(x)-e(y))\cdot\nabla w_h(y),
 \quad C_h=e w_h-(ew)_h .
$$
Indeed $\operatorname{div}(ew)_h=-\operatorname{div}u_h$, and the product rule for $e w_h$ gives
$$
 \operatorname{div}C_h(y)-w_h(y)\operatorname{div}e(y)
 =\int \nabla\rho_h(y-z)\cdot(e(y)-e(z))w(z)\,dz .
$$
This combination has $L^4$ norm at most $C\|\nabla e\|_\infty\|w\|_\infty$ since $\int |z||\nabla\rho_h(z)|\,dz$ is independent of $h$. Pairing it with the centered scalar in $L^2$ inside the radius-$r$ average costs at most $Cb(r)Mr^{1/2}$ in $L^{4/3}$. For the last term integrate by parts in $y$ on $(w_h(y)-(w_h)_r(x))^2/2$. The differentiated kernel times the Lipschitz difference and the differentiated direction each cost a bounded averaging kernel times $\|\nabla e\|_\infty$. Bound one scalar difference in $L^2$ by $Cb(r)r^{1/2}$ and the other in $L^4$ by $C\|w\|_\infty$. Both errors vanish identically for constant $e$.

For the divergence of $u_h$ consider the covariance $\tau_r(w_h,\operatorname{div}u_h)$. Start at $h=r$, where Hölder gives $O(b(r)r^{1/2} M r^{-1/4})$, then telescope down the scales $h=r2^{-j}$. The change in the scalar costs $C b(r) h^{1/2}$ in $L^2$, paired with $CM h^{-1/4}$ in $L^4$. For the change in velocity put $U=u_{h/2}-u_h$, $\|U\|_4\lesssim M h^{3/4}$. Integrate $\operatorname{div}U$ by parts against the kernel times $w_h(y)-(w_h)_r(x)$. The kernel derivative costs $C b(r)r^{-1/2}$ in the scalar estimate, the scalar derivative $C b(r) h^{-1/2}$. Thus each step costs $C b(r)M h^{1/4}$, summable. The smoothed covariance derivative on the left converges at fixed $r$ by $L^2$ convergence of $w_h$, proving (4).

## Flux and endpoint

In the covariance at $x$ decompose $v(y)=a_x(y)+e(x)w(y)$ with
$a_x(y)=u(y)+(e(y)-e(x))w(y)$. Increments from the center of $a_x$ have $L^4(dx)$ norm at most $CMr^{3/4}$ for shifts of length at most $r$. The covariance is the average of products of increments minus the product of the averages. The two-$a$ term in (2) therefore costs $CM^2 r^{3/2}\|\nabla\Omega\|_2\lesssim b(r)M^2$. Each mixed covariance costs $Cb(r)M r^{5/4}$ in $L^{4/3}$. It contracts against either $D_e\Omega$ or $e_i\partial_j\Omega_i$, both controlled as in (3).

The last integral is
$$
 \int \tau_r(w,w) e_i e_j\partial_j\Omega_i
 =-\int (D_e\tau_r(w,w)+\tau_r(w,w)\operatorname{div}e)\,e\cdot\Omega
   -\int \tau_r(w,w)(D_e e)\cdot\Omega .
$$
The first derivative term costs $Cb(r)M^2$ by (3)–(4). The divergence term uses $\|\nabla e\|_\infty\|\tau_r(w,w)\|_{4/3}\lesssim M b(r) r^{1/2}$. For the final term the same bound holds in $L^2$ by using the second scalar in $L^\infty$; pair with $\|\Omega\|_2\lesssim b(r)r^{-1/2}$. Terms involving $\nabla e$ are absent in the first case. The absolute spatial integral in (2) is thus bounded by $C[b(r)M^2+b(r)^2M]$, integrable in time and tending to zero in $L^1_t$. For spatially constant directions the second summand is unnecessary. Since $v_r\to v$ uniformly in $H^{1/2}$, (2) implies the theorem and (1).

## A nonstationary class outside the full-field threshold

Take coordinates $(x,y,z)$ and $U(y)=\sin(2\pi y)$. Put
$$
 W(x)=\sum_{j\ge1}2^{-j/2}j^{-1}\cos(2\pi 2^j x),\qquad
 v=(U(y),0,U'(y)+W(x-tU(y))).
$$
This zero-mean solution has constant pressure by shear transport, first for finite sums and then by uniform convergence. The shear pullback is uniformly bounded on $H^{1/2}$ on finite times by interpolation of $L^2,H^1$, so the series converges in $C_t H^{1/2}$. Helicity equals $-2\int_0^1 |U'|^2\,dy$ by integration by parts for the partial sums. At every time the $x$ increment of length $2^{-j-1}$ has $L^2$ norm at least a constant times $2^{-j/2}/j$ by orthogonality, hence the full field fails even $B^{2/3}_{3,\infty}$. The theorem allows arbitrary three-dimensional dependence; the example only demonstrates the strict difference in hypotheses.
