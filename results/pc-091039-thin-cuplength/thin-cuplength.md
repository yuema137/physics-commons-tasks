# A fifth-order lower bound for thin rotating vortex arrays

**Partial result for [PC-91039](https://github.com/OpenRSI-Foundation/physics-commons/issues/9293).**
Let $M=\lfloor3C/2\rfloor$, with $3C/2$ nonintegral. For each fixed
$C$, for every sufficiently large $N$,
$$
 A_N(C)\ \ge\ {\bf1}_{M\ge3}+
 \sum_{\substack{0\le i\le j\\1\le i+j\le M}}
 \ \sum_{\substack{0\le r\le\lfloor i/2\rfloor,\ 0\le s\le\lfloor j/2\rfloor\\
                     r\le s\ \mathrm{if}\ i=j}}
 \left[1+(r-1)_++(s-1)_+\right]=:L(M),
$$
where $x_+=\max(x,0)$. Thus $L(4)=18$, $L(5)=30$, $L(6)=52$, and
$$ L(M)=M^5/960+O(M^4). $$
This is an asymptotic of the lower bound only. It gives neither an
upper bound nor eventual constancy.

The geometric inputs are Zhang and Cui's [proposal](https://github.com/DelicateNorman/thin-vortex-rows/blob/8068d26c87a83d46bb71d0fba1407477ae00cc6c/proof.tex)
and Yohtaro Soga's [10137, §§2–6](https://github.com/gawakkyu0603-bit/physics/blob/3eabf655ede72affec1ee559b833ab0c801b6af8/OpenRSI-Physics/physics-commons-pc91039/solution.md)
(S below). S obtained one minimum per reflection type and a bound
growing as $M^4/192$. We use the topology of the **labeled** fixed
space to obtain several distinct critical **values** per type.
This distinction is important because the question forgets labels.

## The exact potentials used

Fix occupancies $i,j$ at the two sites $(0,\pm\sqrt{2/3})$ and
$k=i+j$. By S §§2–4 and 6 write the outliers as site plus $\tau W_l$,
$\tau=\sqrt{2/N}$, and eliminate the $N-k$ row points using S's
projected Hermite-row gauge. On any fixed bounded ball of scaled
variables, for large $N$ the smooth row exists and respects the two
coordinate reflections and permutations. Substitute it into
$$
 \frac{2}{\tau^2}\left(\frac12\sum_l |z_l|^2
                 -\frac1N\sum_{l<m}\log|z_l-z_m|\right)
$$
to obtain $F_N$, up to a single additive constant for the chosen
occupancies. As proved in S §6, after normalization the difference
$F_N-F$ tends uniformly to zero on the ball away from within-site
collisions, where
$$
 F=\tfrac12\sum_l (W_{lx}^2+3W_{ly}^2)
    -\sum_{\text{same site }l<m}\log|W_l-W_m|.
$$
The singular terms cancel exactly. Critical points of $F_N$ give
actual equilibria by the row equations and torque identity of S §2.
On fixed compact collision-free sets these have $V=2k/3+o(1)$ by
S §4. In particular the strict cutoffs hold for the listed levels.

Choose an involution of the labels at each site with respectively
$r,s$ transpositions. Fix the combined action of these involutions
and $x\mapsto-x$. In one component $X$ of the collision-free fixed
space, designate a particular member of each pair to have positive
$x$, and order the fixed labels along the vertical axis. Each site
factor is exactly the ordered configuration space of its designated
points in the open right half-plane times an open convex chamber
for the axis labels. In particular $X$ is path connected. At a
restricted critical point the full gradient lies in the fixed space
by symmetry and is orthogonal to it by criticality, so vanishes.

## A compact torus detects several levels

For a factor with $r\ge2$, fix the first designated point at $(2,0)$
and let the others run independently on distinct concentric circles
about it of radii in $(0,1)$. For $r=1$ fix the only point, and for
$r=0$ there are none. Freeze the axis points in strict order. Repeat
for $s$. This gives a compact torus $T\subset X$ of dimension
$d=(r-1)_++(s-1)_+$, possibly a point. The direction from the first
designated point to each of the others in its factor defines a map
$X\to S^1$. Together these maps restrict to the identity in the
chosen angular coordinates on $T$. Therefore the product of the $d$
pulled-back degree-one integral cohomology generators restricts
nontrivially to $T$.

Choose $b>\max_T F+3$. The sublevel $\{F\le b+2\}$ in $X$ is compact:
quadratic growth dominates the logarithms at infinity and all finite
boundary losses of the component entail a collision. Take a ball
containing this compact set strictly inside. For large $N$ take
$|F_N-F|<1/2$ there on the collision-free domain. In
$O=\{F<b+1\}\subset X$ the exact sublevel
$K=\{F_N\le b\}\cap O$ is compact, contains $T$, and is separated
from the boundary of $O$.

For completeness, if there are finitely many critical points in $K$,
it can be covered by at most as many relatively open sets contractible
in $X$ as there are distinct critical values there. Here are the
deformation details. Use the negative gradient flow of $F_N|_X$,
cut off smoothly outside a compact neighborhood of $K$ in $O$ and
unchanged near $K$. On $K$ the flow stays in $K$. Across a closed
band without critical points it moves the upper sublevel into the
lower one in bounded time by compactness. Around each critical level
$c$ choose disjoint open balls $U$ about its critical points, with
smaller concentric balls $V$ having closures inside them. Their union
$U$ contracts in $X$ by contracting each ball then joining its center
to a common point. In a fixed narrow band containing no other critical
level the gradient norm off $V$ has a positive lower bound $g$ on
$K$ (empty parts need no estimate). Choose $\epsilon$ small with
$2\epsilon<g\,\operatorname{dist}(\bar V,X\setminus U)$.
Any orbit from $K\cap\{F_N\le c+\epsilon\}$ still above
$c-\epsilon$ after time $>2\epsilon/g^2$ must have entered $V$.
It cannot subsequently have left $U$ while in the band: along that
crossing the energy drop is at least $g$ times its path length
outside $V$. Thus the time map lands in the lower sublevel or $U$.
Pull back a categorical open cover of the lower sublevel and the
one extra set $U$ under this time map; the flow homotopy preserves
contractibility of the inclusions into $X$. Induct from the empty
sublevel, intersecting covers with the sublevels in question.

If $d>0$, even $T$ cannot be covered by $d$ such sets. Indeed on
each such relatively open piece of $T$ the corresponding positive
degree class vanishes, hence lifts to cohomology relative to that
piece. Their relative cup product would lift the nonzero product to
cohomology relative to the entire torus, which is zero. For $d=0$,
compact minimization suffices. Thus we have at least $d+1$ distinct
critical values, or infinitely many critical points.

## Forgetting labels and summing

Different values within one type give inequivalent configurations
because the full energy is invariant under the allowed equivalences.
Infinitely many critical points would also suffice: S §3 shows in
this gauge that equivalence leaves only the coordinate sign changes
and permutations for sufficiently large $N$. In particular there
are only finitely many representatives per class. The same gauge
argument distinguishes the two occupancies with their numbers of
straddling pairs up to simultaneous site exchange. This accounts for
the ordering in the formula. The extra one at $M\ge3$ is S §5's
single-site triangle: its limiting three horizontal coordinates are
proportional to $(2,-1,-1)$, not invariant under horizontal sign
change. It cannot be any of our reflection types. There are only
finitely many choices at fixed $M$, so one threshold in $N$ suffices.

Finally summing over the two pair counts for ordered site sizes gives
$ij(i+j)/16+O((i+j+1)^2)$ by arithmetic summation. Halving the
ordered sum costs at most $O(M^4)$ in diagonal corrections. Using
$\sum_{i=0}^k i(k-i)=(k^3-k)/6$ gives the asserted leading term.
