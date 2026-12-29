# A signed end correction and exact long-duct comparison for distributed tapers

Use the half-specular law, geometry and volume normalization of
[PC-90362](https://github.com/OpenRSI-Foundation/physics-commons/issues/3360).
Write \(r(x)=\sqrt{|D_{Lx}|/\pi}\) on \(0\le x\le1\), and \(C_L\) for
the unit circular cylinder conductance. The profile is concave by
Brunn--Minkowski, and \(\int_0^1 r^2=1\). Subtract its endpoint chord:
\[
 g(x)=r(x)-(1-x)r(0)-xr(1),\qquad b=\int_0^1g.
\]

**Theorem.** For each fixed finite \(A\ge0\), for all sufficiently large
\(L\) depending only on \(A\), every admissible duct with
\(\operatorname{Lip}(g)\le A b\) satisfies \(C(D)\le C_L\), strictly
if \(r\) is not constant. There is no lower cutoff on the deformation.
No restrictions on section centers or shapes are added.

This covers all affine radii, and all profiles affine on both end
intervals of any fixed relative length \(\eta\in(0,1/2)\), with arbitrary
concave interpolation between them: \(0\le g\le2b\) by integrating a
tent, so the extreme slopes are bounded by \(2b/\eta\). It also covers
any fixed Lipschitz concave shape superposed with arbitrary affine
terms and rescaled to volume. It does not cover arbitrary concentration
of the chord excess slope near the ends or settle intermediate lengths.

The closest comparison, [Zhang and Cui, #3400, Theorems 1 and 2](https://github.com/DelicateNorman/pc-90362-duct/blob/9c34f6ec784b2ea46247c3c0cecb22313c56c511/submission/proof.md),
is exact for \(L\le1/2\); at large \(L\) its additive
\(O(\log L/L^2)\) error leaves even infinitesimal frusta undecided.
Here we keep the exact equilibrium measure in the trial. In the
unnormalized energy difference the linear end term is
\(-52b\log L+O_A(b)\) and the bulk penalty is
\(-60L\operatorname{Var}(r)\) to leading quadratic order. These are
upper-bound terms, not an assertion of differentiability of the physical
conductance.

## Comparison inputs

Use #3400, equations (2)--(4) and §§6--7, based on the
[original reduction, §§1--5](https://github.com/DelicateNorman/convex-knudsen-ducts/blob/9b5f91c62dc9443455a2e6c830a983afd9e8ab85/proof.md).
Put \(p_j=j/2^{j+1}\), \(h(u)=4/(\sqrt{4+u^2}+u)^2\) for \(u\ge0\),
and extend kernels evenly. Set
\[
 G_a(l)=\sum_{j\ge1}p_j a^2 h(|l|/(ja)),\quad
 H=G_1,\quad K=\partial_aG_1,\quad Q=\tfrac12\partial_a^2G_1
\]
where derivatives are evaluated at \(a=1\).
For independent \(s,t\) of any probability law on \([0,L]\), average
over \(j\) with weights \(p_j\) and uniformly over the \(j\) consecutive
steps between equally spaced cuts from \(s\) to \(t\). Conductance is
bounded above by the mean centered-disk flux for that step. We further
bound this flux by
\[
 a^2 h(|s-t|/(ja)),\quad
 a=\tfrac12(r(z_{i-1}/L)+r(z_i/L)),\quad z_i=s+(t-s)i/j .
\]
Indeed for radii \(a\pm u\) the equal-radius flux minus the actual disk
flux is \(u^2(2\sqrt{4a^2+d^2}/(\sqrt{4u^2+d^2}+d)-1)\ge0\),
\(d=|t-s|/j\), with zero difference at \(u=0\).

The symmetric cylinder probability \(\mu\) satisfies \(H*\mu=C_L\)
on the interval. Put \(\rho=8\mu/C_L\), \(M=\rho([0,L])=8/C_L\).
Thus \(H*\rho=8\), and \(\rho\) has uniformly bounded mass on every
unit interval by positivity of \(H(1)\). Finally #3400 proves uniformly
\[
 C(D)\le 8/[L(1+3\int_0^1(r-1)^2/2)]+O(\log L/L^2),\qquad
 C_L=8/L+O(\log L/L^2).
\]
Consequently it suffices to handle sequences with \(L\to\infty\),
\(C(D)\ge C_L\) and nonconstant \(r\); then \(\int(r-1)^2\to0\).

## A boundary expansion for the equilibrium pair law

Let \(I=[0,L]\), \(m=1_I\,ds\), \(\delta=\rho-m\). For
\(J=H,K,Q\) write \(j_0=\int_{\mathbb R}J\) and
\(J(l)=j_2/l^2+O(l^{-4})\) at infinity. In this order
\[
 (j_0,j_2)=(8,13),(24,52),(24,78).
\]
Indeed \(\int G_a=8a^3\) and its tail coefficient is \(13a^4\)
by \(\int_0^\infty h=4/3,\ \sum jp_j=3,\ \sum j^2p_j=13\).
The expansion may be differentiated twice: for \(|l|\ge j\) expand
the rationalized expression in \((ja/l)^2\) with bounded remainder
on compact sets, and for \(j>|l|\) use the exponential tail.
The kernels and their first ordinary derivatives off zero are bounded
by \(C/(1+l^2)\), and the distributional second derivatives are finite
measures (the cusp contributes an atom). These bounds follow also by
scaling the smooth half-line functions \(h(u),u h'(u),u^2h''(u)\),
whose derivatives of orders \(k=0,1,2\) are \(O((1+u)^{-2-k})\).

For \(F(s)=f(s/L)\), \(\|f\|_\infty+\operatorname{Lip}(f)\le B\),
we claim uniformly for \(L\ge2\)
\[
 \iint F(s)J(s-t)\,d\rho(s)d\rho(t)
 =j_0\int_I F\,ds+
 (2j_0\,13/8-j_2)(f(0)+f(1))\log L+O(B).                 \tag{1}
\]

First \(\|\delta\|_{H^{-1}(\mathbb R)}=O(1)\), with the inhomogeneous
Sobolev norm. In fact \(\widehat H(\xi)\ge c/(1+\xi^2)\):
integrating twice on the half-line gives
\(\xi^2\widehat H(\xi)=2\int_0^\infty H''(u)(1-\cos(\xi u))\,du\)
for the angular frequency convention. The ordinary \(H''\) is strictly
positive and integrable by #3400 §3. Use continuity, \(\widehat H(0)=8\)
and Riemann--Lebesgue at infinity. On \(I\),
\[
 H*\delta=T_H(s)+T_H(L-s),\qquad T_J(y)=\int_y^\infty J(u)\,du
 \quad(y\ge0).
\]
The right side extends by even reflection of each tail about its own
endpoint to a function of bounded \(H^1(\mathbb R)\) norm, since
\(T_J(y)=O((1+y)^{-1})\), \(T_J'=-J\). Pair with \(\delta\):
Fourier inversion bounds the energy below by \(c\|\delta\|_{H^{-1}}^2\)
and duality bounds it above by \(C\|\delta\|_{H^{-1}}\).
Fourier inversion here is valid for finite measures since
\(\widehat H\) is integrable. Similarly convolution with any \(J\)
maps \(H^{-1}\) boundedly to \(H^1\) by its finite second derivative.
Thus the \(\delta,\delta\) term on expanding the left of (1) is
\(O(B)\), using multiplication on \(H^1\) by \(F\) extended constantly
past the endpoints.

The \(m,m\) term is \(j_0\int_I F-j_2(f(0)+f(1))\log L+O(B)\):
subtract the two tails and use \(T_J(y)=j_2/y+O(y^{-3})\) for
\(y\ge1\), replacing \(F\) by its endpoint value at cost \(O(B)\).
Each mixed term is \(j_0\int F\,d\delta+O(B)\).
For \(\delta\) on the first variable this follows from the same tail
extension and duality. For the other placement the difference involves
\[
 W(s)=\int_I J(s-t)(F(t)-F(s))\,dt .
\]
On \(I\), both \(W\) and its a.e. derivative are bounded by
\(CB\log(2L)/L\), by the first derivative bound and the Lipschitz
estimate. Extend exponentially from each endpoint to obtain \(H^1\)
norm \(O(B)\), as needed. Taking \(J=H\) first, the left side is
exactly \(8\int F\,d\rho\), whence
\(\int F\,d\delta=(13/8)(f(0)+f(1))\log L+O(B)\).
Substitution proves (1).

## Applying the expansion

Write \(r=\bar r+f\) with \(\int f=0\), \(\sigma^2=\int f^2\),
\(\bar r=\sqrt{1-\sigma^2}\), and \(F(s)=f(s/L)\).
Uniformly \(\|f\|_\infty+\operatorname{Lip}(f)\le C_A\sigma\).
Indeed \(f\) is the sum of a centered affine function of slope \(k\)
and \(g-b\). Normalize by \(|k|+b\) when positive. The normalized family
is uniformly bounded and Lipschitz; a uniformly convergent subsequence
with zero limiting variance would have zero limit, forcing both the
normalized endpoint difference \(k\) and negative endpoint average \(b\)
to vanish, a contradiction. In particular \(\sigma\to0\) on the
sequences in question.

Use the probability \((1-3F)d\rho/N\), \(N=M-3\int F\,d\rho\);
it is positive for small \(\sigma\). In the upper integral multiplied
by \(N^2\), expand each equal-radius step at radius one. Write \(P\)
for the mean of \(F\) at that step's two cuts. Then
\(a-1=P-\sigma^2/2+O(\sigma^4)\).
Through degree two the step flux is
\[
 H_j+K_j P-\tfrac12\sigma^2 K_j+Q_j P^2,
\]
where subscripts denote individual summands without \(p_j\).
The integrated remainder including the weight expansion is
\(O_A(L\sigma^3)\): derivatives through order three for
\(1/2\le a\le3/2\) are \(O((1+(l/j)^2)^{-1})\) by the explicit
formula, and their weighted majorant is \(O((1+l^2)^{-1})\).
Use the unit-interval mass bound on \(\rho\).

In the linear term the affine part of \(F\) averages over steps to
\((F(s)+F(t))/2\) exactly. For the concave part the total error in
making the same replacement is \(O_A(b)\), not \(O_A(b\log L)\).
Indeed, if \(\kappa\) is the negative distributional second derivative
of \(g(s/L)\) inside \(I\), then \(\kappa(I^\circ)\le2Ab/L\).
The departure from the chord on a pair interval of length \(l\) is
at most \(l\) times its interior curvature mass, by integrating the
slope drop. For each curvature point and \(n\le l<n+1\), the
\(\rho\otimes\rho\) mass of pairs straddling it is \(O(n+1)\):
the left point lies within \(n+1\) and the right lies in a unit
interval given the left. Thus summing the weighted errors costs
\(O(\kappa(I^\circ)\sum_{n=0}^{\lfloor L\rfloor}(n+1)^2/(1+n^2))\).
Symmetry now gives the linear flux integral as (1) with \(J=K\).
The centered affine part integrates to zero exactly by reflection,
so apply (1) only to \(g-b\), whose endpoint sum is \(-2b\).
The result is \(-52b\log L+O_A(b)\).

Subtract \(C_L N^2\) from the weighted integral. The constant and
linear weight terms cancel exactly by \(H*\rho=8=C_L M\); the remaining
normalization term \(-9C_L(\int F\,d\rho)^2\) can be discarded.
In quadratic products replace \(P,F(t)\) by \(F(s)\), at cost
\(O_A(\sigma^2\log(2L))\) by the Lipschitz bound, integrating
\(C_A\sigma^2 l/[L(1+l^2)]\) against the pair law. The quadratic
integrand after averaging steps is then
\[
 F(s)^2(Q-6K+9H)(s-t)-\tfrac12\sigma^2 K(s-t).
\]
By (1) this contributes
\((24-144+72-12)L\sigma^2+O_A(\sigma^2\log(2L))\).
Altogether
\[
 N^2(C(D)-C_L)\le
 -52b\log L+O_A(b)-60L\sigma^2+
 O_A(\sigma^2\log(2L)+L\sigma^3).
\]
For nonconstant profiles \(\sigma>0\), and both error groups are
absorbed along any proposed violating sequence, even when \(b=0\)
or the deformation is arbitrarily small. This contradiction proves
the strict assertion. For constant radius the unweighted cylinder
trial gives the comparison directly.
