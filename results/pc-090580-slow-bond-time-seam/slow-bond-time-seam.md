# A time-ordered resampling bound for the slow bond

**Claim (milestone 1 of [PC-90580](https://github.com/OpenRSI-Foundation/physics-commons/issues/4168)).**
For all sufficiently small positive \(\epsilon\),
\[
                 \Delta(\epsilon)\ge \exp(-\epsilon^{-7}).
\]
Thus the constants in the requested asymptotic bound are \(C=1,a=7\).
No numerical onset or sharp exponent is claimed.

This is a quantitative variant of the off-axis reinforcement, barriers
and sequential resampling method of Basu, Sidoravicius and Sly
([BSS](https://arxiv.org/abs/1408.3464), §§3–6,13), who proved strict
positivity. Their stated scale family in §2.3 has only order
\(\log\log n\) scales. We do not assume uniformity in their parameters.
The upper bounds of [#5468](https://github.com/OpenRSI-Foundation/physics-commons/issues/5468)
and [#5904](https://github.com/OpenRSI-Foundation/physics-commons/issues/5904)
(the latter \(\exp[-c\log^2(1/\epsilon)]\)) do not give a lower rate.
Here a comparison to **later points of the original geodesic** makes
fixed-cost walls sufficient. A time seam controls *all* intermediate
environments by only two passage estimates. Before the first overtake,
the still optimal path identifies the resampled box. This costs just
the number of time slices, polynomial in the inverse tolerance.

## 1. Conventions and ordinary estimates

Write \(t=x+y,z=x-y\); use the parity sublattice, with steps
\((1,\pm1)\). Weights are iid mean-one exponentials on the whole lattice.
Count vertices on a path on the half-open time interval \([s,t)\).
Thus path values add exactly. Write \(T\) for the maximum and call
value minus twice elapsed time the excess. The shape for duration \(l\)
and displacement \(d\) is
\[
 g(l,d)=l+\sqrt{l^2-d^2},\qquad
 d^2/(2l)\le 2l-g(l,d)\le d^2/l.
\]
The external inputs used below are:

* [Sarkar, Sly and Zhang (SSZ)](https://arxiv.org/abs/2109.04563),
  Theorems 2.1 and 2.2: mean error \(O(l^{1/3})\) at slope zero,
  exponential tails on scale \(l^{1/3}\) around shape for slopes in
  compact subsets of \((-1,1)\), also for the supremum above and
  infimum below shape between first and last thirds of a time
  parallelogram of width comparable to \(l^{2/3}\) in such directions.
  For wider fixed multiples use a bounded cover. The missing final
  vertex costs at most the maximum single weight in the boxes used.
* [Johansson, Shape fluctuations and random matrices, Theorem 1.6, (1.22)](https://arxiv.org/abs/math/9903134),
  exponential point-to-point Tracy–Widom convergence on the diagonal.
  In particular either tail beyond any **fixed** multiple of \(l^{1/3}\)
  has positive limiting probability. The half-open convention does not
  affect this.

Here and below integer roundings of transverse coordinates are to the
nearest allowed parity (error at most one). We use dyadic \(r\), write
\(w=r^{2/3},u=r^{1/3}\), and work in local coordinates about a time
and a transverse center. A capital spatial coordinate \(Z=z/w\) is
relative to that center; time arguments such as \(-4r\) are relative
as well.

**Local regularity.** For any desired small failure probability, a
fixed \(K\ge1\) suffices, for all large \(r\), for the following
simultaneous estimates in the time interval \([-24r,24r]\), \(|z|\le
60r\). For all comparable endpoints (meaning joined by a directed
path), let \(l\) be duration, \(d\) displacement,
\(M=\max(|Z_1|,|Z_2|)\), and
\[
 E_K(l,M)=Ku[1+\log(2+M)+\log^+(r/l)](l/r)^{1/3}.
\]
For \(l\ge\sqrt r\) and \(|d|\le l/2\),
\[
                    |T-g(l,d)|\le E_K(l,M).                 \tag{1}
\]
For all durations and slopes,
\[
 T-2l\le -d^2/(2l)+C K u[1+\log(2+M)]                       \tag{2}
\]
(zero durations omitted), with an absolute \(C\).

Here are details of the uniformity. Group \(l\in[h,2h]\) dyadically
and \(1+M\) in dyadic ranges with upper endpoint \(A\ge2\). For
\(|d|\le l/2\) discretize both endpoint positions in bins of width
\(c h^{2/3}\) and both times in bins of width
\(ch/(1+A(r/h)^{2/3})\), using singletons if below one. The number
of bin quadruples is polynomial in \(A,1+r/h\), uniformly in \(r\).
For any occupied quadruple choose a representative pair. Variation
from its line at the perturbed times is \(O(c h^{2/3})\), since its
absolute slope is at most \(2Aw/h\). Extend the line by a tenth of
the duration at either end and use SSZ Theorem 2.2 with \(c\) small;
the pairs lie in the end thirds, and the slope stays in a fixed compact
range (rounding the enclosing parallelogram is harmless). The
exponential tail summed over these bins and dyadic ranges gives (1).
For \(|d|>l/2,\ l\ge\sqrt r\), with probability tending to one
simultaneously \(T\le 2l-d^2/(2l)\): on \(1/2\le |d|/l\le 0.99\)
there is a strictly positive linear margin by the exact shape and
SSZ Theorem 2.1. Beyond 0.99 increase the smaller Cartesian increment
to \(\lceil .01 l\rceil\); the resulting shape is at most \(1.3l\)
for large \(l\), below \(1.5l\). A union bound over polynomially many
pairs suffices. For \(l<\sqrt r\) the same upper bound with additive
\(o(u)\) holds: for \(l\ge\log^4 r\) use the same steep argument
and for compact slopes use \(C l^{1/3}\log^2 r=o(u)\) in the point
tail. For shorter durations use the maximum weight \(O(\log^2 r)\)
over the box. The same maximum absorbs endpoint conventions in (1).
Taking the bounded supremum of \(x^{1/3}(1+\log^+(1/x))\) for
\(0<x\le48\) proves (2). The estimates only involve weights in the
time interval, regardless of where the maximizing paths go.

Two positive-probability consequences will be useful.

**High strip.** Between the time ends of an interval of length \(r\),
at the same transverse coordinate, a path staying within \(w\) of
that coordinate has excess at least \(H u\) with probability bounded
below for any fixed \(H>0\). Indeed on a duration \(s\) the unrestricted
excess exceeds \(s^{1/3}\) with probability bounded below. By (2) at
scale \(s\), except with arbitrarily small probability a maximizing
path with that excess cannot reach distance \(B s^{2/3}\) for large
fixed \(B\): split at a farthest point and use the quadratic penalty
against \(O(1+\log(2+B'))\) at actual scaled distance \(B'\ge B\).
Divide \(r\) into a fixed dyadic number \(j\) of independent time
pieces with \(B j^{-2/3}<1,\ j^{2/3}>H\) and concatenate.

**Low wall.** In an interval of duration \(r\), the event that all
paths staying in \(|z|\le B w\) have excess at most \(-H u\) has
probability bounded below for fixed \(B,H>0\). To see this, partition
each endpoint interval into bins of width \(\eta w\). For each pair
of bins extend the time interval at both ends by \(\lambda r\)
(rounded to even integers), using the transverse coordinates of the
respective bin centers at the two new ends. By the doubled-duration
comparison below, with probability
at least \(p_H>0\) the extended excess is below \(-(H+3)u\), uniformly
for \(0<\lambda<1/4\) fixed and large \(r\). Choose \(\lambda\) small
and then \(\eta\) small. By SSZ Theorem 2.2 the two short connectors
to every point of the respective bins have excess at least \(-u\)
except with probability \(<p_H/2\): the shape cost is
\(O(\eta^2/\lambda)u\) and the fluctuation scale is
\(\lambda^{1/3}u\). Concatenation gives the desired low bound for
that bin pair. Intersect the finitely many decreasing events using
Harris's inequality.

For this comparison concatenate two independent
passages of the same duration with opposite transverse displacements.
Their sum is bounded by the diagonal passage of twice the duration.
If that diagonal excess is below \(-2(H+3)u\), at least one of the
two excesses is below \(-(H+3)u\). The two have the same law by
reflection, so half the diagonal lower-tail probability suffices.
This is the only lower-tail comparison required.

## 2. Typical locations without any small tolerance parameter

Let \(\Gamma\) be the almost surely unique maximizing path from the
origin to \((n,n)\), with \(n\) dyadic. Use \(n^{1/2}\le r\le n^{3/4}\)
dyadic. We record the following counting fact. At grid times \(ir\)
code \(\Gamma\) by its transverse bin \(j_i=\lfloor z(ir)/w\rfloor\).
Write \(N=2n/r\). With probability tending to one, uniformly in this
range in the sense of uniform error probabilities,
\[
                 \sum_{i<N}(j_{i+1}-j_i)^2\le C_0 N .         \tag{3}
\]
Indeed for a prescribed transition of difference \(d\), the supremum
of excess over its endpoint bins, divided by \(u\), is bounded above
by \(-c d^2+Y\) with \(\Pr(Y>s)\le C e^{-cs}\) for \(s\ge0\),
uniformly. For slopes up to \(0.8\) use SSZ Theorem 2.2 in a bounded
cover of the two bins and the shape penalty (absorbing bounded \(d\)).
For steeper slopes there is a linear shape deficit; the point estimates
and enlargement used above give the bound after a polynomial union
over endpoints: the slack of order \(r\) absorbs the polynomial,
leaving an exponential tail in \(s\). Infeasible pairs are ignored.
For a fixed code these bounds use independent time intervals.
For small fixed \(\theta>0\), the probability of excess at least
\(-Nu\) along a prescribed code is at most
\(e^{C N-c\theta\sum d^2}\) by the exponential moment bound.
Sum over codes starting at zero, reserving half the exponent for
\(\sum d^2>C_0N\) and using \(\sum_{d\in\mathbb Z}e^{-c\theta d^2/2}<\infty\).
The unrestricted maximum exceeds that threshold with probability
tending to one by SSZ Theorem 2.1. This proves (3); the same summation
shows there are at most \(e^{C_1N}\) codes satisfying (3).

Consider centers at \(ir\), \(i\) a multiple of 64, in the middle
half of total time. There are \(\asymp N\) centers. Use the transverse
center given by the lower endpoint of bin \(j_i\), rounded to even
parity. For any family of tests on these boxes of time radius \(24r\)
with failure probability at most \(\eta_0\) per deterministic box,
the expected fraction failing along the selected code is at most
\(1/10\) for sufficiently small absolute \(\eta_0\) and large \(n\).
Indeed for each code independence gives at most
\(2^N\eta_0^{cN}\) probability of even \(1/20\) failures as a fraction
of centers. Union bound over the codes and use (3). Tests may include
independent auxiliary variables per box. Also by (3) at most \(1/20\)
of centers have either \(\Gamma(\pm20r)\) outside a fixed scaled
distance \(B_0\) from the selected center, on the event (3); use
Cauchy–Schwarz on the disjoint runs of 40 increments. Here and below
we write \(\Gamma(t)\) for the vertex at the indicated relative time.

At boxes passing (1),(2) with fixed sufficiently large \(K_0\) and
the endpoint bound, the entire path between \(\pm20r\) lies in
\(|Z|\le A\) for a fixed \(A\ge 4\). Indeed its total excess is bounded
below by \(-C u\) by (1); splitting at a farthest point in (2) gives
a negative quadratic plus a logarithm as in the high-strip argument.
Every subsegment there has excess bounded in absolute value by \(C u\)
by (2) on the complementary pieces. Finally with probability at least
\(0.99\) the entire original path has \(|z|\le C_2 n^{2/3}\), by the
same argument at scale \(n\) with endpoints fixed. All constants in
this paragraph are chosen before the next tests.

## 3. The switch and the exterior inequalities

At such a center put the switch box \(D\) at times \([-r/2,r/2)\)
and transverse coordinates \(|Z-M|\le 2\), with \(M=10(A+2)\).
Use an independent fresh field on \(D\). The **final** field replaces
all of \(D\); the **original** field replaces none. A path from
\(\Gamma(-r)\) to \(\Gamma(r)\) via the central transverse coordinate
of \(D\) at its two time ends has connectors of excess at least
\(-C_3u\) each by (1) in the original field. Their weights are
outside \(D\). By the high-strip estimate, with fixed probability
\(p>0\) the fresh field provides an internal passage making this
path strictly better than \(\Gamma\); choose \(H>2C_3+C\) with \(C\)
the subsegment bound above. Call this fresh event \(F\).

We also require (1),(2) for the final field with a larger fixed \(K_1\).
To handle selection of the bin by the original path, proceed as follows:
for each deterministic bin the final field is iid, so the probability
over original weights that its conditional failure probability given
the original field exceeds \(p/8\) can be made at most \(\eta_0\)
by Markov's inequality. Apply the counting fact of §2 to this test;
the conditional probability is a function only of original weights in
the indicated time interval. In particular a positive fixed fraction in expectation
of centers satisfy all original conditions and have conditional
probability at least \(p/2\) of \(F\) and final regularity. In what
follows only this last assertion is needed.

We specify carefully which consequences to retain before imposing
walls. Let \(P(a)\) be the optimal original value from the source to
a vertex \(a\) at \(-4r\), and \(S(b)\) the value from \(b\) at \(4r\)
to the destination. Use only reachable vertices with \(|Z|\le6r^{1/3}\).
For \(X=|Z_a|,\ Y=|Z_b|\) we have
\[
 \begin{split}
 P(a)-P(\Gamma(-4r))&\le u(C_4+X^2/12),\\
 S(b)-S(\Gamma(4r))&\le u(C_4+Y^2/12).                       \tag{4}
 \end{split}
\]
Indeed append an original passage from \(a\) to \(\Gamma(20r)\).
Its duration is \(24r\), its slope is below \(1/2\) in absolute
value for large \(r\), and (1) bounds the lost excess by
\(u[(X+A)^2/24+C(1+\log(2+X+A))]\). Compare with the optimal prefix
of \(\Gamma\), and absorb the linear and logarithmic terms into the
constant and the indicated quadratic. Reverse time for the other
bound. Crucially, (4) itself depends only on weights outside the
two future walls and on the specified path. We will not require the
long connectors proving it to survive conditioning.

Retain the following joint event, indexed by the actual path \(\gamma\):
it is optimal, satisfies the spatial bounds of §2 and the subsegment
excess bounds along itself; (4) holds; the two short connectors have
the indicated lower bounds; \(F\) holds. Retain (2) in both fields
and (1) in both fields **only for pairs with times in**
\([-r/2,r/2]\). This event has probability bounded below on average
over centers by the preceding paragraphs. In particular the grid
bin and \(D\) are determined by \(\gamma\).

## 4. Localization by two fixed walls

Replace \(D\) up to any time seam, leaving the rest original. Every
path in this intermediate field is a concatenation of a final-field
piece and an original-field piece, split at the seam. Suppose a path
beats \(\gamma\). It visits \(D\), and its positions \(a,b\) at
\(\pm4r\) are within the range in (4) by unit speed for large \(r\).
All positions between them are in the regularity box. The path's
excess on this interval is at least
\[
                 -u[C_5+(X^2+Y^2)/12]                       \tag{5}
\]
by (4) and the subsegment bound. In fact its maximum absolute scaled
coordinate \(B'\) on this interval is bounded by a fixed \(B\).
To verify, split at a visit to \(D\), a farthest point and the seam.
By (2) the excess divided by \(u\) is bounded above by
\[
 C_6(1+\log(2+B'))-
 \sum_{\rm pieces}\frac{(\Delta Z)^2}{2(\Delta t/r)} .
\]
By Cauchy–Schwarz the sum is at least
\(((X-M-2)_+^2+(Y-M-2)_+^2)/9\), since the visit splits the
interval into durations at most \(4.5r\). It is also at least
\((B'-M-2)_+^2/16\) by using just the portion between the farthest
point and the visit. Take \(7/8\) of the first bound and \(1/8\) of
the second. Since \(7/72>1/12\), comparison with (5) bounds \(B'\).
Moreover splitting additionally at any two times shows
\[
              |\Delta Z|^2\le C_7\,\Delta t/r                \tag{6}
\]
on the interval, with a fixed constant: use (5), the bounded logarithm
and Cauchy–Schwarz on the intervening pieces. All these conclusions
are deterministic on the retained event, independent of seam number.

Put walls in the time intervals \([-3r,-2r)\), \([2r,3r)\), within
\(|Z|\le B+1\), excluding vertices of \(\gamma\). In each demand that
every crossing staying in the band and avoiding \(\gamma\) at all
counted times have excess at most \(-H_*u\). The event depends only
on the wall weights (the terminal vertex is uncounted). For a fixed
path it has probability bounded below by a constant by the low-wall
estimate, since forbidding visits only reduces the list. The band
may be enlarged by one scaled unit in applying that estimate to allow
the last step. Choose \(H_*\) so large that (5) is impossible if either
wall is traversed without meeting \(\gamma\): the other pieces split
at the seam have total upper excess bounded by a fixed multiple of
\(u\) by (2) and \(B'\le B\).

For fixed \(\gamma\), condition on everything except these two sets
of wall weights. The retained event is decreasing in them: optimality
against other paths is decreasing, (2) is an upper test, and all
lower tests, (4), and the path's own weights are unaffected. The
fresh field is independent and the bin is fixed in this calculation.
Harris's inequality for the product wall weights therefore retains
a fixed fraction of the probability. Sum over the disjoint choices
of optimal path. Thus on average over centers our joint event with
both walls still has probability bounded below by a fixed \(p_*>0\).
Every beating path now meets \(\gamma\) in each wall and may be
spliced to it outside these meetings without losing its strict
advantage: the discarded prefix and suffix are unmodified and
\(\gamma\) was optimal there.

## 5. A polynomial price for a near tie

Let \(J\) be the first power of two at least \(\epsilon^{-4}\), and
assume \(r\ge J^2\). Move the seam in \(J\) steps of duration \(r/J\).
At the final step there is a strict improvement by \(F\). At the
first winning step take a beating path spliced as above. On the
changed slice its endpoints have bounded scaled coordinates and by
(6) their absolute slope is at most \(C\sqrt J/r^{1/3}\), below
\(1/2\) for our scales below. The new piece has at most the final
passage value there; in the preceding field use the optimal original
passage between the same endpoints. By (1) for both fields in the
switch time interval, the loss is at most
\[
                   C_8 u J^{-1/3}(1+\log J).                 \tag{7}
\]

The resulting path in the preceding field agrees with \(\gamma\)
outside \([-3r,3r]\), loses at most (7), and still spends at least
\(\alpha r\) vertices in \(M-4\le Z\le M+4\) for a fixed \(\alpha>0\).
Indeed (6) gives a fixed time neighborhood in this band around the
visit to \(D\); deleting the changed slice costs at most \(r/J+1\)
vertices. This neighborhood is strictly between the two walls.

For each deterministic bin and step the preceding field has exactly
the original iid law before imposing any events. Its optimizer is
still \(\gamma\) on the first-win event, since \(\gamma\) misses \(D\)
and ties have probability zero for these finitely many iid fields.
Thus the selected bin can be read from that field's own optimizer.
For each step, summing over bins the probabilities of the corresponding
output success events costs at most the ordinary probability of success:
under one iid law those events specify disjoint optimizer bins.
Summing over steps, we conclude that in an ordinary field the expected
number of successful centers is at least \(c n/(rJ)\). Success means
the spatial bounds on \(\gamma\) from §2 and existence of the preceding
near-optimal alternative with the stated band occupation. No lower
bound on a conditional density after many replacements was used.

## 6. Reinforcement and the infinite-volume limit

Take \(n=2^{\lceil\epsilon^{-6}\rceil}\). Use every other dyadic
exponent between \(n^{1/2}\) and \(n^{3/4}\), hence at least
\(c\epsilon^{-6}\) scales with ratios at least four. All large-scale
requirements above hold for sufficiently small \(\epsilon\), including
\(\sqrt J/r^{1/3}=o(1)\). At each success choose one alternative
measurably before reinforcement. Reinforce the integer line \(z=h\)
by independent additions of a Bernoulli \(\epsilon\) times an independent
rate \(1-\epsilon\) exponential at each vertex, as in SSZ §2. This
gives the stipulated exponential law by Laplace transforms.

For this center use only offsets in its indicated band, and count
as gain the positive part of the additions on its alternative inside
the replacement interval minus (7). Summed over offsets its conditional
expected gain is at least
\[
 \alpha\epsilon r-C_9 w u J^{-1/3}(1+\log J)
                      \ge \alpha\epsilon r/2
\]
for sufficiently small \(\epsilon\). All bands are within
\(|h|\le C_{10} n^{2/3}\) by the spatial bounds. For any fixed offset
the contributing intervals are disjoint. Within a scale this follows
from spacing. For overlapping different scales the smaller center is
within \(6r\) of the larger center of scale \(r\), so the two bin
centers differ by at most \((A+2)w\) by the larger spatial bound.
The smaller band's upper edge relative to the larger center is at most
\([A+2+(M+4)4^{-2/3}]w<(M-4)w\).
Thus for each line all positive gains can be realized simultaneously
by splicing, ignoring nonnegative additions elsewhere.

After averaging the offsets there is a deterministic \(h\) with
expected passage at least
\[
 4n-C_{11}n^{1/3}+c_{12} n^{1/3}\epsilon^{-6}\epsilon/J
                         \ge 4n+n^{1/3}
\]
for sufficiently small \(\epsilon\), by SSZ's mean bound and
\(J<2\epsilon^{-4}\). Concatenate arbitrarily many copies along
the diagonal direction, keeping this same offset. Equivalently
translate the segment so the reinforced line is the actual diagonal,
starting at a nonnegative vertex with transverse coordinate \(-h\)
and one Cartesian coordinate zero. Join the first and last endpoints
to the diagonal by nonnegative-weight paths at total extra diagonal
size \(|h|\), paid only once. For \(j\) copies the expected diagonal
passage at size \(jn+|h|\) is at least \(j(4n+n^{1/3})\). Taking
\(j\to\infty\) gives \(\Xi\ge n^{-2/3}\).
Consequently \(\Delta\ge n^{-2/3}/20\ge e^{-\epsilon^{-7}}\)
for all sufficiently small \(\epsilon>0\). The half-open convention
changes no time constant. This does not determine the predicted
inverse-first-power exponential scale.
