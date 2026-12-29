# Infinite index from open flux tubes in barotropic magnetic stars

Partial result for [Mingzhe Li's PC-846](https://github.com/OpenRSI-Foundation/physics-commons/issues/8). I use the stated moving-interface Hessian, with the exterior vacuum allowed to respond.

**Result.** In the axisymmetric free-function consequence (14) of [Huai-Ming Yu and Qingyun Qian, submission 3688](https://github.com/OpenRSI-Foundation/physics-commons/issues/3688), for sufficiently small tolerance, every sufficiently high azimuthal frequency has a smooth negative Cowling trial, at each fixed nonzero equilibrium. In fact the local interior density derivative bound there can be dropped. In particular this holds for their exact mixed family with toroidal field nonzero on the poloidal neutral circle, for all sufficiently small nonzero amplitudes $\epsilon,\tau$. Their [proof, Sections 6.4 and 7](https://github.com/hmyuuu/OP/blob/283828d3793aa735ea6339e7f3f4a56d495af222/problems/PC-000846-magnetized-star-mhd-instability/proof.md) gives respectively a band ending at $c_0/|\tau|$ and a lower count $c'/\sqrt{\eta}$, not unbounded frequencies at fixed twist. Their other family already has infinite index. The equilibrium construction and reference flux geometry are theirs.

The new mechanism works away from the neutral circle. A valley of mass per unit flux on **open** field lines suffices, without any smallness requirement on the closed-line toroidal field in the criterion itself. This does not cover all strong mixed fields, nor the general 3D conjecture.

## 1. Open-line criterion

Use an axisymmetric band away from the axis, foliated in a meridional section by regular arcs $u=\mathrm{const}$ meeting the surface transversely at both ends. Take $C^2$ coordinates $(u,s,\phi)$ with $0\le s\le1$ along each arc and $\phi$ the usual angle; write $dV=J\,du\,ds\,d\phi$, $J>0$. Suppose

$$
B=A\nabla u\times\nabla\phi,\qquad
(\operatorname{curl} B)\times B=4\pi\rho g(u)\nabla u,
\qquad A\ne0,\quad g>0
$$

with constant $A$ and continuous $g$. In particular $JB^s=\pm A$. Define

$$
w=J\rho,\quad M=\int_0^1 w\,ds,\quad
T=\int_0^1 J|B|^2/(4\pi)\,ds,\quad L=M'/M .
$$

If $M$ at an intermediate level is strictly below its values at two bracketing levels, the conclusion above follows. Indeed $M$ is positive and $C^1$. Its derivative assumes zero at an interior minimum and positive values to the right by the mean value theorem. Thus there is an interval where $0<L<gM/T$, by continuity and compactness. Fix a nonzero smooth real bump $f$ there.

For any integer $m>0$ use contravariant components with the common factor $e^{im\phi}$ suppressed:

$$
\xi^u=f,\qquad \xi^\phi=-(f'+Lf)/(im),\qquad
\xi^s=\frac f w\int_0^s (Lw-w_u)\,dt .
$$

The integral vanishes at both ends. Direct differentiation gives $\operatorname{div}(\rho\xi)=0$. For $Q=\operatorname{curl}(\xi\times B)$ the coordinate identity
$JQ^i=\partial_j[J(B^j\xi^i-B^i\xi^j)]$
gives $Q=Lf B$ with the phase restored: neither the longitudinal component nor any $u$ derivative of $\xi^\phi$ enters. Taking real parts, the volume contribution to twice the Cowling form is exactly

$$
\pi\int f^2(TL^2-gML)\,du<0.
$$

Indeed the current term is $-\xi\cdot((\operatorname{curl}B)\times Q)/(4\pi)$ for real fields. The density terms vanish. The exterior Neumann datum is $Lf(B\cdot n)\cos(m\phi)$, zero elsewhere. It has zero mean and tends weakly to zero in surface $L^2$, hence strongly in $H^{-1/2}$ by compactness. The decaying exterior harmonic gradient has $L^2$ norm bounded by a constant times this latter norm: test the weak equation with the potential, subtracting its mean on a fixed connected exterior collar in the boundary pairing, and use trace and Poincare there. Thus the positive exterior energy tends to zero, with no assertion of zero perturbed normal flux.

**Admissibility.** Near either end, with $d=s$ or $1-s$, physical vacuum and transversality give $w=d^{3/2}a$ with positive $C^1$ coefficient (divide the $C^2$ enthalpy by $d$ using its integral derivative). Integrating from the nearer end gives
$$
\xi^s/d=\pm f\,a(u,d)^{-1}\int_0^1 y^{3/2}(La-a_u)(u,d y)\,dy .
$$
Thus $\xi^s/d$ extends continuously and so does $\partial_s\xi^s=f(L-a_u/a)-\xi^s\partial_s\log w$. Approximate $\xi^s$ uniformly together with its $s$ derivative by smooth coefficients, by extension across the ends (odd reflection) and convolution. Approximate $\xi^\phi$ uniformly by smooth functions of $u$ only. Keep the common frequency and compact band support. These approximations give uniform convergence of $Q$ including its trace and of $\operatorname{div}\xi$; the latter uses no $u$ derivative of either approximated component. Hence $\delta\rho=-\rho\operatorname{div}\xi-\xi\cdot\nabla\rho$ and $\delta h=-(2/3)h\operatorname{div}\xi-\xi\cdot\nabla h$ converge uniformly, with zero limits in the interior. The resulting physical fields are $C^1$; extend and smooth in Cartesian coordinates in $C^1$, projecting back onto frequency $m$ by rotation averaging. The Hessian is continuous under this last approximation by the same formulas and exterior estimate. This produces actual smooth negative trials for each sufficiently large $m$. Distinct frequencies are orthogonal for the Cowling form by rotational invariance, including the Neumann solve. The gravitational correction is nonpositive on their whole span.

## 2. A certified valley

Use the spherical reference of Yu and Qian, Section 6.1. Measure density in central units and radius in units $(H_c/(4\pi\rho_c))^{1/2}$ with $G=K=1$. Up to positive constant scales the enthalpy $h$, density $z$, and flux $u$ are

$$
h'=-q/r^2,\quad q'=r^2z,\quad z=h_+^{3/2},\quad h(0)=1,\quad q(0)=0,
\quad u=p(r)\sin^2\theta,\quad
p=(j/r+r^2D)/3,\quad j=\int_0^r t^4z(t)\,dt,\quad D=\int_r^\infty tz(t)\,dt .
$$

Here $\theta$ is colatitude. The equatorial $p$ increases to a single maximum then decreases to the surface, as proved in their Section 6.1 by strict increase of $-rh'/h$ and comparison of $j/(r^5z)$ and $D/(r^2z)$. For an ascending radius $l$ with level below surface maximum, integrating $r^2\,dr\,d(\cos\theta)$ over both branches gives, up to one common positive factor,

$$
M(p(l))=\int_l^4\frac{r^2z(r)}{\sqrt{p(r)[p(r)-p(l)]}}\,dr .
$$

The attached `tube.py` (Python, python-flint 0.9.0, run `python -I tube.py`) proves the surface lies between 2 and 4, and gives these outward widened intervals:

| $l$ | $p(l)$ | $M$ |
|---|---|---|
| 1/4 | (0.0359,0.0360) | (4.0737,4.0752) |
| 3/4 | (0.2966,0.2968) | (4.0632,4.0645) |
| 3/2 | (0.8900,0.8902) | (4.1769,4.1788) |

Here are details of the enclosure. At $r=1/64$, $1-r^2/6\le h\le1$ by $z\le1$; use the resulting range of $z$ in the integrated equations for $h,q,j$. On each step of length $2^{-14}$ the hulls for $q,h$ follow from $0\le q'\le r^2$ and $h'=-q/r^2$. Use first-order Taylor with interval second derivatives over that step, valid even at the surface since $z$ is $C^1$. Integration by parts gives $D=q(4)/4-h(4)+h-q/r$ and $p'=(2rD-j/r^2)/3$.

For each $l$ the script checks positive initial slope and positive secant $S=(p(r)-p(l))/(r-l)$ all the way to 4, in particular at the surface. On the first cell use the derivative range; on a subsequent cell $[a,b]$, $S(r)$ is $S(a)$ plus $(r-a)/(r-l)$ times the difference between a cell derivative and $S(a)$. Integrate the enclosed $r^2z/\sqrt{pS}$ against the exact weight $2\,d\sqrt{r-l}$. Thus no singular endpoint is sampled or omitted. The inequalities are strict for three regular open levels and survive small perturbations.

## 3. Transfer to actual equilibria

Specifically assume Yu and Qian's (9), $I,k$ of class $C^1$, $I(0)=0$, axial flux zero, $\Omega\subset\{r<2a\}$ with $a$ now the dimensional reference radius, and

$$
\|\rho-\rho_0\|_{C^0(\mathbb R^3)}\le\eta,\qquad
|k(t)-k(0)|+|I(t)I'(t)|\le\eta |t|
$$

on the realized interior flux range. Densities are extended by zero. No interior $C^2$ closeness is required. Put $A=4\pi k(0)$, $v=\psi/R^2$ in cylindrical radius $R$. By their Section 7 five-dimensional Newton representation,

$$
v={\cal N}_5[4\pi\rho k(\psi)+{\bf1}_\Omega I(\psi)I'(\psi)/R^2].
$$

The source differs from $A\rho$ by at most $C\eta\|v\|_\infty$ on a fixed ball and vanishes outside. Absorption gives $\|v\|_\infty\le C|A|$; $A=0$ would force $\psi=I=0$. The integrable first derivative kernel therefore gives $u=\psi/A=P_0+O(\eta)$ in $C^1$ on the entire fixed ball, $P_0=R^2{\cal N}_5\rho_0$. Moreover $g(u)=Ak(Au)=A^2(1/(4\pi)+O(\eta))>0$.

To check the boundary rather than assume its convergence, take two fixed deep interior points of distinct reference flux, one axial. They and a joining path lie inside for small $\eta$. The difference of $h+\Phi$ between them tends to zero by density convergence, the Newton formula and reference hydrostatics. But it equals the integral of $g$ between their normalized levels, forcing $A^2=o(1)$. Consequently $\nabla h=-\nabla\Phi+g\nabla u=-\nabla\Phi_0+o(1)$ uniformly inside. Every ball of radius $a-\delta$ is eventually included; on $a/2\le r\le 2a$ the radial derivative inside is uniformly strictly negative since the reference enclosed mass is positive. Hence there is no radial reentry and the first exit converges uniformly to $a$ (start at $a-\delta$ with uniformly small enthalpy as $\delta\downarrow0$). The gradient estimate gives $C^1$ convergence of the boundary graphs.

The three levels of Section 2, restored to reference units, therefore belong to one regular transverse band. For detail, the reference arcs are joined across the equator by $p'(l)>0$, and at the surface the angular derivative is nonzero. Use a slightly wider compact reference band, with a smooth longitudinal coordinate from a product chart (flow a transverse field with $du_0(X)=1$ tangent to the surface at the ends, where $u_0=P_0$; the reference flux is at least $C^3$ there). Extend the chart slightly past the ends. In these coordinates replace $u_0$ by $u$ by monotone inversion, then straighten the two perturbed surface graphs by affine longitudinal rescaling. This gives $C^1$ convergence of charts and Jacobians in the sense that charts converge in $C^1$ and Jacobians uniformly. Individual charts are $C^2$ up to the boundary by interior-side flux regularity from $B$ and the surface regularity (use a local $C^2$ extension for inversion). Thus the three $M$ values converge by uniform density convergence. On every arc $I$ vanishes by continuous matching to the axisymmetric vacuum, where the toroidal component is zero by curl-freeness and axis regularity. Section 1 applies. In particular the Section 6 families satisfy these small-tolerance assumptions as both amplitudes tend to zero; no limit in either amplitude is taken when increasing the trial frequency.
