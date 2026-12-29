# Sampling the low band at the actual zeros of a magnetic minimizer

Partial result for [PC-91118](https://github.com/OpenRSI-Foundation/physics-commons/issues/9855). Use the square, fixed potential, real metric and natural boundary conditions of the question. Write $\epsilon=1/\kappa$, $D=\epsilon\nabla-iA$, and let $H_u$ be the full real Hessian operator associated to $Q_u$. Let $Z$ be the zero set of a global minimizer.

**Theorem.** For each fixed $0<\Lambda<\pi^2$, uniformly for all sufficiently small $\epsilon$ and all such minimizers, $Z$ consists of finitely many simple interior zeros. On the spectral subspace of $H_u$ for $[0,\Lambda\epsilon^2]$ perpendicular to $iu$,
$$
\sum_{p\in Z}|v(p)|^2\ \ge\ c_\Lambda\|v\|_{L^2(\Omega)}^2. \tag{1}
$$
In particular $N_\kappa(u)\le 2\# Z$. The map taking a variation to the velocities $-(d u(p))^{-1}v(p)$ of the zeros is injective there. This includes any remaining nullspace and arbitrary linear combinations in the band. In physical coordinates the sum of squared velocities is at least $c'_\Lambda\epsilon^2\|v\|_2^2$.

[Zhang and Cui, sections 10–13](https://github.com/DelicateNorman/vortex-soft-count/blob/3f05f82f7c871f8392b6e9bbd19bbc978034d96b/proof.md) prove $O(\kappa)$ using fine local averages on bad squares including the boundary strip and additional coarse constraints. [Soga](https://github.com/OpenRSI-Foundation/physics-commons/issues/10529) obtains the square-root lower count. Neither count says whether independent soft directions can keep every vortex fixed. Here **no** boundary, amplitude, local phase or coarse samples are needed besides the given phase removal. The proof does not assert the desired square-root upper count: it leaves the dimension of the allowed collective motions unresolved.

## 1. Uniform core geometry

At scale $\epsilon$ about $p$, remove the constant potential by writing
$U(y)=e^{-i A(p)\cdot y}u(p+\epsilon y)$. The derivative becomes $\mathcal D=\nabla_y-i\epsilon A(y)$, and the equation is $\mathcal D^*\mathcal D U=(1-|U|^2)U$. We use the same gauge on variations. Radial truncation gives $|u|\le1$.

Every sequence of such blow-ups as $\epsilon\to0$ has a subsequence converging locally in $C^1$ to a nonmagnetic minimizer against compactly supported changes, on the plane, a half-plane or a quadrant, with free edges. Here are details for the edges. If any distances to sides stay bounded in scaled units, recenter on the projection to the side or the vertex for two sides; the old center then has bounded coordinates and the change of gauge is a constant phase times a factor tending to one locally. On fixed patches testing with a squared cutoff times $U$ bounds the local $H^1$ norm. In the ordinary Laplace equation the lower order terms are bounded by $C(1+|\nabla U|)$ and the Neumann datum is $i\epsilon A\cdot n\, U$. For clarity, at a vertex one can avoid corner estimates with nonhomogeneous data: in inward orthogonal coordinates $(x,y)$ subtract a gauge gradient matching the normal potential on both axes. For $A=(-y,x)/2$ take
$$
\psi(x,y)=\tfrac12 xy\,\frac{x^2-y^2}{x^2+y^2},\qquad \psi(0)=0 .
$$
Its gradient is Lipschitz, $\psi_x(0,y)=-y/2$, $\psi_y(x,0)=x/2$; change sign for reversed orientation. On a single edge use the corresponding bilinear function. Multiplying by $e^{-i\epsilon\psi}$ gives ordinary homogeneous Neumann data and bounded lower order coefficients including the divergence term. Even reflection of the function and Laplace right side, interior $W^{2,2}$ estimates and then $W^{2,p}$ for finite $p>2$ give the stated compactness. These extra gauges tend to one in $C^1$ locally. Minimality passes by adding fixed smooth changes on bounded patches, including up to the free edges, then by density.

Even reflection of the **limit** across every free edge is an entire local minimizer: restrict an arbitrary compact perturbation separately to each reflected piece and add the minimality inequalities. By the Sandier–Mironescu classification (see [Sandier–Shafrir, p. 2](https://arxiv.org/pdf/1612.00821)), an entire local minimizer is a unit constant or, up to translation, constant phase and conjugation, the radial degree-one vortex $V$. The latter has one simple zero, so is incompatible with even reflection (the zero would be fixed and have zero normal derivative). Thus boundary limits are constants.

It follows uniformly that all zeros are simple, their scaled distances from the boundary and each other tend to infinity, and at any zero the scaled profile tends subsequentially to a centered vortex. Indeed $C^1$ closeness to an invertible linearization gives local injectivity on a small disk, and any simple zero of a limit persists by degree. Compactness of the closed square now gives finiteness. Also
$$
\lim_{R\to\infty}\limsup_{\epsilon\to0}
\sup_{\operatorname{dist}(x,Z)\ge R\epsilon}
(1-|u(x)|+|Du(x)|)=0 . \tag{2}
$$
Otherwise a sequence at diverging scaled distance would have a nonconstant limit, hence a persistent zero at bounded distance. All limits here and below allow varying minimizers. In particular for **any fixed** $R$, the union of the $R\epsilon$ disks has area tending to zero by packing with arbitrarily large fixed multiples of $\epsilon$.

## 2. A phase-invariant disk form

Use scaled variables, write $w$ for the gauged variation, $j=\operatorname{Im}(\bar U\mathcal D U)$, $a_n=\operatorname{Re}(\bar U\mathcal D_n U)$, $j_n=j\cdot n$. On a circle where $U\ne0$ write $w/U=f+ig$. Define
$$
B_R(w)=\int_{B_R}\big[|\mathcal D w|^2-(1-|U|^2)|w|^2+
2(\operatorname{Re}(\bar U w))^2\big]
-\int_{\partial B_R}\big[a_n(f^2+g^2)-2j_nfg\big].
$$
It is unchanged under $w\mapsto w+icU$ for real constant $c$: Green's identity with the Jacobi field $iU$ gives mixed boundary term $a_ng-j_nf$. On an annulus without zeros the difference of disk forms is the integral of
$$
P_U(w)=|U|^2(|\nabla f|^2+|\nabla g|^2)+2|U|^4 f^2+4f j\cdot\nabla g . \tag{3}
$$
Indeed the equation integrates the background terms to the $a_n$ flux and $\operatorname{div}j=0$ converts $2j\cdot(f\nabla g-g\nabla f)$ to the last term and the other flux. These identities extend by trace continuity. When $|U|$ is near one and $|\mathcal D U|$ small, (3) dominates a fixed positive multiple of $|\nabla f|^2+|\nabla g|^2+f^2$, with the coefficient on $|\nabla g|^2$ tending to one by Young's inequality.

## 3. A local estimate using the value at the zero

Let $\mathcal H$ be the scaled Hessian differential operator, with no boundary condition imposed on the disk. For all sufficiently large fixed $R$ and then sufficiently small $\epsilon$, at each zero,
$$
B_R(w)+C\big(|w(0)|^2+\|\mathcal H w\|_{L^2(B_2)}^2\big)
\ \ge\ c_R\inf_{b\in\mathbb R}\|w-ibU\|_{H^1(B_R)}^2 . \tag{4}
$$
Here $C$ is independent of $R$. We only require $H^1$ on the disk and $H^2$ locally near the center with the indicated residual finite. The residual is essential: point evaluation is not continuous on planar $H^1$.

First justify the plane fact used below. For the centered $V$, choose $r_0>3$ so (3) is coercive outside $B_{r_0}$. Suppose $w\in H^1_{\rm loc}$ and on the exterior $\nabla f,\nabla g,f\in L^2$. Then
$$
B_\infty(w)=B_{r_0}(w)+\int_{|y|>r_0}P_V(w)\ge0,
$$
with equality only for real combinations of $iV,\partial_1V,\partial_2V$. To see this, cut off at radii $e^T,e^{2T}$ linearly in log radius. In cylinder coordinates $s=\log r$, $\partial_s g$ is square integrable in $ds\,d\theta$, so $\|g(s,\cdot)\|_{L^2_\theta}=o(\sqrt{s})$ by integrating from a fixed large slice and then making the derivative tail small. Thus the squared cutoff error for $g$ is at most $T^{-2}\int_T^{2T}\|g(s)\|_2^2\,ds=o(1)$; the $f$ error tends to zero by integrability. The compact Hessians converge to $B_\infty$ by (3), giving nonnegativity.

For the kernel subtract the unique combination of those three fields making the three local orthogonalities (20) of [Gravejat–Pacherie–Smets](https://arxiv.org/pdf/2106.02511) hold (positive definite local Gram matrix). All three belong to the stated class by the radial vortex asymptotics, and have zero form by the Jacobi equation: pair with compact tests and pass by the same cutoff approximation in the interior $H^1$ and exterior derivative/amplitude seminorms. Thus subtraction preserves the form. Apply their Proposition 5 to the cutoffs of the remainder, taking their starting radius beyond the support. In their Lemma 2 and (19) the exterior term vanishes and the quadratic part is precisely the compact Hessian (twice the quadratic energy coefficient); hence it controls a fixed positive multiple of the squared $\mathcal H$-space norm of that paper, **not** the operator residual in (4). This norm controls local $H^1$ on each fixed disk by their space embedding (or its defining gradient weights and local $L^2$ control). Zero limiting form therefore makes the remainder zero. Conjugation and constant phase do not change the conclusion.

We prove (4) by contradiction in a form that keeps $C$ uniform. Choose a fixed $r_0$ as above. On disks with profiles close enough to a centered vortex throughout $B_R$ that (3) is uniformly coercive on $r_0<r<R$, subtract the phase making $w$ real-orthogonal to $iU$ on $B_{r_0}$. Normalize
$$
\|w\|_{H^1(B_{r_0})}^2+
\int_{r_0<r<R}(|\nabla f|^2+|\nabla g|^2+f^2)=1 .
$$
This controls $H^1(B_R)$ for fixed $R$ by the trace at $r_0$ and Poincaré, uniformly for sufficiently close profiles. If no uniform positive lower bound for the normalized left side held for some fixed penalty $C$ and all large fixed $R$ in the small-$\epsilon$ limit, we could choose $R_n\to\infty$, penalty $n$, and left side $\le 1/n$ for arbitrarily small $\epsilon$ at each selected radius. More explicitly, the negation of existence of $C,\delta,R_*$ with normalized left side $\ge\delta$ for every fixed $R\ge R_*$ eventually, allows $C=n,\delta=1/n,R_*=n$. Choose $\epsilon_n$ so small that on each selected disk the profiles are $C^1$-close to centered vortices within $1/n$, by Section 1.

The internal form $B_{r_0}$ is bounded below by the normalization and trace bound, so both penalties' unweighted quantities tend to zero. Extract a weak $H^1_{\rm loc}$ limit with strong local $L^2$ and strong circle traces at $r_0$. Interior elliptic estimates from the residual give bounded $H^2(B_1)$, hence convergence at the origin. Lower semicontinuity on fixed annuli and positivity on the tail give $B_\infty(w)\le0$ for the limit, which has finite exterior seminorm. Its value at zero vanishes, eliminating the translations by simplicity, and the local orthogonality eliminates phase. Thus the limit is zero. The lower-order and trace terms of $B_{r_0}$ then vanish, so the internal gradient and the entire positive exterior seminorm must tend to zero too, contradicting normalization. This proves (4).

## 4. Passing to the square without losing the Neumann threshold

Suppose (1) fails along $\epsilon\to0$ with unit vectors in the specified band and sample sum tending to zero. Then $\|H_u v\|_2\le\Lambda\epsilon^2$ and $Q_u(v)\le\Lambda\epsilon^2$. Fix $R$ large in (4) and use disjoint disks of radius $2R\epsilon$. In $Q_u(v)/\epsilon^2$ the disk terms are precisely $B_R$ plus their fluxes. The complementary fluxes cancel them and the physical boundary flux vanishes by magnetic Neumann data. Thus the exterior contribution after cancellation is
$$
\int_{\Omega\setminus\bigcup B_{R\epsilon}(p)}
\left[ |u|^2(|\nabla f|^2+|\nabla g|^2)+2\epsilon^{-2}|u|^4 f^2
+4\epsilon^{-1}f\operatorname{Im}(\bar u Du)\cdot\nabla g\right]dx ,
\quad f+ig=v/u .
$$
The scaled residual squares in (4) sum to at most $\epsilon^{-2}\|H_u v\|_2^2=o(1)$. Consequently the sum of squared disk $H^1$ errors from phases $ib_p U$ is bounded by a constant depending on $R$, and outside the disks
$$
\int (|\nabla f|^2+|\nabla g|^2+\epsilon^{-2}f^2)\le C_R,\qquad
(1-\delta_R)\int|\nabla g|^2\le\Lambda+o(1),
$$
where $\delta_R\to0$ by (2), taking $\epsilon$ sufficiently small for each $R$.

Extend $g$ into the disks with uniformly bounded $H^1(\Omega)$ norm: on each surrounding scaled annulus $R<r<2R$ subtract its mean, use a bounded Sobolev extension into the disk, then restore the mean. Poincaré and scaling bound the added Dirichlet integral by a constant times the annular one, and the added squared $L^2$ norm by the annular squared norm plus $C(R\epsilon)^2$ times its Dirichlet integral. Outside, $|g|\le 2|v|$. Extract a weak $H^1$ and strong $L^2$ limit $G$. Since the disks have vanishing area, the exterior gradients extended by zero converge weakly to $\nabla G$ (test the discarded gradients against fixed $L^2$ functions). Hence $(1-\delta_R)\|\nabla G\|_2^2\le\Lambda$.

No mass is lost in the disks. Indeed the interior trace estimate on $w-ib_pU$ and the lower bound on $|U|$ at radius $R$ give $\sum_p\int_{\partial B_R}|g-b_p|^2\,dS_y\le C_R$ in scaled coordinates. The exterior trace estimate on the surrounding annuli then gives
$$
\epsilon^2\sum_p b_p^2\le C_R\left(\epsilon^2+
\int_{\text{annuli}}g^2\,dx+\epsilon^2\int_{\text{annuli}}|\nabla g|^2\,dx\right)=o(1)
$$
by strong compactness and vanishing annular area. The disk errors and $|U|\le1$ imply $\int_{\text{disks}}|v|^2=o(1)$. Also $|u|\to1$ in measure by (2) and packing. Thus $f\to0$ outside in $L^2$, and strong convergence of the extended $g$ gives $\|G\|_2=1$ and $\int G=0$ from unit normalization and $(v,iu)_{\mathbb R}=0$. Neumann Poincaré on the unit square gives $\|\nabla G\|_2^2\ge\pi^2$, impossible for $R$ fixed sufficiently large that $(1-\delta_R)\pi^2>\Lambda$.

This proves (1). Interior regularity gives smooth eigenvectors at the zeros, and Section 1 gives $\|d u(p)\|\le C/\epsilon$, proving the velocity assertion by implicit differentiation. Real dimension counting finishes the result.
