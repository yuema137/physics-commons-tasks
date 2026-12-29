# Critical conditional kinetic energy at molecular density zeros

Consider the neutral spin-$1/2$ Coulomb problem in [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/7724). The following results apply to each normalized ground state separately, including arbitrary complex superpositions within a degenerate eigenspace. Write $X=\mathbb R^3\setminus\{R_A\}$, $Z=\{\rho=0\}$, and use the Hilbert space $\mathcal H$ of all spins and the remaining $N-1$ position variables. Put
$$
F(x)=\sqrt N\,\Psi(x,\cdot),\quad \rho=\|F\|^2,\qquad
\Phi=F/\|F\|,\qquad v=\tfrac12\|\nabla_x\Phi\|^2
$$
on the positive set. Values of $v$ on $Z$ are immaterial. We use the full conditional kinetic term, without projecting out a complex phase.

**Theorem.**

1. $Z$ has Hausdorff dimension at most one. Off the nuclei it is locally a real analytic set of dimension at most one.
2. At every $x_0\in Z\cap X$ the density has initial form $Q_{2k}(h)=\|P_k(h)\|^2$, where $P_k$ is a nonzero homogeneous harmonic $\mathcal H$-valued polynomial of degree $k\ge1$. There is a quantitative obstruction
$$
\liminf_{r\downarrow0}\frac1r\int_{r<|x-x_0|<2r}v(x)\,dx
\ \ge\ \frac{2\pi k(k+1)}{2k+1}. \tag{1}
$$
In particular $v$ is neither locally $L^{3/2}$ at $x_0$ nor locally Kato there.
3. At such a zero, $v$ belongs to weak $L^{3/2}$ on some neighborhood **if and only if** $Q_{2k}$ is strictly positive on the unit sphere. Thus local weak $L^{3/2}$ permits only isolated zeros there. For a rank-one quadratic initial form the left side of (1) is infinite.

In particular $\rho>0$ everywhere on $X$ if and only if $v\in L^{3/2}_{\mathrm{loc}}(X)$. This is a partial result: we do not prove this integrability unconditionally, exclude all isolated or curve zeros, or infer individual nuclear positivity.

