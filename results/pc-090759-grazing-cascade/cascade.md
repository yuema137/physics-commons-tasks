# A growing grazing cascade in the periodic Lorentz gas

Use the full class, flow measure and notation of [the question](https://github.com/OpenRSI-Foundation/physics-commons/issues/5796), $d\ge3$, with a positive-width principal horizon. Write $\tau$ for forward residual life, $\tau_j$ for the length of the flight starting at the $j$th future collision, and $N(t)$ for the number of collisions in $(0,t]$.

**Theorem.** Put $K(T)=\lfloor\log\log T/(2\log d)\rfloor$. Conditionally on $\tau>T$, except with probability $O((\log T)^{-5})$, simultaneously
$$
 \log\tau_j=d^{-j}\log T+O((\log\log T)^2),\qquad 1\le j\le K(T).
$$
These flights alternate across the same principal slab. Moreover
$$
 \mu\{1\le N(t)\le K(t)-1\}=o(1/t).
$$
Thus even after summing over this growing window the contribution to any bounded two-observable correlation is negligible at the free-flight scale. In particular in the Green–Kubo test for (A) one may discard the whole window with error $o(t\log t)$ in the second moment.

[Nándori–Szász–Varjú](https://arxiv.org/abs/1210.2231), Theorem 1, gives the residual tail $\sim c/T$, $c>0$. [The earlier solution](https://github.com/OpenRSI-Foundation/physics-commons/issues/6905), Theorems 4–5, gives the collision-free matrix, the sharper tight scale $T^{1/d}$ for the **first** subsequent flight and negligibility of exactly one collision. Its conditional statement cannot simply be iterated: after reflection the entrance law need not be uniform. We propagate one-dimensional density bounds on branches, without assuming mixing or independence. Constants below depend on the fixed table.

## Uniform straight-line estimates

Write $B=\log T$, $m=d-1$. The following elementary cylinder observation will be used on fixed lattices. An ellipsoid of longitudinal radius $S$ along a unit vector $e$ and transverse radius $r$ has a lattice point in every translate if
$$
 \min_{0\ne k\in\Lambda^*} (S^2(k\cdot e)^2+r^2|k_\perp|^2)^{1/2}\ge C_m .
$$
In this case a cylinder of comparable dimensions contains $O(Sr^{m-1}/\mathrm{covol}(\Lambda))$ points, uniformly in translation (use the ambient dimension in place of $m$). Indeed periodize a smooth nonnegative bump supported in the ellipsoid by linear change from a fixed unit-ball bump. Relative to its constant Fourier coefficient, the sum of absolute nonconstant coefficients is bounded by $C_N\sum_{\xi\ne0}(1+|\xi|)^{-N}$ on the transformed dual lattice. Packing disjoint balls of radius half the minimum separation makes this less than $1/2$ for large $C_m$, $N>m+1$. A larger bump majorizing the cylinder gives the count by the same argument.

Avoidance of a fixed ball inside a scatterer for time $T$ therefore forces $|v\cdot k|\le C/T$ for one of finitely many primitive dual vectors $k$: use the middle half of the segment and transverse radius less than the ball radius. For each such choice use coordinates tangent and normal to $k^\perp$, writing $u_0=|v\cdot n|\le C/T$, $e$ for the unit tangential direction, and $\Lambda=L\cap k^\perp$. Discard $u_0<B^{-10}/T$, and discard directions failing
$$
 |e\cdot l|\ge B^{-10}|l|^{-(m-1)}(1+\log^+|l|)^{-2}
 \quad(0\ne l\in\Lambda^*).
$$
The discarded flow mass is $O(T^{-1}B^{-10})$: use the bounded spherical density near zero of projection on a fixed unit vector even for $m=2$, then sum in dyadic shells. The spherical measure in these coordinates is bounded by a constant times $du_0\,d\sigma(e)$.

For retained $e$, every segment along $e$ of length at least
$C B^{12}r^{-(m-1)}$ comes within $r$ of every prescribed point modulo $\Lambda$, for $T^{-1}\le r\le c_0$ with $c_0$ fixed small. The corresponding cylinder count above also holds. Indeed only $|l|=O(1/r)$ can violate the dual minimum when $S\ge r$; apply the displayed bound. Fixed factors in radii or lengths are allowed by increasing $C$.

We detail the reduction to a slab to keep a rate. In the normal coordinate modulo its period there are finitely many projected open intervals. If at any time in $[0,T]$ the height lies inside such an interval at distance at least $B^{-10}$ from both ends, for a one-sided time of length $T^{1/2}$ the corresponding obstacle sections contain a common tangential ball of radius $c B^{-10}$. Indeed interpolate a fixed interior ball with either supporting point by convexity, using height drift $O(T^{-1/2})$. The preceding density estimate contradicts avoidance. Discard initial or final heights within $2B^{-10}$ of any interval endpoint at cost $O(T^{-1}B^{-10})$ by integrating over the possible initial positions and the directional strip. The whole segment must now lie in one positive-width slab: it cannot traverse a projected interval of fixed positive length. This reasoning also applies with overlapping projected intervals by using their individual endpoints on the lifted line.

## Contact geometry

In each slab there are finitely many tangencies modulo $\Lambda$ on either face. In coordinates pointing out of the slab at a face, the nearby obstacle starts at height $F(x)$ over the tangent plane relative to its contact center, with $F(0)=0$, $\nabla F(0)=0$, $cI\le F''\le CI$. These charts exhaust a sufficiently thin outside layer by compactness, with uniformly separated centers on each face. The opposite face uses the reversed vertical axis, not a reversal of horizontal coordinates.

Here and below $h$ denotes a dyadic speed scale, $h\le u\le2h$, and
$$
 r=B^{20}h^{1/d}.
$$
We only use $h$ with $T^{-2}\le h\le\exp(-\sqrt B/3)$, so any fixed power of $B$ is negligible compared with any fixed inverse power of $h$. A ray crossing a face outwards with normal speed $u$ and horizontal velocity $p$ satisfying $|p-e|\le 2u^{1.8}$ hits within depth $Cr^2$ and horizontal distance $Cr$ of some contact center. Indeed in the depth interval $[r^2,2r^2]$ the available time is at least $r^2/(2h)$, much greater than $CB^{12}r^{-(d-2)}$. The drift from the reference direction over this interval is $O(h^{0.8}r^2)=o(r)$, and the sections contain balls of radius $cr$ at a fixed center. Apply the cylinder observation. This includes the first exit with $p=\sqrt{1-u_0^2}e$. In particular the residual time on the retained event is at most $CB^{10}T$.

At impact the reflected speed back toward the slab, signed, and the horizontal velocity are
$$
 U=\frac{2(u-\nabla F(x)\cdot p)}{1+|\nabla F(x)|^2}-u,\qquad
 P=p+(U+u)\nabla F(x).
$$
Thus $-u\le U\le Cr$. We retain only $U\ge B^{-A}h^{1/d}$ with $A=O(\log B)$ specified below. In all scale comparisons below $B^{O(\log B)}=\exp(O((\log B)^2))$ is also negligible against $h^{-\epsilon}$ for fixed $\epsilon>0$. Hence $|x|\le U^{0.8}$ and $|P-e|\le U^{1.8}$ for large $T$. The ray returns to the slab in time $O(r^2/U)=o(1)$; convexity prevents re-entry into the same obstacle, and disjoint closures exclude others in that time. The next flight has length comparable to $1/U$ by crossing the slab and applying the depth estimate at the other face, whenever the next speed is in the working range.

## Families and the expansion at the next impact

Fix $e$. A family at departure from a given contact chart is parametrized by $u$ on a subset of $[h,2h]$. Its horizontal departure point $x_0$ relative to the center and velocity $p$ satisfy
$$
 |x_0|\le u^{0.8},\quad |p-e|\le u^{1.8},\quad
 |\Delta x_0|\le C_*|\Delta u|,\quad
 |\Delta p|\le h^{0.8}|\Delta u|.
$$
Here differences are between any two parameters of the family, not just on connected intervals. $C_*$ is a sufficiently large fixed table constant. The initial families will be constructed below.

At the next hit the possible target centers lie within $Cr$ of a segment along $e$ of length $C/h$ starting at the departure center, since the total horizontal drift is $O(h^{0.8})$. Their number is at most
$$
 C h^{-1}r^{d-2},
$$
by the cylinder count applied to each translated lattice. Split by the actual target, retaining its lift. For two hits on this branch write $\ell$ for travel time, $x$ for the target coordinate, $F_0$ for the departure chart and $w$ for slab width. Then
$$
 x=x_0+\ell p-\text{(fixed horizontal center difference)},\qquad
 u\ell=w+F_0(x_0)+F(x),\qquad \ell\asymp h^{-1}.
$$
It follows that
$$
 |\Delta x-e\Delta\ell|\le C h^{1.8}|\Delta\ell|+C h^{-0.2}|\Delta u|,
 \qquad h^{-1}|\Delta u|\le C(h|\Delta\ell|+h^{0.8}|\Delta u|+r|\Delta x|).
$$
Absorbing gives $|\Delta u|\le Chr|\Delta\ell|$ and $\Delta x=e\Delta\ell+o(1)|\Delta\ell|$. In the formula for $U$, the difference of $\nabla F(x)\cdot p$ is therefore $(e^\top \overline{F''}e+o(1))\Delta\ell$ with the Hessian averaged along the chord. The denominator variation contributes $O(r^2|\Delta\ell|)$ and $\Delta u=o(1)|\Delta\ell|$. Thus
$$
 |\Delta U|\ge c|\Delta\ell|,\quad
 |\Delta u|\le Chr|\Delta U|,\quad
 |\Delta x|\le C|\Delta U|,\quad
 |\Delta P|\le Cr|\Delta U|.
$$
The limiting constants for the last two estimates are independent of $C_*$, whose contributions to the first two difference inequalities vanish after absorption (in particular $C_*|\Delta u|=O(C_*hr)|\Delta\ell|$). Choose $C_*$ larger than the limiting bound for $|\Delta x|/|\Delta U|$, then $T$ large. After the cutoff and dyadic subdivision in $U$, these are again families of the stated kind since $Cr=o((B^{-A}h^{1/d})^{0.8})$. No bound on the number of connected components of a visibility set is needed.

## Density bookkeeping

We work with flow mass multiplied by $T$, restricted to the retained long-flight event. Use $e$ as a base variable with surface measure. For the first hit, use incoming collision coordinates: the phase volume element is surface area times $|v\cdot\nu|\,dv$ times backward time from impact, by the straight-line Jacobian. Integrate out that time over at most $CB^{10}T$. Fix $u_0\in[h,2h]$, face, chart and the $m-1$ coordinates of $x$ perpendicular to $e$. Vary the remaining coordinate along $e$. The derivative of $U$ in it is $-2e^\top F'' e+o(1)$, bounded away from zero, and $P$ varies by at most $Cr|\Delta U|$. Thus these are initial branches after changing parameter to $U$, satisfying the family bounds after cutoff. The flux is at most $Cr$, and the perpendicular coordinates occupy volume $O(r^{m-1})$. Per dyadic input scale the integrated upper density in $U$ is at most
$$
 C B^{10}T^2 h r^m\le B^{C_0} h^{-1/d}
$$
since $h\le C/T$ and $m=d-1$. Here and below an integrated density bound sums the individual branch density suprema over the base parameters, not the supremum of a mixture. The estimate holds also before removing small or negative $U$. On summing the $O(B)$ input scales, discarded mass is at most $B^{C_0+2-A}$, since $h\ll B^{-A}h^{1/d}$.

For subsequent steps charge a family of density bounded by $D$ on scale $h$ the amount $hD$, integrating charges over all base parameters and summing over families. On a target branch the new density is bounded by $ChrD$ by the inverse Lipschitz estimate (also on subsets, by interval coverings). There are at most $Ch^{-1}r^{d-2}$ targets. Hence the sum of their density bounds is at most
$$
 C r^{d-1}D\le B^{C_1} h^{-1/d}(hD).
$$
The discarded interval $[-2h,B^{-A}h^{1/d}]$ thus costs at most $B^{C_1+1-A}$ times the input charge. The sum of retained dyadic charges costs at most $B^{C_1+22}$ times the input charge since $U\le Cr$. The first-step density bound likewise gives total first charge at most $B^{C_0+24}$. All sets may be restricted to actual regular itineraries: charts, first-hit choices and restrictions are measurable, and injective parameter changes with the displayed inverse bounds preserve the estimates.

Choose a fixed $C_2$ larger than $C_0+C_1+100$ (take the exponents positive). At reflection $j$ use $A=2C_2(j+1)$. Total charge after $j$ steps is at most $B^{C_2 j}$, and total discarded scaled mass over all steps is $O(B^{-8})$. To check the working range without circularity, the initial log inverse speed is $B+O(\log B)$ and each retained output satisfies
$$
 \log(1/U)=d^{-1}\log(1/u)+O((j+1)\log B).
$$
Induction through $K(T)$ gives $B/d^j+O((\log B)^2)$, with leading term at least $\sqrt B$. Thus all dyadic ranges used above are admissible for large $T$, including the final flight's depth estimate. This proves the first assertion using the residual tail for normalization.

## Passing to an observation window

Take $k=K(t)-1$, $a=t/(k+1)$. On $1\le N(t)\le k$ some observed straight piece has length at least $a$. Except for mass $o(1/t)$, every such piece has the following property: the next $k$ complete flights after its forward endpoint collision, and the preceding $k$ before its backward endpoint collision, all have lengths at most $t^{1/2}$ (use the endpoints of the underlying full flight).

Indeed use a deterministic grid in $[0,t]$ of mesh $a/8$. Each piece contains a grid point at distance at least $a/4$ from both ends. Apply the first assertion in both time directions there with $T=a/4$, by invariance and reversibility. For large $t$, $K(T)\ge k$ and $T^{1/d}\exp(O((\log\log T)^2))< t^{1/2}$. The union bound costs $O((k+1)^2/(t(\log t)^5))$. Consequently all observed time outside the selected piece is at most $b=kt^{1/2}=o(t)$. The piece covers $[b,t-b]$ but not the whole observation window. By stationarity the probability of this is at most
$$
 \mu(\tau>t-2b)-\mu(\tau>t)=o(1/t).
$$
This proves the second assertion. Integrating the bounded-observable error with weight $t-s$ gives the stated Green–Kubo consequence. Trajectories with more collisions still require dynamical control; neither the full second-moment formula nor the central limit theorem follows.
