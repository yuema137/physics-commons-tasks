# Odd-order gap opening in the symmetric barrier billiard

Use exactly the mixed rectangle, ordered eigenvalues and two-term unfolding in [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5793). We vary the barrier length, not independent phases. Here is a finite-cutoff result towards the small-spacing question (Milestone 3), **not** a semi-Poisson law or a uniform level-repulsion estimate.

**Theorem.** Fix any $a,b>0$. For all but countably many $h\in(0,a)$ the entire mixed spectrum is simple. More precisely, at an interior length $h_0$ suppose the eigenvalue $\lambda$ has multiplicity $m\ge2$. There are distinct integers
$$
 0\le j_1<\cdots<j_m
$$
given by the successive leading angular indices of its eigenspace at the switch. There are real analytic eigenvalue branches through the cluster with
$$
 \Lambda_i(h_0+t)=\lambda+C_i t^{2j_i+1}+O(t^{2j_i+2}),\qquad C_i>0.       \tag{1}
$$
In particular the ordering reverses. The smallest internal unfolded gap is comparable on **both** sides to $|t|^{2j_{m-1}+1}$, not $|t|^{2j_m+1}$.

On any compact interval $I\Subset(0,a)$ with positive length there is a constant $C_I$ (also depending on the rectangle) such that for every sufficiently large **fixed** $K$,
$$
 \left|\{h\in I:F_{a,b,h;K}(s)>0\}\right|
 \le C_{I,K}\,s^{1/[C_I(1+K)]},\qquad 0<s<1.                         \tag{2}
$$
The same upper bound applies to the integral of $F$ over $I$. For the first $N$ ordered levels instead of a frequency cutoff there is an exact sublevel exponent: if there are collisions among them on $I$, use the largest vanishing order of any included adjacent gap on the incident sides of the collisions. Calling this integer $p$, the measure of lengths with minimum gap at most $s$ is $\asymp s^{1/p}$ as $s\downarrow0$. If none occur the measure is eventually zero. The restriction to incident sides accommodates an endpoint of $I$ or a cluster straddling index $N$.