**Relation to previous work.** The [earlier submission, Theorems 3 and 5](https://github.com/DavetheSlayer/physics-commons-solutions/blob/83529e29fc07672ccad850be2fafdc8d9285e63d/pc-90885/proof.md) motivates the non-separation argument and the harmonic initial form. See [its review discussion](https://github.com/OpenRSI-Foundation/physics-commons/issues/8596). We give the necessary non-separation argument directly and use twisted Hilbert-space analyticity rather than integrating a pointwise Taylor remainder across moving Coulomb collisions. The dimension bound, scale-invariant estimate and weak endpoint characterization below do not follow from the formal inverse-square profile on regular directions alone. Compare [Fournais et al.](https://arxiv.org/abs/math-ph/0608022) on atomic spherical averages.

## 1. No two-dimensional stratum

The map $F$ is continuous into $\mathcal H$ by $H^2_x(\mathcal H)$ embedding. On $X$ the density is real analytic by the molecular analyticity theorem (see [Jecko, Theorem 1.1](https://arxiv.org/abs/0904.0221)). It is not identically zero since its integral is $N$. Thus $Z$ has measure zero.

The open positive set is connected. Otherwise let $U$ be a component, with another nonempty open component outside it. Restrict $\Psi$ to $U^N$ by zero extension. To justify the gradient rule without assuming boundary smoothness, first note that at every $x\in\partial U$, $F(x)=0$ in $\mathcal H$, and the same holds with any electron distinguished by antisymmetry. On almost every coordinate line in the distinguished three-space, the Hilbert-valued slice is locally absolutely continuous with this continuous representative. Its restriction by ${\bf1}_U$ has derivative ${\bf1}_U\partial_i F$: integrate by parts on the component intervals, with zero endpoint terms, and sum by local integrability. In the many-body derivative in one electron, the other indicators are bounded multipliers independent of that electron. This proves the full gradient rule, also for the complementary restriction. Both parts are antisymmetric, and both are nonzero since no eigenfunction can vanish on an open product box: off the collision sets spin components are analytic on a connected configuration space, the removed sets having codimension three. The form and norm split additively, so both parts minimize the ground-state quotient. But either part is then an eigenfunction vanishing on an open box, impossible. Removing finitely many nuclei from the positive open set leaves it path connected.

Suppose $Z\cap X$ has dimension two. By the regular-stratum theorem for real analytic sets (equivalently a locally finite Whitney stratification), there is a small ball in which it is just a smooth sheet. Cross the sheet once transversely and join the endpoints by a path in $X\setminus Z$. This gives a smooth loop after smoothing away from the crossing, meeting $Z$ only there. It bounds a smooth disk map into $X$: the complement of finitely many points in three-space is simply connected, or cone the loop to a generic point and smooth the cone near its tip. Approximate the map in $C^1$ on the closed disk by a polynomial map $p$ (smooth extension and polynomial approximation with first derivatives). Its image still misses the nuclei and its boundary still crosses the sheet transversely just once, by compactness away from the crossing.

Now $\rho\circ p$ is a nontrivial real analytic function on a neighborhood of the disk. Its zero set at the crossing is a single smooth arc transverse to the circle, because the sheet itself has a local defining submersion transverse to the boundary map, irrespective of the multiplicity of $\rho$. All interior zeros are isolated or have even local valence by [Espín Buendía and Jiménez López, Theorem 3.1](https://doi.org/10.12785/amis/090517). This compact zero set in the closed disk is a finite graph with possible isolated points: branch vertices and isolated points cannot accumulate by the local star description, and after cutting out small stars the remaining compact one-manifold with boundary has finitely many components. Exactly one vertex has odd valence, a contradiction. The analytic stratification therefore has dimension at most one; a countable cover and the finite nuclear set give the Hausdorff assertion.

## 2. Leading harmonic map in the correct norm

Fix $x_0\in X$. We use the stronger intermediate result in [Jecko, equations (1.7), (2.10)–(2.12) and the analyticity proof in Section 2](https://arxiv.org/abs/0904.0221): locally there are unitaries $U_x$ on the remaining variables, $U_{x_0}=I$, such that $G(x)=U_xF(x)$ is analytic with values in the remaining-variable $H^2$. The argument applies componentwise to the finitely many spins; multiplying the eigenvalue equation by two merely changes scalar coefficients. The twist is a smooth change of variables with square-root Jacobian. Its inverse varies strongly continuously on $L^2$, with first $x$ derivatives bounded locally from $H^1$ to $L^2$ by the chain rule. In the transformed equation the principal pure $x$ part is $-\Delta_x$; all other terms have at most one $x$ derivative with analytic operator coefficients from the remaining-variable $H^2$ to $L^2$.

At a zero the first nonzero Taylor term of $G$ is $P_k$, $k\ge1$, since $\|G\|^2=\rho$ cannot vanish on a neighborhood. The degree $k-2$ equation gives $\Delta P_k=0$ (automatic for $k=1$). Consequently
$$
\rho(x_0+h)=\|P_k(h)\|^2+O(|h|^{2k+1}),\qquad
r^{-k}F(x_0+r y)\longrightarrow P_k(y)
$$
in the second assertion uniformly in $L^2$ of the remaining variables for $1\le|y|\le2$. Indeed strong continuity is uniform on the compact image of the leading polynomial there. Also $\|\nabla F(x_0+h)\|=O(|h|^{k-1})$ by the derivative bound for the inverse twist. In particular $v$ is locally bounded off the zeros in $X$.

## 3. Annular energy and the strong endpoint

On $\mathcal A=\{1<|y|<2\}$ put $\Phi_r(y)=\Phi(x_0+ry)$ and $P=P_k$. The fields converge strongly in every finite $L^p(\mathcal A;\mathcal H)$ to $U(y)=P(y)/\|P(y)\|$ by bounded convergence, since the polynomial zero set is null. View $\mathcal H$ as a real Hilbert space in scalar products.

Whenever the classical gradients off the zeros are in $L^p$ on the annulus, $p\ge1$, they are also weak gradients there. Indeed projections of the scaled zero set onto coordinate two-planes have area zero by Section 1. Almost every coordinate line avoids it; integration by parts on such lines and Fubini suffice.

If the liminf in (1) is finite, pass to a sequence realizing it. The scaled energies are $\tfrac12\int_{\mathcal A}\|\nabla\Phi_r\|^2$, so weak lower semicontinuity gives at least $\tfrac12\int_{\mathcal A}\|\nabla U\|^2$. By homogeneity this equals $\tfrac12\int_{S^2}\|\nabla_S U\|^2\,dS$, and the angular map is in $H^1$ by polar slicing. On the sphere put $p=\|P\|$. Testing $-\Delta_S P=k(k+1)P$ against $U$ gives
$$
\int_{S^2}p\|\nabla_S U\|^2\,dS=k(k+1)\int_{S^2}p\,dS,
$$
because $P=pU$ and $\langle U,\partial U\rangle=0$ almost everywhere. The spherical harmonic addition formula and Cauchy–Schwarz on the $2k+1$ Hilbert-valued coefficients imply
$$
\|p\|_\infty^2\le\frac{2k+1}{4\pi}\int p^2\,dS
\le\frac{2k+1}{4\pi}\|p\|_\infty\int p\,dS .
$$
Combining proves (1). Local $L^{3/2}$ would make its left side zero by Hölder and absolute continuity. The Kato integral with kernel $|x-x_0|^{-1}$ diverges by summing disjoint dyadic annuli. If $Q_2$ has rank one, $U$ is a fixed unit vector times the sign of a nonzero real linear form, not $H^1$ across its equator. The finite-liminf alternative is then impossible.

## 4. Weak endpoint

If $Q_{2k}$ has no zero on the sphere, Section 2 gives $\|F\|\ge c|h|^k$ and $v\le C|h|^{-2}$ nearby, proving sufficiency. Conversely suppose $v$ is weak $L^{3/2}$ nearby. Then $\|\nabla\Phi_r\|$ has uniformly bounded weak $L^3$ norm on $\mathcal A$ by scaling. It is uniformly in $L^p$ for $2<p<3$. The coordinate-line argument and weak compactness imply $U\in W^{1,p}(\mathcal A;\mathcal H)$, hence its angular map is in $W^{1,p}(S^2)$ by slicing. It takes values in a finite-dimensional real space spanned by the coefficients of $P$, so it has a continuous representative by the two-dimensional Sobolev embedding.

If $P$ vanishes at a direction $\omega$, its first nonzero term in geodesic normal coordinates there is a homogeneous harmonic vector polynomial $T$ of positive degree in two variables, by the spherical eigen-equation. Along each ray with $T(\theta)\ne0$ the continuous representative must tend to $T(\theta)/\|T(\theta)\|$, since it equals the smooth quotient wherever $P\ne0$. All these limits would have to coincide. But then $T$ would have nonzero circle mean, contradicting harmonicity. This proves necessity without assuming any rank or regularity of the tangent zero cone.
