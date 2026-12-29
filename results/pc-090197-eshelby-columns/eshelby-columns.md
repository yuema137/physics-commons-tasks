# Directional convexity and a converse obstacle theorem for single-loading Eshelby inclusions

This is a partial result for [PC-90197](https://github.com/OpenRSI-Foundation/physics-commons/issues/2021). Use its assumptions, translate the volume centroid to zero, and write $x=(y,z)$ with $z$ along $e$. Set $\rho=1_\Omega$, $N=(-\Delta)^{-1}\rho$ with kernel $1/(4\pi|x|)$, and $M=\int_\Omega yz\,dx$ (a two-vector).

**Theorem.** For every loading ratio $t=a\mu/((\lambda+\mu)d)$, uniform strain implies:

1. Every line parallel to $e$ meets $\Omega$ in an interval or the empty set. There are $0<q<1$ and $b\in\mathbb R^2$ such that
   $$G=N+qz^2/2-zb\cdot y$$
   is convex on every such line, with $G_z=0$ throughout $\overline\Omega$.
2. $M=0$, $b=0$, and reflection symmetry across $z=0$ are equivalent. More precisely, for $\rho^*(y,z)=\rho(y,-z)$,
   $$4b\cdot M\ \ge\ \int_{\mathbb R^3}|\nabla(-\Delta)^{-1}(\rho-\rho^*)|^2\,dx.$$
3. If the body is axisymmetric about $e$ and its closure misses the axis, then it is necessarily the interior of the coincidence set of the **global** Newtonian obstacle
   $$\psi=C+B\log r-(1-q)r^2/4-qz^2/2,\qquad r=|y|,\quad B>0.$$
   In particular the three interior coefficients determine the entire body uniquely, with no thinness, cross-section symmetry or exterior comparison assumption.

### What changes

[Song, PCR-5268](https://github.com/OpenRSI-Foundation/physics-commons/issues/5268) proves full rigidity for $t\ge1/2$ or $t\le-1$ **without** extra symmetry. [Zhang and Cui, PCR-2398](https://github.com/OpenRSI-Foundation/physics-commons/issues/2398) treat local stability. [Qian, PCR-2429, Theorems 3A–C](https://github.com/QingyunQian/OpenProblemHunter/blob/d8bca21f79502c7c02894e30fcd553efc87777c1/problems/PC-090197-eshelby-global-rigidity/proof.md) obtains rotational symmetry under further conditions in sign regimes, derives the interior logarithmic form, constructs examples for the weaker potential condition by an obstacle problem, and analyzes thin tori. Construction does not imply necessity of that global obstacle.

In the gap $-1<t<1/2$, including uniaxial loading, the theorem rules out all bodies with split axial fibers, and all vertically asymmetric bodies having $e$ as a principal inertia axis, even with three unequal principal moments. For arbitrary thick axisymmetric rings it answers the converse question: there are no additional non-obstacle candidates. It does **not** show that these candidates meet or violate the remaining elasticity equation.

### Reduction

We use only the necessary condition $N_z=-qz+b\cdot y$ in $\Omega$ (the potential reduction in Qian, Lemma 1.1). Indeed constant strain gives affine displacement there by the distributional identity expressing second derivatives through first derivatives of strain. Inverting the Navier symbol gives
$$u=-\mu^{-1}S\nabla N+\frac{\lambda+\mu}{\mu(\lambda+2\mu)}\nabla(-\Delta)^{-2}(-S:D^2\rho).$$
Taking the curl gives constant horizontal derivatives of $N_z$ since $d\ne0$; taking divergence gives $(\lambda+2\mu)\operatorname{div}u=a\rho-dN_{zz}$. Connectedness gives a single affine function, its constant term vanishing by antisymmetry of the integral kernel of $N_z$ and centering. Plancherel gives $q$ as the average of $\xi_3^2/|\xi|^2$ against $|\widehat\rho|^2$, hence strictly between zero and one.

### A boundary minimum argument

Write $F=G_z$. Then $F$ is continuous, zero on $\overline\Omega$, harmonic off it, and $\Delta F=-\partial_z\rho$. We show $F_z\ge0$ outside. We give the regularity details because a pointwise normal jump cannot simply be assumed at a Lipschitz corner.

First $F$ is globally Lipschitz. On any ball $D$ of radius $s$ the root mean square oscillation of $D^2N$ about its mean is universally bounded: split the density at $2D$. For the near part use the $L^2$ multiplier bound for $D^2(-\Delta)^{-1}$ and $\|1_{2D}\rho\|_2\le |2D|^{1/2}$. For the far part the variation is at most a constant times $s\int_{2s}^\infty r^{-4}r^2\,dr$. Thus the same oscillation bound holds for $\nabla F$. On small boundary-centered balls a uniform fraction is interior by the Lipschitz property, and there $\nabla F=0$, so the mean itself is bounded. At exterior points distance $s$ from the boundary use harmonic averaging on the radius $s/2$ ball contained in the nearest boundary-centered radius $2s$ ball. Away from the boundary the bound is immediate. Since $F\in W^{1,2}_{\rm loc}$ and the boundary is null, this bounds the weak gradient everywhere in the essential sense.

There are no bounded exterior components: on one, $F$ would vanish by the maximum principle. In a small boundary chart adjoining it, $F$ would thus vanish on both sides, forcing $\partial_z\rho=0$ there. Hence the outward normal has $n_z=0$ almost everywhere on that component's boundary, contradicting the divergence theorem applied to $ze_3$. Here each chart has a connected exterior side, so the component itself has Lipschitz boundary.

Suppose the exterior infimum of $F_z$ is $m<0$. It cannot occur inside the exterior by harmonicity and the limit $q$ at infinity. Take a minimizing sequence $x_j$ with distances $s_j\to0$ and nearest boundary points $p_j$. Pass to a subsequence in one fixed Lipschitz graph chart. Dilate about $p_j$ by $1/s_j$, keeping the physical vertical direction fixed. The graphs converge locally uniformly along a subsequence to an entire Lipschitz graph, and $F(p_j+s_j X)/s_j$ converges locally uniformly to a Lipschitz $f$. The rescaled indicators converge locally in $L^1$ to the indicator of the interior side $U$. Thus
$$f=0\ \text{on }\overline U,\qquad \Delta f=-\partial_z1_U.$$
On the connected exterior side derivatives converge locally by harmonicity. The limiting rescaled $x_j$ is at distance one from the graph, so $f_z$ attains its minimum $m$ there and is identically $m$ on that side.

Now blow up this limiting pair once more at any differentiability point of the graph (Rademacher). The same compactness gives an interior half-space with outward unit normal $n$ and a Lipschitz function zero inside and harmonic outside with exterior vertical derivative $m$. Odd reflection of the exterior restriction across the plane is entire harmonic and Lipschitz, hence linear. The actual two-sided limit is therefore $k(n\cdot X)_+$. Its distributional Laplacian is $k$ times surface measure, while $-\partial_z1_{\{n\cdot X<0\}}$ is $n_z$ times that measure. Thus $m=kn_z=n_z^2\ge0$, a contradiction.

Consequently $F_z>0$ in the exterior by the strong minimum principle. Continuity and vanishing on the closed body give monotonicity on each vertical line, hence convexity of $G$. Between two interior points on a fiber no exterior point is possible. Perturb both endpoints by the same small vector: the resulting segments still lie in $\overline\Omega$, so the original segment lies in $\operatorname{int}\overline\Omega=\Omega$.

### Reflection

Every occupied point minimizes $G$ on its fiber. Reflection preserves fiber mass, so $\int G(\rho^*-\rho)\ge0$. The quadratic term cancels and the mixed term contributes $2b\cdot M$. The Newtonian term is minus half the stated Dirichlet integral by reflection invariance and polarization. This proves the estimate. If either vector vanishes then the indicators agree almost everywhere, hence the Lipschitz domains agree. Conversely symmetry gives $M=0$ and oddness of $N_z$ gives $b=0$.

### Necessity of the toroidal obstacle

Axial symmetry gives $b=0$, hence reflection and interval fibers. The projection in $r$ is an interval $(l,h)$ with $l>0$, and the body consists of $l<r<h$, $|z|<H(r)$ for a positive measurable height. Inside, integrating $N_z=-qz$ and using $\Delta N=-1$ gives exactly $\psi$. At a global maximum of $N$ on the closed body (by exterior harmonicity), $\nabla N=0$ by $C^1$ regularity, giving $B=(1-q)r^2/2>0$ as in Qian.

The gap $N-\psi$ is even and vertically convex, so it suffices to check the midplane. There it vanishes on $[l,h]$ with zero radial derivative at both ends. For $0<r<l$ or $r>h$, integration over each occupied vertical interval gives
$$N_{zz}(y,0)=-\frac1{2\pi}\int_{l<|v|<h}\frac{H(|v|)}{(|y-v|^2+H(|v|)^2)^{3/2}}\,dv<0.$$
Thus for $g(r)=(N-\psi)(r,0)$,
$$ (rg')'=r(1-q-N_{zz}(y,0))>0.$$
Integration from the adjacent endpoint gives $g>0$ on both complementary intervals. This establishes global majorization (set $\psi=-\infty$ on the axis). No exterior point can be a contact since the vertical derivative of the gap is strictly increasing in the exterior and zero at the midplane; an exterior point off that plane has strictly larger gap than at the plane.

Finally $N$ is a nonnegative superharmonic majorant, harmonic off the contact set and vanishing at infinity. Every other nonnegative superharmonic majorant dominates it on the contact set and hence everywhere by exterior comparison, using $N\to0$ at infinity. Therefore it is the least such majorant and its coincidence set is exactly $\overline\Omega$. This proves uniqueness and the asserted converse, not full ellipsoid rigidity.
