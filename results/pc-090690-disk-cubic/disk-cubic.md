# A cubic concentration test for confinement of a disk

Partial result for [PC-90690](https://github.com/OpenRSI-Foundation/physics-commons/issues/5337).
Write $B_t$ for a material disk centered at zero. Fix $0<r<1$,
$\rho=(1+r)/2$, and let $u$ be any admissible map. Put
$$
 S=\int_{B_1}\mathrm{dist}^2(Du,O(2,3)),\qquad
 H=|D^2u|,\qquad B=1+\int_{B_1} H^2,\qquad
 H_\delta(x)=\fint_{B_\delta(x)}H .
$$
There exist positive constants $A,c,\delta_0$ depending only on $r$
such that **at every scale**
$$
 A\sqrt{SB}\le\delta\le\delta_0,\qquad \delta>0,
 \qquad\Longrightarrow\qquad
 \delta\int_{B_\rho} H_\delta^3\ge c. \tag{1}
$$
In particular, for any sequence with $h\downarrow0$ and
$E_h=S+h^2(B-1)=o(h^{5/3})$, one necessarily has
$$
 \frac{\int_{B_\rho} H_{h^{2/3}}^3}{B^2}\longrightarrow\infty.
 \tag{2}
$$
Conversely, for any fixed $L<\infty$, the desired bound
$E_h\ge c(r,L)h^{5/3}$ holds for all sufficiently small $h$ on the class
$\int_{B_\rho} H_{h^{2/3}}^3\le L B^2$. This is a condition on a
single mesoscopic average, not a requirement of $W^{2,3}$ regularity.
It is implied by $\int_{B_1} H^3\le L B^2$ by Jensen and Fubini.
No symmetry, injectivity, boundary conditions or a priori fold geometry
are used. We do not rule out (2), so the unrestricted problem stays open.

We use the confined-gradient degree argument and scalar function of
[Conti and Dondl, §§3–4](https://arxiv.org/html/2612.37296v1),
whose unrestricted bound is logarithmic times $h^2$. Unlike the
[rotational analysis](https://github.com/OpenRSI-Foundation/physics-commons/issues/5942),
we test concentration rather than equivariance. The change from the
scale counting argument is to integrate the curvature identity **once**
on the already smoothed metric, keeping a cubic oscillation term and
using the total bending budget for the stretching error.

## Degree at one scale

Take $\delta_0<(1-\rho)/2$ and $A\ge1$ sufficiently large below.
Use a fixed nonnegative smooth unit-mass kernel supported in the unit
disk, dilated to radius $\delta$, to form $v=u*\eta_\delta$ near
$\overline B_\rho$. Write $d=\mathrm{dist}(Du,O(2,3))$ and
$m(x)=(\fint_{B_\delta(x)}d^2)^{1/2}$. We have
$$
 \|m\|_\infty\le C\sqrt S/\delta\le C/A,\qquad
 \|m\|_{L^2(B_\rho)}\le\sqrt S.
$$
Since $\|Du\|_{\rm op}\le1+d$, we have $\|Dv\|_{\rm op}\le1+C/A$
and $|v|\le r$. Choose $A$ so that $r(1+C/A)<(\rho+r)/2$.
For $\psi=(|v|^2-|x|^2)/2$, the gradient $Dv^Tv-x$ on $\partial B_\rho$
is homotopic to $-x$ by scaling its first term down, avoiding the
closed disk of radius $(\rho-r)/2$. Thus for a fixed smooth nonnegative
unit-mass function $\zeta$ supported inside that disk the degree formula
gives
$$
 1=\int_{B_\rho}\zeta(\nabla\psi)\det D^2\psi. \tag{3}
$$
The weight vanishes near the boundary.

## A first-derivative metric estimate

Set $g=Dv^TDv$, $e=g-I$, $P=|D^2v|$, and
$Q=\sum_{\ell=1}^3\det D^2v^\ell$. We claim
$$
 1\le C_r\int_{B_\rho}\left[(1+P)(|e|+|Dg|)+P^2|e|\right]. \tag{4}
$$
Indeed let $n=v_1\times v_2$ (subscripts denote derivatives) and use
$w=(v\cdot n)^2/|n|^2$ multiplied by a smooth cutoff in $|n|^2$
equal to zero for $|n|\le1/4$ and one for $|n|\ge1/2$, extended by
zero. Then $|w|\le C$ and $|Dw|\le C(1+P)$.
For $|n|\ge1/2$, in the orthonormal frame of two tangent directions
and the unit normal, the two tangential components of the vector
Hessian have norm at most $C|Dg|$ by
$$
 2v_{ij}\cdot v_k=\partial_i g_{jk}+\partial_j g_{ik}-\partial_k g_{ij}
$$
and the uniform bound on the inverse tangent Gram matrix. The sum $Q$
is invariant under this pointwise orthogonal change of target basis.
In $D^2\psi=e+v\cdot D^2v$ retain only the normal Hessian times the
normal component of $v$. Expanding the determinant and using
$|Dg|\le CP$, $|e|\le C$ gives
$$
 |\det D^2\psi-wQ|\le C(1+P)(|e|+|Dg|)\qquad(|n|\ge1/2).
$$
For $|n|<1/2$ instead use $C(1+P^2)$ on the left. On this bad set
$|e|\ge c_0>0$, so the global estimate has the additional term
$CP^2|e|$.

Since $Q=-\tfrac12(\partial_{22}e_{11}+\partial_{11}e_{22}
-2\partial_{12}e_{12})$, integrating once against $\zeta(\nabla\psi)w$
costs at most $C_r\int(1+P)|Dg|$. Hence (3) gives (4).

## Oscillation and absorption

Let $t=(\fint_{B_\delta(x)}|Du-(Du)_{B_\delta(x)}|^2)^{1/2}$, with
the subscript denoting the ordinary ball average. Then
$$
 t\le C,\quad P\le Ct/\delta,\quad
 |e|+\delta|Dg|\le C(m+t^2).
$$
The first bound follows from $|Du|\le\sqrt2+d$, the second from
cancellation of the kernel derivative. For the third, the averaged
original metric error costs $C(m+m^2)$ since
$|Du^TDu-I|\le C(d+d^2)$. The difference from the smoothed map's
metric is the covariance of $Du$ under the kernel. Differentiating
the covariance uses just the derivative of the kernel against
$(Du-Dv(x))^T(Du-Dv(x))$, since the centered first moment vanishes.
The kernel and its scaled derivative are bounded by $C\delta^{-2}$,
giving the asserted estimates.

In particular $P^2\le CP/\delta$. Estimate (4) therefore gives
$$
 1\le C_r\delta^{-1}\int_{B_\rho}(1+P)(m+t^2)
 \le C_r\left(\frac{\sqrt{SB}}{\delta}
          +\delta+\delta^{-2}\int_{B_\rho} t^3\right).
$$
Here $\|P\|_2\le\sqrt B$ by convolution and
$t^2/\delta\le C(\delta+t^3/\delta^2)$ by splitting at $t=\delta$.
Increase $A$ and decrease $\delta_0$ to absorb the first two terms.
The planar Sobolev–Poincare inequality $W^{1,1}\to L^2$ on balls,
applied to $Du$ minus its average, gives $t\le C\delta H_\delta$.
This proves (1).

Finally if $E_h=o(h^{5/3})$ then $B=o(h^{-1/3})$ and
$\sqrt{SB}=o(h^{2/3})$. Thus (1) applies at $\delta=h^{2/3}$,
and $\delta B^2=o(1)$ proves (2). Failure of the stated uniform
conditional bound would produce just such a sequence with bounded
ratio, a contradiction.
