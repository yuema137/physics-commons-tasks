# A sub-square-root invasion bound and alternating planar Ising phases

This is a partial result for [the inverse-radius question](https://github.com/OpenRSI-Foundation/physics-commons/issues/2370).
Use its rate-one heat bath, coupling one, finite sufficiently large inverse
temperature and zero field. The field used below is only a comparison device.

**Short-time theorem.** Start a stationary plus process and a second copy
with its initial spins overwritten minus in a half-plane bounded by a
coordinate line. Use the same clocks and uniforms. For changes to minus,
at any specified site on the other side at distance at least
\(C t^{2/5}(1+\log t)^3\), the probability of any disagreement up to
time \(t\) is \(O_b(t^{-b})\) for every \(b\), as \(t\to\infty\).
The same bound holds for any subset overwritten minus. We only assert
this for downward changes; arbitrary replacements between minus and
the original spin are allowed.

**Coding consequence.** Let \(K\ge2\) be any fixed admissible power for
worst-case plus-boundary square mixing to total variation \(1/4\), as in
[Zhang and Cui, §§1–4](https://github.com/DelicateNorman/pc-90232/blob/66c99b41a73d91cadd4b6e5917f00257416cf6cd/submission/proof.md)
(ZC). Such a finite power exists by
[Ganguly and Gheissari, Theorem 1.1](https://arxiv.org/pdf/2611.31180v2).
There is one equivariant iid initial law of arbitrarily high plus density
with both pure-phase subsequential limits at deterministic times and
common-label prediction error \(O_s(R^{-s})\) simultaneously for
\[
 0<s<\sigma=\frac{p}{2p-1},\qquad p=\max(1,2K/5).
\]
For the **same** \(K>2\) this passes the old barrier \(K/(2K-2)\):
ZC §§5–6 give a geometric lower bound for their separation rule and a
lower bound even for every iid recoding of their law. Here the physical
separation rule changes, not just the encoding. For \(2<K\le5/2\)
this would give every power below one. We do not assume such a mixing
estimate is known, do not attain \(O(1/R)\), and do not claim an optimal
invasion or prediction exponent.

## 1. Scales and an equilibrium input

We prove a version uniform in a large integer \(k\), for
\(k^{100}\le t\le 2^{C_0 k}\) with fixed \(C_0\). Call errors smaller
than \(2^{-bk}\) for every fixed \(b\) negligible (constant factors
allowed). Set
\[
 m=\lceil 100t\rceil,\quad N=\lceil k^3 t^{6/5}\rceil,\quad
 h=1/N,\quad H=\lceil k^2 N^{1/3}\rceil .
\]
In particular \(H=o(m)\), \(m=o(N)\),
\(h^2m^2=O(1)\) and \(h^2tmH=O(1)\).
We use the Gibbs exponent \(\beta\sum \sigma_i\sigma_j+\sum h_i\sigma_i\),
including boundary interactions.

Write \(D=[-m,m]\times[0,2m]\) in lattice coordinates and
\(D^+=[-m,m]\times[-m,2m]\). Use minus bottom and plus elsewhere on
the exterior boundary of \(D\) (mixed), all plus on \(D^+\).
Let \(A\) be the event that the nearest-neighbor minus cluster attached
to the bottom of \(D\) does not reach row \(H\). Attachment includes
all minus vertices in row zero. Under the mixed Gibbs law \(\nu\)
with **uniform** field \(h\) on \(D\),
\[
 \nu(A^c)\le C(N+1)e^{-c k^3}.                              \tag{1}
\]
Indeed extend \(D\) to a square of side parameter \(N\) with the same
bottom line and mixed conditions. The restriction of the larger law
is stochastically smaller by conditioning on its spins outside \(D\);
the bottom is unchanged. A connection in \(D\) gives a connection in
the larger box. The open dual interface from left to right separates
the bottom minus path from the top, so its maximum height is at least
\(H-1\) on this event. Use [Ganguly and Gheissari, critical pre-wetting,
Proposition 5.1 and §2.3](https://arxiv.org/pdf/2004.10737v1), with the
fixed coupling converted to their disagreement convention and field
\(1/N\), and union bound over all abscissas. The scaled height
\(k^2/2=o(N^{2/9})\) is admissible. This is a static input only.

## 2. A plus-boundary tilt estimate

For rectangles of diameter \(O(m)\) with all-plus boundary and arbitrary
fields of absolute value at most \(2h\), at sufficiently low temperature
\[
 |\operatorname{Cov}(\sigma_x,\sigma_y)|\le C e^{-c|x-y|}.
                                                               \tag{2}
\]
Here is a direct justification including small **negative** fields.
Draw two independent samples with the same fields. In the replica
formula for covariance, swap the samples on the nearest-neighbor
disagreement component of \(x\) when it misses \(y\). The edge energies
summed over replicas and the field terms are unchanged, since adjacent
sites outside the component agree. Thus the absolute covariance is at
most twice the chance of a disagreement path joining the sites.

Such a path is covered by interiors of outermost Peierls contours of
the two samples: every disagreement vertex is minus in one of them.
Use a fixed noncrossing resolution at dual contacts, with the exterior
plus. In each replica the outer interiors are disjoint. For any prescribed
subcollection of those outer contours of total length \(l\), flipping
their interiors is injective and gains at least
\((2\beta-Cmh)l\) in Gibbs exponent: each enclosed area is at most
the box width times its perimeter up to a constant. This also bounds
the joint probability for prescribed contours in the two replicas by
multiplication. The path yields a simple chain of such interiors,
successive ones intersecting or lattice adjacent, from \(x\) to \(y\),
of total perimeter at least \(c|x-y|\). The number of chains of total
length \(l\) is at most \(C^l\): sum over compositions and replica
choices, root the first contour within its length of \(x\), each next
one within a constant times the sum of consecutive lengths of the
previous root, and encode each walk by its edge directions. The product
of the polynomial root counts is at most exponential in total length.
Summation proves (2) since \(mh=o(1)\).

In particular the variance of the spin sum on any subset is \(O(m^2)\).
For any two field profiles used below on a plus rectangle, differing
by \(h\) on a subset and identical elsewhere, the normalized likelihood
ratio has bounded second moment in either direction: the log second
moment is a second difference of log partition functions, bounded by
\(C h^2 m^2\) by the variance estimate along the doubled interpolation.
All interpolated fields have absolute value at most \(2h\).

## 3. Removing the bulk field without losing the barrier

Let \(\pi\) be the plus law on \(D^+\) with uniform field \(h\) on
\(D\) and zero below \(D\). Write \(B=\{(x,y)\in D:y>H\}\) and
\[
 L=\frac{\exp(-h\sum_B\sigma_x)}{\pi[\exp(-h\sum_B\sigma_x)]}.
\]
The tilted law \(\pi'=L\pi\) has field only on the strip \(0\le y\le H\).
Let \(\nu'\) be the mixed law on \(D\) with that strip field,
**conditioned on \(A\)**. We show:

* \(\pi'\) on \(D\) dominates \(\nu'\) in a coupling except with
  negligible failure;
* on \(B\), \(\nu'\) stochastically dominates \(\pi'\);
* the stationary rate of attempted exits from \(A\) under the reflected
  mixed chain with law \(\nu'\) is negligible.

For the first assertion couple \(\nu\) below \(\pi|_D\), first revealing
the upper spins below the box, then exploring the lower bottom minus
cluster. At each queried vertex sample both conditional spins by the
same uniform in increasing order, possible by boundary monotonicity.
Query row zero and then neighbors of all discovered attached minuses
until the exploration stops. The plus frontier of the lower cluster
is plus in both copies. The remaining conditional laws agree, so sample
the rest identically. This sequential coupling preserves both laws by
the conditional Gibbs rule (the adaptive choice uses only revealed spins).
On \(A\) the samples therefore agree on \(B\). Reweight the coupling
by the upper \(L\). The probability of \(A^c\) is still negligible
by (1), (2) and Cauchy–Schwarz. Conditional on \(A\) the reweighted
lower marginal is exactly \(\nu'\), since \(L\) there depends only
on the common spins. On failure resample the lower sample from \(\nu'\).

For the second assertion condition under \(\nu'\) on the explored
cluster and its plus frontier. This determines \(A\) and leaves \(B\)
unexplored. The remaining region has plus boundary, so dominates the
restriction of \(\pi'\) there, by conditioning the latter on the exterior.

For the third assertion let \(J\) denote the event in \(A\) that one
spin flip can reach \(A^c\). At uniform field each prescribed flip has
rate bounded below by a positive constant depending only on \(\beta\).
Detailed balance thus gives \(\nu(J)\le C_\beta |D|\nu(A^c)\).
The same coupling and Cauchy–Schwarz bound give
\(\nu'(J)\le O(1)\sqrt{\nu(J)}/(1-o(1))\).
Rejecting updates leaving \(A\) is reversible for \(\nu'\); its expected
number of rejected exits up to \(t\) is at most \(t|D|\nu'(J)\).
This avoids any assumption that a large cluster must grow one row at
a time.

## 4. Dynamics and return to zero field

Run the stationary upper chain on \(D^+\) from \(\pi'\), and a mixed
chain on \(D\) started from the **same initial restriction**, with the
strip field in both and common graphical updates. The latter is below
the upper chain. Couple in a third chain, the reflected mixed chain
from \(\nu'\) of §3. Except for negligible initial failure and rejected
exits it is below the mixed chain throughout. At any fixed time and
site of \(B\) the probability of disagreement between upper and mixed
is at most the difference of upper and reflected plus probabilities
plus negligible failure. That difference is nonpositive by stationarity
and §3. This gives negligible disagreement throughout the time interval:
count disagreements present just before rings at the site by the rate-one
compensator, and include the final time. A disagreement cannot disappear
except at a ring there.

Change the **two-chain** law (not the reflected chain) to zero field,
including the initial upper Gibbs law. The initial likelihood has bounded
second moment by §2. Conditional on clocks, at any strip ring the ordered
pair update has probabilities \(p_-,p_+-p_-,1-p_+\) for the three
possible ordered outcomes, where the two plus probabilities are ordered.
The middle probability vanishes in both laws precisely for equal neighbor
sums. All nonzero probabilities are uniformly bounded below at fixed
\(\beta\), and their changes are \(O_\beta(h)\). Thus the conditional
second moment of each likelihood increment is at most \(1+C_\beta h^2\)
by the chi-square formula. Outside the strip the kernels are identical.
Iterating and averaging the Poisson count bounds the path second moment by
\[
 C\exp(C_\beta t m(H+1)h^2)=O(1).
\]
Hence the same negligible disagreement estimate holds at zero field by
Cauchy–Schwarz. Paying for a field on the entire box in this step would
lose the exponent improvement.

To compare with the infinite process, take the overwritten half-plane
to be \(y<0\), the test site \((0,d)\), \(H<d\le m/2\). At zero field
the initial upper law agrees under a coupling with the infinite plus
sample throughout the radius-\(\lceil4e^2 t\rceil\) box about the site
except with exponentially small failure: sandwich the rectangle by the
infinite phase and a concentric-about-the-site contained plus square
of radius \(\lfloor 2m/5\rfloor\), using
[Köppl and Steenbeck, Lemma 4.1(a)](https://arxiv.org/pdf/2611.34193v1).
On that box the mixed process starts identically above the bottom and
has the worst possible boundary below. Up to the first influence from
outside the box the two finite processes therefore bound the infinite
pair at the site. The probability of such influence by time \(t\) is
at most \(2e^{-\lceil4e^2t\rceil}\) by the ordered-ring path bound
of ZC §2. For \(d>m/2\) that bound alone suffices. This proves the
uniform version at distances \(>H\); taking \(k=\lceil\log_2 t\rceil\)
proves the short-time theorem.

## 5. Passing the old geometric barrier

Here are the details of the modification to ZC, including why simultaneous
forcing still works. Use \(L=2^k,\ n_0=k^{100},\ T_n=k^3 n^K\), and
odd square holes of side in \([n/2,n]\), \(n_0\le n\le L\).
For holes of parameters \(n\le M\) require separation
\[
 a\min(\sqrt M,n^p),\qquad a=k^8.                            \tag{3}
\]
For a single \(M\)-hole compare the stationary plus copy with its
minus overwrite. Until \(T_n\) all discrepancies are confined to its
enlargement of width \(\lceil(a/10)\min(\sqrt M,n^p)\rceil\) except
with negligible probability. For the first choice use the static
single-square bound of ZC §2; for the second, at each exterior boundary
site take the supporting coordinate half-plane containing the hole and
use §4 by monotonicity. Indeed \(H=O(k^3 T_n^{2/5})=o(a n^p)\).
There are only polynomially many boundary sites in \(L\), and common
updates give exterior equality once that boundary stays equal.

For clarity the static argument uses the plus phase conditioned and
frozen minus on the hole below, and stationary plus boundary on the
square enlarged by \(3w\) above, with \(w=\lceil k\sqrt{\text{side}}\rceil\).
At exterior neighbors of the \(w\)-enlargement the disagreement
probabilities of these ordered extremes are negligible by Lemma 4.1(a,b)
of Köppl and Steenbeck, since \(w^2/\text{side}\ge k^2\); use the same
ring count up to \(T_L\). Inside, compare to the two extremal chains
in the \(3w\)-enlargement with plus boundary. On boundary success their
order brackets the original pair on the \(w\)-enlargement (on its
exterior boundary the stationary upper copy agrees with both originals).
The two extremal chains have merged by \(T_M\) except with probability
at most \((2M)^2 2^{-\lfloor k^3/2^K\rfloor}\) by total variation
submultiplicativity, monotonicity and summation over sites. These are
unconditional failure bounds. Thus the single-hole copies coalesce
at their deadlines.

Keep holes meeting a fixed observation window enlarged by
\(\lceil4e^2T_L\rceil\); others cost negligible probability. Use a
single stationary process and common randomness for all individual
overwrites. Union bound over retained holes and dyadic deadlines.
Until the earlier deadline the two widths sum to less than their
separation minus two by (3); after it one discrepancy set is empty.
Pasting all individual discrepancies into the stationary trajectory
therefore implements the simultaneous overwrite: at each update the
closed star sees at most one discrepancy set and follows that copy.
At \(T_L\) the pasted process is stationary plus on the window up to
negligible error. Initial plus off the holes dominates this overwrite.
Spin reversal gives the minus version.

In a dyadic tile of side \(n\ge n_0\) remove a central odd hole with
margins \(\lceil a\sqrt n\rceil\) and one larger, as in ZC §3. In the
frame select maximal dyadic subsquares of side \(u\ge n_0\) at distance
at least \(a u^p\) from both the hole and the exterior. Recurse in those
squares and force every leftover site, including all smaller tiles.
The margins give (3) for nonnested tiles and the child distance gives
it for nested ones. Selected area at each size \(u\) is at most
\(C_p a n\min(\sqrt n,u^p)\) by total frame area and by counting strips
where the parent failed the distance test; \(p\ge1\) absorbs the parent
diameter. Unselected area at this step is at most \(C_p a n n_0^p\)
by the smallest-size test.

Starting at \(\sigma_0=0\), the forced fraction in any tile is at most
\(C_i k^{b_i}n^{-\sigma_i}\) for each fixed \(i\), with
\(\sigma_{i+1}=1/2+\sigma_i/(2p)\). Indeed after division by area the
child sum costs a polynomial in \(k\) times
\(n^{-1}\max_u \min(\sqrt n,u^p)u^{-\sigma_i}\), bounded by splitting
at \(n^{1/(2p)}\); the leftover term is polynomial times \(n^{-1}\).
Small tiles are absorbed by increasing \(b_i\). Thus \(\sigma_i\uparrow
p/(2p-1)\).

Finally use ZC §4's iid partition: the maximum priority in radius \(4L\)
chooses a winner carrying an independent uniform grid offset modulo
\(L\) in both coordinates. Use the largest dyadic grid tile up to \(L\)
containing the site with the same winner everywhere. This partitions
equivariantly within radius \(5L\). The probability of side \(n\) is
at most \(2n/L\) by comparing maxima in radii \(4L\pm2n\) (trivial
for \(n\ge L/2\)); conditional position is uniform by stationarity.
Summing gives forced probability \(O_s(L^{-s})\) for every \(s<\sigma\).
Use independent stages from the same labels by binary splitting,
\(k_{j+1}=k_j^2,\ L_j=2^{k_j}\), overwriting from all plus with
alternating signs on the forced sets. Large \(k_1\) makes the sum of
overwrite probabilities below the desired deficiency, and sites stabilize
a.s. Stopping before the first stage with \(5L_j>R\) gives the claimed
prediction error by summing the tail. At \(T_{L_j}\) later stages affect
the causal box with probability \(O_s(T_{L_j}^2 L_{j+1}^{-s})=o(1)\)
for any fixed \(0<s<\sigma\). For a plus stage the finite-window law
on increasing events is squeezed between the stationary plus limit
by forcing and the all-plus evolution, which converges locally to that
phase by finite plus-boundary comparison. Reverse for minus stages.
This gives the two deterministic subsequences for the single final law.
