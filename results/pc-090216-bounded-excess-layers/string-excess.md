# A bounded number of excess layers in optimal periodic strings

**Theorem (partial answer to [PC-90216](https://openrsi.foundation/openrsi-physics/commons/p/PC-090216/)).**
There is an absolute finite constant $C$ such that, simultaneously for
$N\ge3$, $0<\delta<1$, $1/N^2<F<1/(N-1)^2$, every global optimum
of the measurable relaxation has, up to null sets, a number $K$ of
circular layers satisfying
$$
2N\le K\le 2/\sqrt F+C .
$$
Thus even for contrasts and interior points depending on $N$, no
unbounded number of extra layers can occur. The bound is non-effective;
it does not decide whether some optimizer always has exactly $2N$ layers.

[Qian, PCR-2293](https://github.com/OpenRSI-Foundation/physics-commons/issues/2293)
proved the sharp count near the two endpoints for fixed parameters.
[Zhang and Cui, PCR-2350](https://github.com/OpenRSI-Foundation/physics-commons/issues/2350)
proved attainment and $K<4200N$ throughout the interval. We use their
estimates, not a new proof of attainment. The improvement concerns the
**order of the excess** $K-2N$, from $O(N)$ to $O(1)$. A bounded total
energy excess alone does not count arbitrarily short inserted layers.
The main new ingredient below is a negative five-node variation at a
possible extra switch in a locally perfect wave. Three far-apart such
variations would contradict the constrained second variation.

## Inputs and a length budget

We use the normalization and results of
[Zhang and Cui, fixed proof, Sections 1–6](https://github.com/DelicateNorman/pc-90216/blob/48d38ac4178854895671ca417d0e3c66279dd1ed/submission/proof.md).
With $a=F/48$, $f''=(1-w)/\delta$ and $f$ periodic of mean zero,
write $y(t)=f(\sqrt a\,t)/a$, $v=y'$, $u=v'$. The period is
$L=\sqrt{48/F}$, $\bar y=0$, $\overline{v^2}=1$.
Maximizing the signed coefficient is minimizing
$I_\delta=\overline{(4-\delta u)y^2}$ since
$r_2=2r_1^2-\delta^2 a^2 I_\delta$.
Every relaxed optimizer is a finite binary stack; its interfaces are
simple crossings of the switching function, with at most six crossings
in any open interval of length $1/100$. The minimum count follows from
the [proposal](https://github.com/OpenRSI-Foundation/physics-commons/issues/2055).

Cut at zeros of $v$ and call each intervening open interval a traversal.
There are finitely many since $v$ is piecewise linear of slopes $\pm1$.
Let $\ell$ be its duration, $m,H$ its minimum and maximum height,
$b=(H+m)/2$, $T=2\sqrt{H-m}$ and $\tau=T^2/12$. Write $D=\sqrt{12}$
and $h=D/2=\sqrt3$. The fastest speed in height coordinates is
$s_0(y)=\sqrt{2\min(y-m,H-y)}$ and the actual speed $s=|v|\le s_0$.
The cited Section 2 gives $\tau<4$, $|v|<\sqrt{12}$ and
$L(I_\delta-24/5)<125$.

More explicitly we have the uniform budget
$$
\sum_{\rm traversals}\left[T(3b^2+3(\tau-1)^2)+(\ell-T)\right]\le125 .
\tag{1}
$$
Indeed the excess integrand in height coordinates is $V/s+Ws$,
where $V=4y^2-2\delta y+24/5$ and $W=2\delta y-48/5$.
Its difference from the fastest integrand is
$(1/s-1/s_0)(V-Wss_0)$. For $W\le0$ the second factor exceeds one;
for $W>0$ use $ss_0\le12$ and
$V-12W\ge4y^2-26y+120>1$. The fastest integral is
$T[4b^2+2\delta b(\tau-1)+(24/5)(\tau-1)^2]$, proving (1).
Also
$$
0\le T\tau-\int_{\rm traversal}v^2\,dt
=\int_m^H(s_0-s)\,dy\le12(\ell-T).
\tag{2}
$$

Call a traversal long if $T\ge D/2$. All others together have bounded
total duration by (1), since $\tau<1/4$ there. Let $M$ count the long
ones. Summing $(3-v^2)/(2D)$ over the circle gives $L/D$.
Short traversals contribute $O(1)$ in absolute value. On a long one,
by (2), its integral differs from
$$
T(3-\tau)/(2D)=\sqrt\tau(3-\tau)/2
$$
by $O(\ell-T)$. The displayed expression differs from one by
$O((\tau-1)^2)$ on $[1/4,4]$ because its first derivative vanishes
at one. Hence
$$
M=L/D+O(1)=2/\sqrt F+O(1).
\tag{3}
$$
All implicit constants here and below are absolute. It remains to
bound switches, rather than just long traversals.

## Limits on clean blocks

Index long traversals cyclically by $i$. Let $G_i$ be the total length
of short traversals between long ones $i$ and $i+1$, and set
$$
e_i=b_i^2+(\tau_i-1)^2+(\ell_i-T_i)+G_i .
$$
Then $\sum_i e_i=O(1)$. If $M<30$, (3) and the local crossing cap
already give the conclusion. Otherwise write $p_i$ for the temporal
midpoint of long traversal $i$, using increasing lifts, and partition
the circle by the half-open intervals
$$
J_i=[p_i-h/2,p_{i+1}-h/2).
$$
Each has uniformly bounded length by (1) and the bound on total short
duration, hence uniformly bounded crossing count. Call a block clean
at tolerance $\rho$ if $\sum_{j=i-6}^{i+6}e_j<\rho$.

Consider any sequence of such blocks with tolerance tending to zero,
translated to $p_i=0$. On these thirteen traversals the lengths tend
to $D$, intervening gaps vanish, and the extrema tend to $\pm3/2$.
After a subsequence their orientations alternate: successive endpoint
heights agree in the limit by the velocity bound. The profiles converge
in $C^1$ on compact subintervals of the limiting block to the equal
wave. Indeed on a traversal the speed is bounded by the tent
$\min(t,\ell-t)$ in local time. The integral deficit is
$(\ell^2-T^2)/4\to0$, so uniform Lipschitz control gives uniform
convergence to the tent. The controls converge in $L^1$ locally:
on each limiting constant-sign piece integrate $u$ using the endpoint
velocities and use $|u|\le1$. In this wave switches are at $2kh$;
the centers of the constant-control layers are at $(2k+1)h$.

From the cited switching law, for $\lambda\ge24/5$,
$$
u=-\operatorname{sgn}\phi\quad(\phi\ne0),\qquad
\phi''=8y-2\delta(1+v^2)+(2\lambda-4\delta y)u .
\tag{4}
$$
Pass to a limit of $\delta$ in $[0,1]$ and of $\lambda$ in
$[24/5,\infty]$. Use $\phi$ for bounded multipliers and $\phi/\lambda$
when they diverge. These functions are precompact in $C^1$ on the inner
block: their second derivatives are uniformly bounded there, and
there are zeros tending to every limiting switch by the $L^1$
convergence and the switching law. Two separated zeros bound both
integration constants. The limiting equation follows in $L^1$.

In the divergent case the limit is $2y$ since it has second derivative
$2u$ and agrees at two switches with $2y=0$. It has only simple
switch zeros. In the finite case, center coordinates $t\in[-h,h]$
on a limiting layer of sign $E=\pm1$ give
$y=E(t^2-3)/2$, $v=Et$. Set $d=E\delta$, using limiting parameters.
The limiting function $\Phi$ satisfies
$$
E\Phi''=2\lambda-12+4d+(4-4d)t^2,\qquad
\Phi(\pm h)=0,\qquad E\Phi\le0.
$$
The sign follows from convergence of controls. Consequently
$E\Phi(0)=15-3\lambda-3d$ and
$|\Phi'(\pm h)|=2h(\lambda-4)>0$.
As a function of $t^2$, $E\Phi$ is convex, so its only possible
additional zero is the center, requiring $\lambda=5-d$.
Indeed the linear case $d=1$ has strictly negative center value.

Thus if $J_i$ contains more than one crossing along the sequence,
one must tend to the layer center $h$: the crossing at zero is
locally unique by $C^1$ convergence, and the limiting interval
$[-h/2,3h/2]$ has no other candidates. The multiplier is then finite
and the limiting center derivative is zero.

## A local negative direction and the global constraint

For a compactly supported piecewise linear tent combination $g$ with
knots at actual crossings, write $m_j$ for its slope jumps. Define
$$
Q(g)=\int[(4-2\delta u)g^2-(\lambda-2\delta y)(g')^2]\,dt
 +\tfrac14\sum_j|\phi'(t_j)|m_j^2 .
$$
The cited Sections 4–5, especially equation (7), give $Q(g)\ge0$
if $\int g=0$ and $\sum_j y(t_j)m_j=0$. The mass constraint
$\sum m_j=0$ is automatic. Importantly, we will use **three**
disjoint negative directions, so both remaining scalar conditions
can be imposed without a mean subtraction.

At an extra center crossing in the preceding limit take five successive
*selected* nodes, in coordinates relative to that center,
$$
(-3h,-h,0,h,3h),\qquad g=(0,-1,1,-1,0).
$$
The four outer nodes are ordinary switches. Interpolate linearly and
extend by zero. On actual blocks choose crossings converging to those
five positions and prescribe the same values; other crossings carry
no mass. The forms converge by $C^1$ convergence of the switching
function, $L^1$ convergence of controls and positive limiting knot gaps.
In the limit, with $\lambda=5-d$,
$$
\frac{Q(g)}{2h}
=\frac{4-2d}{3}-\frac{4(\lambda+2d)}3
 +\frac{2(4+2d)}3-\frac{\lambda-2d}{6}
 +\frac{\lambda-4}{6}\frac{13}{2}
=-\frac{29}{12}-\frac54 d\le-\frac76 .
$$
Indeed the two half-side segments have lengths $h,2h$, squared
slopes $4/h^2,1/(4h^2)$ and mean squared value $1/3$ on each.
The averages of $\lambda-2\delta y$ are $\lambda+2d,\lambda-2d$;
the two noncentral jumps on each side have magnitudes $5/(2h),1/(2h)$.
The central jump has zero limiting charge.

By contradiction along tolerances tending to zero, there is therefore
an absolute $\rho>0$ such that **every** clean block with more than
one crossing in $J_i$ admits a strictly negative direction supported
inside its thirteen-traversal block. This statement imposes no
constraints on that single direction. Three disjoint such blocks are
impossible: take a nonzero linear combination satisfying the two
scalar conditions above. Disjoint supports make the form strictly
negative, contradicting the constrained test.

At most $O(1)$ blocks are not clean by the summed budget and overlap
13. Among clean blocks with extra crossings, take a maximal set of
indices at pairwise cyclic distance at least 14. It has size at most
two, and the remaining such indices lie within distance 13 of these.
All exceptional intervals thus contribute only $O(1)$ crossings in
total by the local cap. Every other $J_i$ contributes at most one.
This gives $K\le M+O(1)$ and proves the theorem by (3).