The perturbation perspective is related to [moving mixed boundary conditions](https://arxiv.org/abs/1804.10569) and [multiple eigenvalue splitting by capacity](https://arxiv.org/abs/2110.04602). Here the change is at an existing flat Dirichlet–Neumann junction. The one-dimensionality of **each** angular mode is essential. We prove the comparison for all orders directly; an additive error of the order of the largest shift would not resolve the small gaps.

## The tip filtration

Write $V$ for the form space at $h_0$ and $q(u,v)=\int\nabla u\cdot\nabla v$ for its Hilbert inner product (Poincaré applies). Let $E$ be the real eigenspace. In a half disk centered at the switch, use angle zero on the Neumann ray and $\pi$ on the Dirichlet ray. The angular basis is $\cos((j+1/2)\theta)$, $j\ge0$. Projecting the weak equation onto each mode gives the radial Bessel equation; finite energy excludes the singular solution. Thus the radial factor in mode $j$ is a constant times
$$
 r^\nu\sum_{\ell\ge0}
 \frac{(-\lambda r^2/4)^\ell}{\ell!(\nu+1)\cdots(\nu+\ell)},
 \qquad \nu=j+1/2 .
$$
For a small fixed radius the series after $r^\nu$ is uniformly between $1/2$ and $3/2$ for all modes. Parseval on such a circle gives geometric convergence on smaller disks, also after one differentiation away from zero with the corresponding power loss. No nonzero eigenfunction vanishes in the disk by interior unique continuation. Successive elimination of the first nonzero coefficients on $E$ therefore gives an $L^2$-orthonormal basis $u_i$ with distinct increasing first indices $j_i$: take the orthogonal complement of the kernel of each first nonzero functional in the remaining space. Set $\nu_i=j_i+1/2$ and denote the nonzero leading coefficients by $b_i$.

## Relative control of every shift

For $t>0$ let $V_t\subset V$ impose the extra zero trace on the segment of length $t$ to the right of the switch. Write $P_t$ for its $q$-orthogonal projector, $Q_t=1-P_t$. For $u=\sum a_i u_i$,
$$
 q(Q_tu,Q_tu)\asymp\sum_i |a_i|^2 t^{2\nu_i}.                         \tag{3}
$$
Indeed $Q_tu$ minimizes energy among functions in $V$ with the prescribed trace of $u$ on that segment. Cutting off each $u_i$ at $2t$ with a cutoff equal to one through $t$ gives the upper bound by the tip expansion. On the half disk of radius $t$, trace and Poincaré with the left radius Dirichlet bound the squared boundary norm on the right radius divided by $t$ by a constant times the energy, by rescaling. The rescaled traces $t^{-\nu_i}u_i(tx,0)$ in tip coordinates converge in $L^2(0,1)$ to $b_i x^{\nu_i}$. Their Gram matrix is uniformly positive for small $t$ by linear independence. This proves the lower bound uniformly in the coefficients.

Define the compact positive self-adjoint $T$ on $(V,q)$ by $q(Tu,v)=(u,v)_{L^2}$. Then $S_t=P_tTP_t$ has nonzero eigenvalues the reciprocal perturbed eigenvalues. We have $Q_t\to0$ strongly: functions vanishing near the switch are dense by truncating to bounded functions and applying a radial logarithmic cutoff zero inside $\epsilon^2$ and one outside $\epsilon$ (gradient energy $O(1/|\log\epsilon|)$). Hence $\|TQ_t\|\to0$ by compactness and $S_t\to T$ in norm.

Let $\mu=1/\lambda$ and $\Pi_t$ be the spectral projection of $S_t$ onto a fixed small isolating interval about $\mu$, of rank $m$ for small $t$. For $u\in E$,
$$
 (S_t-\mu)P_tu=-P_tTQ_tu,\qquad
 \|(1-\Pi_t)P_tu\|_q\le o(1)\|Q_tu\|_q
$$
by the fixed spectral gap to the complement. Also
$$
 q((\mu-S_t)P_tu,P_tu)=\mu\|Q_tu\|_q^2-q(TQ_tu,Q_tu).
$$
The last term is $o(1)\|Q_tu\|_q^2$. Projecting both arguments to the cluster changes this identity by only $o(1)\|Q_tu\|_q^2$, since the two spectral subspaces are orthogonal and invariant. The map $\Pi_tP_t:E\to\operatorname{ran}\Pi_t$ tends to the identity on $E$ and is an isomorphism onto that range. Min–max and (3) now compare the decreasingly ordered shifts $\mu-\mu_i(t)$ in the cluster to $t^{2\nu_i}$ separately. Taking reciprocals preserves comparability for the positive Laplace eigenvalue shifts.

For two-sided analyticity pull the rectangle back by $(x,y)\mapsto(x+t\chi(x),y)$ with $\chi$ smooth, supported strictly inside $(0,a)$ and one near $h_0$. Both the energy and mass forms on $V$ are analytic in $t$, with the energy uniformly coercive. In the $q$ metric conjugate the mass operator by the inverse square root of the energy operator, analytic by its binomial series near identity. The resulting compact self-adjoint family has analytic local eigenvalue branches at the nonzero cluster by Rellich's theorem (equivalently restrict by the analytic finite-rank spectral projection and orthonormalize). Distinct comparable powers for $t>0$ force the Taylor orders and positive coefficients in (1). No continuation of the small-segment estimate to negative lengths is needed.

The derivative of the unfolding is positive throughout the spectrum: $\sqrt{\lambda_1}\ge\pi\sqrt{a^{-2}+(2b)^{-2}}>1/a+1/b>(b+h)/(ab)$ by comparison to a fully Neumann top. At a common $h$ the unfolded gap is the raw gap times
$$
 \frac{ab}{4\pi}-\frac{b+h}{2\pi(\sqrt{\lambda_i}+\sqrt{\lambda_{i+1}})} .
$$
Thus every pair in the cluster has gap order the lesser of its two branch orders. For fixed $N$, the collision set among the first $N$ levels is closed on $I$ by continuity and isolated by (1), hence finite. Taking countable exhaustions proves simplicity as stated. Taking sublevel lengths on the finitely many incident half intervals proves the fixed-$N$ assertion.

## A linear frequency bound on the orders

We include details to ensure that the geometric exponent in (2) need not scale like the number of levels. For a normalized eigenfunction of frequency $\kappa=\sqrt\lambda$ and leading index $j$, we show $j\le C_I(1+\kappa)$ uniformly for $h_0\in I$.

Choose a fixed $r>0$ so the half disk of radius $8r$ at the switch misses all corners and other sides for every such length. In the half disk of radius $r$ the squared mass is at least $\exp[-C_I(1+\kappa)]$. To see this, if at least half the mass is already there we are done. Otherwise cover the closed rectangle outside that disk by a bounded number of balls of radius $\rho=r/100$ centered in this complement; one captures a fixed positive mass. Join its center to the point vertically $r/2$ below the tip by a chain of steps of length at most $\rho$ staying at least $r/2$ from the tip. One may descend to the horizontal line at depth $2r$ (or ascend from below), move horizontally and then ascend. The number of steps is bounded uniformly.

At each center extend $u$ across straight sides by odd or even reflection, according to the boundary condition, in radius $4\rho$; at a corner the two reflections commute. The extensions agree on consecutive overlaps by the same reflection rule, since no reflected patch reaches the switch. The function $u(x,y)e^{\kappa z}$ is harmonic there in three variables. Its $L^2$ norm on a ball of radius $4\rho$ centered at height zero is at most $C e^{4\rho\kappa}$ by reflection and normalization. Its initial norm on radius $2\rho$ is bounded below by a positive constant by integrating over the captured planar ball and $0<z<\rho$. At each next center the radius-$3\rho$ ball contains the preceding radius-$2\rho$ ball. Log convexity of harmonic ball norms in log radius (orthogonal homogeneous expansion) at $2\rho,3\rho,4\rho$ propagates a lower bound $e^{-C(1+\kappa)}$ in the smaller ball after the bounded chain. Removing the exponential factor at the final center yields the claimed planar lower bound.

If $\nu=j+1/2>4r\kappa$, every nonzero radial coefficient $f$ has order $\alpha\ge\nu$ and after sign choice is positive with $xf'(x)/f(x)\ge\alpha/2$ for $0<x\le2r$. Indeed the logarithmic derivative $p$ starts at $\alpha$ and satisfies $xp'=\alpha^2-\kappa^2x^2-p^2$, strictly positive at the proposed lower barrier. This also prevents a first zero. Parseval and $|f(x)|\le 2^{-\nu/2}|f(2x)|$ give mass in radius $r$ at most $2^{-\nu}/4$ times mass in radius $2r$. Comparison with the lower bound proves the linear estimate; the other case is immediate.

Finally the number of levels below $K^2$ is bounded uniformly in $h$ by the corresponding count for a Neumann top. Retain this many levels. Their frequencies are $O_{a,b}(1+K)$ uniformly by comparison with the fully Dirichlet rectangle and elementary rectangular lattice counting. The fixed-index result with the linear order bound proves (2). Its prefactor is not controlled as $K$ grows and its power deteriorates. In particular neither simplicity nor (2) rules out a positive limiting density of very small nonzero gaps.
