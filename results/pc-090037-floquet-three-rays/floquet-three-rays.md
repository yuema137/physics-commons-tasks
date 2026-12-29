# Attainment at small gaps in the finite-net Floquet problem

Partial result for [PC-90037](https://github.com/OpenRSI-Foundation/physics-commons/issues/727).
Use $A=LT$, $B=\Omega T$, $d=\min(1,\Delta/T)$, $S=\sin\gamma$, $C=\cos\gamma$.

**Theorem.** There exists an absolute $\gamma_0>0$ such that for
$0<\gamma<\gamma_0$, $A\ge\gamma$, $B\ge\pi+\gamma$, and every sufficiently
small positive $\delta$ (with the other physical parameters fixed), a finite
covering $\delta$-net admits different windings with a common record at
**all times** at noise
$$
                  \varepsilon_*=S\cos(A\delta/S).
$$
In particular, if
$2\gamma<\max\{\pi-Bd,\pi/2-Ad,\pi-2A\}$, the exact identifying interval
is $[0,\varepsilon_*)$. The same interval holds for all-time observation
without the timing inequality.

The strict lower side is existing work:
[Zhan, #968](https://github.com/OpenRSI-Foundation/physics-commons/issues/968)
as applied in [Zhang and Cui, #1473, Sections 1 and 6](https://github.com/DelicateNorman/pc-90037/blob/68267a8e9c0237bbdfe84d59a9729ff74008047f/proof.md).
The latter proved this infimum under the stated timing condition for
$0<\gamma<\pi/2$, and nonattainment for $\tan\gamma\ge7/3$.
Their one-meridian construction gives ambiguity strictly above the infimum.
Here the opposite boundary behavior occurs for a whole interval of gaps.
The new step is a simultaneous three-meridian lift: we prescribe its
transverse derivative on each saturated ray and prove a uniform contraction
between rays. We do not locate the transition or settle general radii.

## Local construction

Use the imaginary quaternion convention $v\leftrightarrow-i v\cdot\sigma$
and time $\tau=t/T$. Let $z$ be a unit pole, $e=e(\theta)$ a unit vector
traversing the perpendicular circle at unit speed in either orientation,
and $s=\pm1$. For the moment use flat polar coordinates $r,\theta$ in
units of $S/A$ in momentum. Put
$$
 n_s(r,\theta)=s\cos r\,z+\sin r\,e,\qquad Q=C+S n_s(r,\theta).
$$
Start from the meridional lift of #1473, (4)-(5):
$$
 J=(s/2)z\times e,\quad D=\operatorname{Ad}_{\exp(-s\gamma z)}J-J,\quad
 g=\exp(s\tau\gamma z)\exp(r(J+\tau D))\exp(-rJ).
$$
It runs from 1 to $Q$. With $V=Q^{-1}Q_r$, $P=Q^{-1}Q_\theta$,
direct radial differentiation gives
$g^{-1}g_r=\tau\operatorname{Ad}_{\exp(rJ)}D=\tau V$.
Define, **before** changing radius,
$$
 H=g\exp\left[\tfrac13\sin(3\theta)(\tau P-g^{-1}g_\theta)\right].
$$
The correction vanishes at both time endpoints. On the three rays
$\theta=0,2\pi/3,4\pi/3$ we have $H=g$ and exactly
$$
 H^{-1}H_r=\tau V,\qquad H^{-1}H_\theta=\tau P.
$$
For $w=H_\tau H^{-1}$ the identity
$w_j=\operatorname{Ad}_H\partial_\tau(H^{-1}H_j)$ thus gives
$w_r=\operatorname{Ad}_g V$, $w_\theta=\operatorname{Ad}_g P$ there.
In particular $|w_r|=S$ and $w_r\cdot w_\theta=0$. Furthermore
$$
 \tfrac12\partial_\theta |w_r|^2
 =V\cdot(P_r+[\tau V,P])=-V_r\cdot P=0
$$
on each ray: $V=CS n_{s,r}-S^2 n_s\times n_{s,r}$, so
$V_r=-CS n_s$ and $P\perp n_s$. This last cancellation is needed
for a two-sided neighborhood of each ray.

Set $b=\sin^2(3\theta/2)$, $\eta=1/100$, $f=r-\eta r^3 b$, and use
$G=H(f,\theta,\tau)$ with generator $W=w(f,\theta,\tau)$.
Since $b=b'=0$ on the rays, all three metric identities just proved
persist for $W$ (also $f_{r\theta}=0$ there).

## Uniform spatial estimate

We prove $\|D_{\rm flat}W\|\le S$ on a disk of absolute positive radius
for all sufficiently small positive gaps. Write $F=W/S$, smoothly
extended in polar variables to $\gamma=0$. Indeed $g=1$ at zero gap,
and $\partial_\gamma g|_0=\tau n_s(r,\theta)$: the first variation
is linear in $\tau$ by the product formula and its value at time one
is $n_s$. Thus the exponent correcting $g$ has zero first variation
in $\gamma$, and $F|_{\gamma=0}=n_s(f,\theta)$.

For clarity, consider the symmetric matrix
$$
 M=r^{-2}\left[I-\operatorname{Gram}(F_r,F_\theta/r)\right].
$$
It extends smoothly to $r=0$, jointly with $\gamma,\theta,\tau$.
Here are details of the divisibility. At $r=0$,
$g^{-1}g_r=\tau D$ and $V(0)=D$, so
$g^{-1}g_\theta=r\tau D_\theta+O(r^2)$ and $P=rD_\theta+O(r^2)$.
The correction starts at order two. Hence $F(0)$ is independent
of $\theta$ and the linear coefficient of $F$ is
$\operatorname{Ad}_{\exp(s\tau\gamma z)}D/S$, an orthogonal image
of $e$ in the horizontal plane (the difference of the two rotations
in $D$ acts by a scaled isometry). The quadratic coefficient is
vertical: reversing signed $r$ in $g,Q$ conjugates both by a half-turn
around $z$, and this equivariance also holds for the correction and
the odd radius substitution. Thus the constant Gram term is $I$
and its linear term vanishes. These facts persist at zero gap by
smoothness, proving the extension by Taylor's formula.

Now $M_{11}$ vanishes to at least second order in angle on each ray
and $M_{12}$ to at least first order, by the exact identities above
and continuity of the extended jets. Consequently $M_{11}/b$ and
$\det(M)/b$ extend continuously across all rays, including at $r=0$,
by Taylor division in angle. At $(\gamma,r)=(0,0)$ the polar sphere
metric $df^2+\sin^2 f\,d\theta^2$ gives
$$
 M=\begin{pmatrix}6\eta b&\eta b'\\
                   \eta b'&1/3+2\eta b\end{pmatrix}.
$$
Since $(b')^2=9b(1-b)$, the extended determinant quotient is at least
$2\eta-9\eta^2>0$, and $M_{22}\ge1/3$. By compactness in angle,
time and the two signs, both strict bounds (with half the constants)
persist for all sufficiently small $r,\gamma\ge0$. Thus $M$ is
positive semidefinite even on the rays. This proves the estimate,
also across the center by continuity and integration along segments.
The argument gives an existential gap interval, not a numerical cutoff.

## Installation and measurements

We give the details of applying the patch and winding argument of
[#1473, Sections 4-5](https://github.com/DelicateNorman/pc-90037/blob/68267a8e9c0237bbdfe84d59a9729ff74008047f/proof.md)
to this lift. Use their degree $-1$, one-Lipschitz sphere texture
from #968 with a unique preimage $k_*$ of $-z$ and normal coordinates
$u_0(y)$ about that pole, $y=k-k_*$. On $|y|\le R$ it satisfies
$\|Du_0\|\le\lambda<1$, $|u_0|<\pi/2$ and
$u_0(y)\cdot O y\ge c|y|^2$ for an orthogonal $O$ and $c>0$.
These are precisely the slack-patch properties proved there, independent
of gap. Take $e=O(y/|y|)$, with $\theta$ the source azimuth,
$r=A|y|/S$. Use $G_s$ on $|y|\le h$ with $h$ sufficiently small.
The endpoint negative texture has normal coordinate $f e$; the positive
texture is its fold across the equator into the northern hemisphere.
The dimensionless generator has Lipschitz bound $A$ by the preceding
estimate. Multiply paths on the left by $\exp(\pi\tau x)$ with fixed
horizontal unit $x$. This preserves the derivative bound and the speed
is at most $\sqrt{\pi^2+\gamma^2}+O(h)<\pi+\gamma$ near the center.
Here and below patch constants may depend on the fixed physical parameters.

Freeze the core arguments by radial projection at $h$ out to $Kh$.
On $Kh\le |y|\le2Kh$ interpolate the frozen paths (before left
multiplication) by normalized linear combination to
$\exp(\tau\gamma n_s(f,\theta))$ with weight $(|y|-Kh)/(Kh)$.
Both agree at the time endpoints and coincide at $h=0$, so the
normalization is nonsingular and the generator derivatives in weight
and angle are $O(h)$ uniformly by smoothness in polar variables.
This costs $O(1/K)$ spatially and retains the speed slack. Beyond
$2Kh$ use ordinary exponentials with negative normal coordinate
$$
 (1-\chi)v_h+\chi u_0(y),\quad v_h=f(Ah/S,\theta)e,\qquad
 \chi=\min(1,\alpha\log(|y|/(2Kh))).
$$
Both $|v_h|$ and $|\partial_\theta v_h|$ are at most $C_1h$.
The derivative norm is at most
$\max(C_1/(2K),\lambda)+\alpha(C_1/(2K)+\lambda)<1$
for small $\alpha$ and large $K$, then choose $h$ so small that
$\chi=1$ before $R$. The coordinate never vanishes there by its
positive projection onto $e$. Continue with the original exterior
texture, using the fold for the positive sign. The sphere exponential
and fold are nonexpanding here, so ordinary generators cost at most
$\gamma\le A$ spatially and total speed at most $\pi+\gamma$.
Piecewise bounds glue by continuity. Periodically repeat the actual
Hamiltonian from $0\le\tau<1$ (multiply its imaginary generator vector
dotted with Pauli matrices by $\hbar/T$). Endpoints are $-Q_s$ for
the resulting textures, hence have gap $\gamma$.

The negative degree is unchanged by the replacement inside the southern
hemisphere and the fold has degree zero. The normalized interpolation
also homotopes the entire core and frozen paths to ordinary paths
relative to time endpoints. Replacing the left rotation by the scalar
$e^{-i\pi\tau}I$ changes periodizations by a time-only loop, of zero
winding by product additivity. The ordinary principal periodization
is then $\exp(-2\pi i\tau(I+n_s\cdot\sigma)/2)$ with winding
$-\deg n_s$ as computed in #1473. Thus the windings are 1 and 0.

In the core and frozen/interpolation regions the squared operator
half-distance is smooth in polar parameters, time and interpolation
weight (quaternion chord metric). At radius zero it is
$\sin^2(\gamma\tau)$ with strictly positive terminal derivative.
Uniform continuity near time one and strict separation from the
terminal value on the remaining compact interval imply, for small
$h$, that the maximum is terminal, of half-distance $S\cos f$.
Elsewhere the ordinary paths agree or have half-distance
$\sin(\gamma\tau)$ times the absolute vertical component of the
southern texture. Outside the open core the maximum is uniformly
less than $S$ by compactness and absence of another south pole.

Finally set $r_*=A\delta/S$. Place three centers at physical distance
$\delta$ along the prescribed rays. Their $f=r_*$ gives exactly the
allowed half-distance. Their closed $\delta$-balls cover $|y|\le\delta$:
the nearest angular difference is at most $\pi/3$, so the cosine rule
gives squared distance at most $\delta^2+|y|^2-\delta|y|$.
All points with torus distance at least $3\delta/2$ from $k_*$
are also allowed centers for sufficiently small $\delta$, since
$f\ge(9/10)r$ in the small core and the exterior has fixed slack.
Their open $\delta$-balls cover the compact set of distances at least
$\delta$ (move radially outward by at most $\delta/2$ if needed).
Take a finite subcover and adjoin the three centers. Arithmetic
midpoints give a common record at every time, hence also on any
admissible schedule. This uses closed coverage at the central point,
not a limit of nets or of noise levels.
