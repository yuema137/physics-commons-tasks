# Nested cancellation on the negative interaction graph of a hard-sphere burst

**Partial result for [PC-91164](https://github.com/OpenRSI-Foundation/physics-commons/issues/10458).**
Use the question's law and all positive times. We give a necessary
structure outside a set of probability at most $\exp(-c n^2)$.
For any fixed $L\ge 2$, a history reaching $2^{\lfloor n/2\rfloor}$
hits outside that set must have a short window containing a chain of
at least $c_L n/\log n$ nested blocks with **strictly decreasing sets
of pairs**. Each set induces a connected graph with a vertex of degree
at least three in the negative interaction graph below. On each block
the pair impulse norm exceeds $L$ times the norm of the sum of its
velocity impulses. Constants including the exceptional exponent may
depend on $L$. A block here is a projected list, not necessarily an
isolated mechanical subsystem.

Consequently the quadratic tail holds on histories with no such deep
nesting, allowing arbitrarily strong cancellation on paths and cycles
and a limited depth of strong cancellation on branching supports.
We do **not** bound the probability of the remaining nested event.

We use the grid and volume bounds of [Zhang and Cui, §§3–5](https://github.com/DelicateNorman/hard-sphere-collision-tails/blob/b184f753bb24df4789161cdf9a4409f86913106f/proof.md)
and adapt the adjacent-list and full-piece argument of
[Feng-Yuan Kuang, 10799, §§2–4](https://github.com/fykuang02/open-problem/blob/1b92f65e1efe8b55d7a33a02abbc1acae8c9c198/problems/PC-91164/README.md)
(K), following [Shelley, Lemma 4](https://hexagonmath.org/2612.01653v1).
The changes are to allow interleaved inhibiting hits, charge the ratio
of the parent alone rather than the worst subblock, and stop the
recursion on paths and cycles.

## Window and lists

Use K's windows: $\delta=2^{-n/8}$, equal subdivisions of $[0,1]$
into $\lceil1/\delta\rceil$ pieces and then windows $[s,(1+\delta)s]$
starting at $s=(1+\delta)^j$, $j\ge0$. First work with velocities
uniform in the unit ball. For sphere velocities allow the corresponding
common positive rescaling of time (equivalently, run this grid after
multiplying all velocities by some factor in $(0,1]$).
In one window take a connected component of the ordinary hit graph
on $k$ balls. Every hitting pair stays at distance $1+O(n^2\delta)$
and its direction varies by $O(n^2\delta)$ by K §2. In particular the
degree is bounded by packing, and there are $m\le Ck$ hitting pairs.

For each such pair $e=ij$ let $h_e(t)$ have entries $-u,+u$ at $i,j$,
where $u=(x_j-x_i)/|x_j-x_i|$, and zero elsewhere. Join **pairs** $e,f$
if $h_e(t)\cdot h_f(t)<0$ at some time of the window. Use this fixed
graph also on all subsets by induction of edges. It has bounded degree.
Call the whole component list admissible; allow two operations repeatedly:
take a consecutive sublist, or project the list to a connected component
of its induced pair graph, preserving order. These are the blocks used
above, nested by inclusion of hit indices. Between the first and last
retained hits any omitted hit has nonnegative interaction with every
retained pair, by the two operations and disjointness of ordinary
components.

At a hit write $a=-h_e\cdot V^->0$ and let $\lambda_B$ sum $a$ by pair
in a list $B$. Put $W_B=\sum_{B} a h_e(t)$ and
$R_B=\|\lambda_B\|_2/|W_B|$ for nonempty lists. The pairing with
the centered starting positions is at least $\sum_B a/2$, since
directions hardly move. The starting diameter is at most $2k$ by
connectivity. Thus $R_B\le C k^{3/2}$ even on projections.

## Charging only the parent's ratio

Write $H$ for the matrix of starting columns $h_e$. Its operator norm
is bounded by bounded degree, and
$|W_B-H\lambda_B|\le Cn^2\delta\|\lambda_B\|_2$ by the same sparsity.
For a full contiguous piece $P$ of $B$ (all its pairs occur in $P$)
write $B=JPK$. We claim
$$
 |W_B|^2\le C\|\lambda_B\|_2\|\lambda_P\|_2. \tag{1}
$$
Indeed $q_e=h_e\cdot V$ is the radial speed. In free flight it is
nondecreasing by convexity of distance; at a hit of $f$ it jumps by
$a\,h_e\cdot h_f$. After the last hit of $e$ in $P$ it is positive,
so at the start of $K$ it is at least $-A_e(P)$, where $A_e$ sums
impulses of pairs sharing a ball with $e$, including itself. Ignored
hits only increase it. At a hit $l$ of pair $e$ in $K$ this gives
$$
 -a_l\ge -A_e(P)+\sum_{j<l,\ j\in K}a_j (H^TH)_{e,e_j}
                 - Cn^2\delta A_e(K).
$$
Multiply by $a_l$ and sum. Since the Gram diagonal is two, the
diagonal and cross terms give precisely
$$
 \tfrac12|H\lambda_K|^2\le
 C\|\lambda_K\|_2\|\lambda_P\|_2+Cn^2\delta\|\lambda_K\|_2^2
$$
by bounded degree. The same holds for $J$ in reverse time, with
the same frozen matrix since all directions stay close to it.
Sum these bounds using $\|H\|\le C$ on $P$ and the approximation to
$W_B$. The resulting $Cn^2\delta\|\lambda_B\|_2^2$ is absorbed by the
polynomial bound on $R_B$. This proves (1) without asserting energy
conservation for the selected hits.

Each full piece thus has norm at least $c R_B^{-2}\|\lambda_B\|_2$.
Disjoint pieces have squared norms summing to at most
$\|\lambda_B\|_2^2$ by nonnegativity. Hence at most $C R_B^4$ disjoint
full pieces occur, using only the parent ratio.

## Paths and cycles

If the induced graph is a path with $p$ vertices, list its pairs in
path order. Represent the $p$ current radial speeds as
$q_i=z_{i+1}-z_i$ for $p+1$ auxiliary real numbers, unique up to
translation. Increasing any speeds cannot increase the strict inversion
count of $z$: every forward difference is a sum of speeds. At a hit
of $i$ with $q_i=-a$, swapping the adjacent inverted entries would
increase $q_i$ by $2a$ and decrease its path neighbors by $a$.
The actual new speeds dominate these coordinatewise: distinct pairs
share at most one ball, so their inner product is at least $-1$,
and nonneighbors have nonnegative interaction. Thus every retained
hit drops the inversion count by at least one, even with intervening
omissions. The count is at most $p(p+1)/2$.

For a cycle greedily cut successive shortest full pieces and an
incomplete tail. Removing each full piece's last hit leaves a proper
induced subgraph, a union of paths, as for the tail. Their projections
give at most $O(p^2)$ hits per remainder. The polynomial bound on
$R_B$ in this argument can use $2p$ instead of $k$: the pairs of a
connected induced graph involve at most $2p$ connected balls. Therefore
cycle lists have at most $C(1+p)^8$ hits by (1).

## Nesting and probability

For an admissible list on $p$ pairs let $d$ be the maximum chain length
within its descendants (including itself) of connected branching lists
with $R_B>L$, nested with strictly decreasing supports. Then
$$
 1+\#B\le A_L^p (C n^6)^d \tag{2}
$$
for large absolute $C$ and sufficiently large $A_L$. Indeed for a
disconnected support project to components and add counts: the sum
of $A_L^{p_i}$ is at most $A_L^{\sum p_i}$ for positive sizes and
$A_L\ge2$. Paths and cycles are covered by enlarging $A_L$.
At a branching connected node make the same greedy cuts as for a
cycle. The count plus one equals the sum of the remainder counts
plus one per remainder, including the tail. Each uses at most $p-1$
pairs. For $R_B\le L$ there are at most $1+CL^4$ remainders; otherwise
there are at most $C n^6$ and each descendant remainder has depth
at most $d-1$, since the parent may be prepended. This proves (2)
by induction, with the empty list as base.

By Zhang and Cui §§3–5, outside probability $\exp(-c_\eta n^2)$
there is no hit in windows starting at or after $2^{n^2}$ and no
earlier window has an ordinary component with $k\ge\eta n$, for
any fixed $\eta>0$. Indeed the late sum uses the $s^{-3}$ velocity
bound, and each earlier tree costs
$\exp(O(n\log n))(Cn^2\delta)^{k-1}$ including label choices, over
$O(n^2/\delta)$ windows. A qualifying count therefore puts at least
$2^{n/4}/n$ hits in a single component. Choose $\eta$ small enough
that $p\log A_L\le C\eta n\log A_L\le n(\log 2)/8$. Equation (2)
forces the claimed depth. Finally, take as the sphere-law exception
those preparations for which the conditional radial probability of
the ball-law exception is one. Its probability is at most the ball-law
bound by radial integration. Else a positive measure of speed factors
works, since common speed scaling does not change the total count.
