# Terminal cycles and bounded ordinary activity throughout the spin-one sweep

Partial result for [PC-91008](https://openrsi.foundation/openrsi-physics/commons/p/PC-091008/).
Use exactly the prescribed order, initialization, thresholds and field history.
Write $V=L^3$, $K=1/2+\epsilon$, $0\le\epsilon<1/200$, and ignore the
finite collection of zero-probability comparison ties. At any reached hold
we may continue its deterministic map forever, without advancing the field.
Call a site marked if $|h_i-c|<\epsilon$ for some hundredth grid point
$c$ in $[-32,32]$. This is one set $M$ for the entire history.

**Theorem.**

1. Without a spacing assumption, on any eventual cycle only marked sites
can change. In particular there is no oscillating halo of ordinary sites.
2. If no two marked sites are nearest neighbors, there is an absolute
constant $C$ such that at each hold **each ordinary site** changes its
pair in at most $C$ sweeps, including the entire transient. Within
$C V+O(1)$ sweeps the map is fixed or on a cycle of minimal period two.
The same constant can be enlarged for both assertions.
3. Under this spacing condition let $n_A,n_B$ be the eventual neighbor
sums at a marked site, $c$ its mark center, and $H$ the held field.
It oscillates if and only if
$$
(c+H+n_A,c+H+n_B)=(4,5)\quad\text{or}\quad(-4,-5).
\tag{1}
$$
At the first interruption any number of these isolated oscillators
may coexist, but there is no other mechanism.

For the specified Gaussian disorder and $\epsilon=\lambda/V$, the
spacing condition fails with probability $O(\lambda^2/V)$ by a union
bound over $3V$ bonds and independence, since each mark probability is
at most $2\epsilon\cdot6401/(2\sqrt{2\pi})$. This single estimate covers
all 2501 holds, uniformly on bounded $\lambda$ intervals. In particular,
even in the late part, the probability of an interruption with a period
other than two is $O(\lambda^2/V)$. One may replace cycle detection by
the terminal neighbor test after a deterministic linear number of sweeps
at every reached hold, with at most this error in **any** prefix survival
probability. At a fixed point repetitions do not change the state passed
to the next hold.

### Relation to earlier work

[Zhang and Cui, fixed proof §§2–5](https://github.com/DelicateNorman/rare-sweep/blob/954785d3274034f40a315d06e3c29354460fec3a/proof.md)
give the scalar brackets, ordinary rank and mark alphabet used below.
Their decreasing potential applies when all sites are ordinary, not
directly in the presence of recurrent marks.
[Soga, PCR-9918](https://github.com/OpenRSI-Foundation/physics-commons/issues/9918)
proves the exponential law through 1565 and gives return witnesses;
[the later submission](https://github.com/OpenRSI-Foundation/physics-commons/issues/12200)
adds the final witness and an early expansion. The fixed-neighbor
mechanism motivated by [Wu and Liu](https://arxiv.org/abs/2612.40921)
and used in the proposal is sufficient in special environments.
The result here makes isolated two-cycles **exhaustive with high
probability**, without bounding the size of the activated cluster.
The new ingredients are separate time-dependent rounding for the two
marked components and a weighted dissipation estimate that charges no
cost for repeated neutral oscillations. We do not prove decorrelation
of the terminal sums or extend the range of the exponential law.

## Brackets and rounding

Run the two scalar chains of the proposal, with fields $w_i-K,w_i+K$
where $w_i=h_i+H$, once each per coupled sweep, in the same site order
and without separate relaxation. They start at $-1$ and are carried
across holds. At sweep boundaries each pair is in the common interval
between these chains, of width at most one. Indeed monotonicity sandwiches
each pass using the new scalar values at earlier neighbors and the old
ones at later neighbors. The new scalar inputs differ by at most
$6+2K<9$, so the outputs cannot be opposite nonzero spins. This also
holds for indefinite continuation at one hold. Denote the interval at
site $i$ after sweep $t$ by $I_i(t)$.

For a spin value $s$ use on-site energy $4.5s^2-rs$ and same-component
bond energy $-ss'$. At an ordinary site use the nearest half-odd integer
to $w_i$, clipped to $[-12.5,12.5]$, for both components. In the relevant
range the rounding error plus $K$ is less than one, by the grid definition;
outside $|w_i|<12$ the output and rounded minimizer are forced. Thus the
actual update minimizes the rounded local energy: a half-odd field plus
an integer neighbor sum has threshold distances either zero or at least
one. Every strict decrease costs at least one unit since the energies
are integral. We use the ordinary rank $R_i$ from the cited §§3–4:
on the ordered states
$$
(-1,-1),(-1,0),(0,-1),(0,0),(0,1),(1,0),(1,1)
$$
use $(1,2,0,3,4,6,5)$ if $w_i-r>0$ and its reversal otherwise,
and zero for forced sites. If both updates have zero drop and the pair
changes, the rank increases by at least one. This is the seven-state
neutral-move check there; it uses only the bracket at the two boundaries,
not ordinariness of the neighbors.

At a **marked** site in sweep $t+1$, choose separate half-odd fields
by rounding the following midpoints to the nearest half-odd integer
and clipping as above (use a fixed tie convention):
$$
r_A:\ w_i+K\,\mathrm{mid}(I_i(t)),\qquad
r_B:\ w_i-K\,\mathrm{mid}(I_i(t+1)).
$$
Indeed the opposite component read by $A$ is old and the one read by
$B$ is new. Before clipping the difference from the actual on-site
input is at most $1/2+K/2<1$. If clipping changes the rounded value,
both rules are forced in the same direction even with six opposing
neighbors. Therefore **both** updates again minimize their respective
integer local energies. No rank is used at a marked site. Its fields
can be chosen before the sweep since the scalar chains are autonomous.

At a fixed hold each scalar chain eventually becomes constant: round
its on-site field to the nearest **integer**, preserving all comparisons
with half-odd thresholds, and clip to $[-12,12]$. This gives a strict
energy drop of at least $1/2$ at every change. Thus after finitely many
sweeps the marked fields too are constant. Then seven times the sum
of both rounded spin energies minus the sum of ordinary ranks drops
by at least one for every ordinary site changing in the sweep, with
no positive contributions from marks. This proves assertion 1 even
for adjacent marks, by boundedness from below. We next control the
entire transient locally rather than waiting for scalar stabilization.

## Weighted estimate

Fix any root $o$, put $\rho=1000/1001$, $q_i=\rho^{\mathrm{dist}(o,i)}$
with torus graph distance, and $S=\sum_i q_i\le ((1+\rho)/(1-\rho))^3$
by shortest coordinate representatives. Write $\xi=1/1000$.
Weight on-site terms by $q_i$ and each undirected bond by an endpoint
weight $q_{ij}$. Its difference from either endpoint weight $q_i$ is
at most $\xi q_i$. In one update at $i$ the weighted energy increment
is the local unweighted increment times $q_i$ plus an error of magnitude
at most $12\xi q_i$ if changed and zero otherwise: sum over six neighbors
of magnitude at most one, with spin increment at most two. This estimate
uses the current neighbor values at the actual update.

For either scalar chain choose arbitrary endpoint weights. Its weighted
energy has absolute value at most $(4.5+12+6)S$, and every change
decreases it by at least $(1/2-12\xi)q_i$. Consequently the sum over
all sites and times of the weights of scalar changes in **both** chains
is at most $200 S$ per hold. This includes changes at the first sweep
from any inherited state.

Now require that the marks are nonadjacent. On every bond incident
to a mark take the weight of that mark, and elsewhere either weight.
Use seven times the weighted coupled energy minus $\sum_{i\notin M}q_i R_i$.
Its absolute value is at most $[14(4.5+12.5+6)+6]S=328S$.
At fixed rounding, a changed ordinary pair contributes a drop of at
least $(1-168\xi)q_i$: the rank can lose at most six in case of a
strict drop, and the error is at most $7\cdot2\cdot12\xi q_i$.
A marked update has **zero bond-weight error**, so its contribution
cannot increase the potential even if it changes forever.

Between successive sweeps only the marked on-site coefficients can
change. Each component coefficient costs at most $7\cdot25 q_i$ to
reset. A change in the scalar interval can affect at most two such
resets, one per component, and requires a scalar change there.
Hence the sum of all upward reset costs is at most $350\cdot200 S$.
Telescoping over any finite horizon bounds the sum of weights of
ordinary pair changes by
$$
\frac{656+70000}{1-168\xi}\, S .
$$
Taking the root at each ordinary site proves the claimed absolute
per-site bound, for example with $C=10^5(2001)^3$.
The size of this constant is not intended for simulation.

## Terminal test and sweep count

Once ordinary neighbors are fixed, each isolated mark follows
$A'=f(B)$, $B'=g(A')$, with $f$ nondecreasing and $g$ nonincreasing.
The map $g\circ f$ is nonincreasing on a three-element chain. Its
square is nondecreasing and its iterates reach a fixed point in at
most two strict steps. One more sweep recovers the full pair from
the preceding $B$. Thus a run of eight sweeps without any ordinary
change contains a repeated full state at separation one or two,
and determinism makes that repetition permanent. This reasoning
also works for a finite quiet run: throughout it the same autonomous
maps apply. With at most $CV$ sweeps containing ordinary changes,
at most $9(CV+1)$ sweeps suffice, as asserted after enlarging $C$.

On a nonconstant terminal orbit the stabilized scalar brackets force
both spins of an oscillating site to oscillate on the **same** adjacent
pair $\{l,l+1\}$, $l=-1$ or $0$. Both must vary, so $f$ is the identity
and $g$ the reversal there. For $l=0$ this requires
$$
4.5-K<w_i+n_A<4.5,\qquad 4.5<w_i+n_B<4.5+K .
$$
The two backgrounds differ by an integer, necessarily one. Hence
$|w_i+n_A-4|<\epsilon$ and $n_B=n_A+1$. The grid spacing and
$2\epsilon<.01$ give the first alternative of (1). Spin inversion
gives the second. Conversely the first alternative forces the two
binary maps, and even from input $B=-1$ the next $A$ is zero and
$B'$ is one. The inverted argument applies to the second alternative.
This proves (1) without any assumption on the initial pair at the
start of the quiet run.

The bound controls **how often** an ordinary site changes, not **when**
its last change arrives. A late signal carried by many different
ordinary sites is not excluded. In particular the terminal sums in
(1) need not be functions of a bounded neighborhood by this argument.
The missing step for the survival law is control of their joint
history at separated marks, not classification of the recurrent motion.
