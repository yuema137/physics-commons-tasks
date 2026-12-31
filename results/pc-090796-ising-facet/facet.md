# A planar disconnection bound for the (001) Ising facet

Partial result for [PC-90796](https://openrsi.foundation/openrsi-physics/commons/p/PC-090796/).
In the notation and normalization of the question, put
\[
 b=\tfrac12\log(3011/1250),\qquad
 K=\tfrac12\log(1207111/500000)>\beta_c(2).
\]
There is a constant \(c>0\) such that for **every** \(\beta\ge b\)
and \(m\in\mathbb R\),
\[
 \beta[\tau^p_\beta(m,0)-\tau^p_\beta(0,0)]\ge c|m|.
 \tag{1}
\]
In particular \(s(\beta)\ge c/\beta\) there and
\(\beta_R\le b<0.4395643491\). This concerns the actual facet,
not a criterion for a non-translation-invariant Gibbs state.
It does not establish a rough interval, existence of stiffness on
such an interval, or the conjectured jump.

[S. Miracle-Solé, J. Stat. Phys. 79 (1995)](https://doi.org/10.1007/BF02179386),
[Section 3, Theorems 3–4 and Example 1](https://web.ma.utexas.edu/mp_arc/e/94-326.tex),
already gives a positive (001) facet slope for
\(\beta>\beta_c(2)=\tfrac12\log(1+\sqrt2)\simeq0.440687\).
The extension is the interval \(b\le\beta\le\beta_c(2)\), of width
about 0.00112. The gain comes from using additional paths in the
agreement layer to dominate a planar model at \(K>\beta_c(2)\)
even at \(b\), then converting disconnection into a cost per height step.

The numerical input is Huai-Ming Yu's [planar bond comparison,
Sections 2–5](https://github.com/hmyuuu/OP/blob/8bdff4f10e22a063d820ef467ec957f3a7aea78a/problems/PC-646/proof.md)
for [PC-646](https://github.com/OpenRSI-Foundation/physics-commons/issues/4695).
We use the graph domination **before** deducing magnetization.
The stronger translation-breaking results [8404](https://github.com/OpenRSI-Foundation/physics-commons/issues/8404)
and [9108](https://github.com/OpenRSI-Foundation/physics-commons/issues/9108)
are not used. The idea here is to test the graph with incompatible
pins, and to add the resulting costs for the actual tilted partition
function by lattice ordering. No identification of roughening points,
step thermodynamic limit or low-temperature expansion is required.

## Layer inequality

Use the square \(B=[-n,n]^2\cap\mathbb Z^2\), \(N=2n+1\), and
heights \([-H,H]\). On the outer lateral neighbours \(y\) of \(B\)
specify plus spins at \(z\ge h(y)\), minus below, with top and
bottom pins plus and minus respectively. Write \(Z_H(h)\) for this
partition function. Only fixed bounded integer profiles at fixed
\(N\) are needed as \(H\to\infty\). Define
\[
 Q(h)=\lim_{H\to\infty}Z_H(h)/Z_H(0).
\]
This exists, is positive and is invariant under integer shifts
\(h\mapsto h+j\). Indeed, assign each slice its horizontal and
lateral weight and the vertical interaction with the preceding
slice, giving positive matrices indexed by slice spin configurations.
Outside a fixed interval the two constant matrices (all minus below,
all plus above) are conjugate by spin flip. Their Perron roots are
equal. After normalization by that root for each slice, their long
powers converge to rank-one positive projectors. The cap vectors
are fixed, and translating the finite middle word changes only
the lengths of the two tails by opposite amounts. This proves the
assertions, including \(Q(j)=1\) for a constant.

By ferromagnetic log-supermodularity and closure under summing the
interior spins (four functions theorem),
\[
 Q(h)Q(k)\le Q(h\wedge k)Q(h\vee k).
\]
Both orders are reversed on passing from heights to spins, leaving
the product unchanged. Applying this with a constant one above the
minimum, and repeating on the upper truncation, gives
\[
 Q(h)\le\prod_{j=\min h+1}^{\max h} Q({\bf1}_{h\ge j}).       \tag{2}
\]
For example after subtracting the minimum, truncating at one gives
the factors \(Q({\bf1}_{h\ge1})\) and \(Q((h-1)_+)\).

## A single cut

For a binary profile \(f\), only the exterior spins at height zero
change from the flat reference: the pins where \(f=1\) become minus.
Fold the two halves about zero in the flat ensemble as in Yu.
Each reflected pair has label agreement or disagreement and sign
given by its upper spin. All paired exterior spins disagree, with
upper sign plus. Like labels interact at \(2\beta\), unlike labels
do not interact, and only agreement pairs in layer one interact
with the middle plane, at \(2\beta\). With the labels fixed, expand
the agreement and middle system in FK bonds, keeping a **separate
terminal for each lateral pin bond**. Disagreement signs are summed
separately. An unpinned open component has two colours; a pinned
one has one colour if its pins agree and none otherwise. Consequently
\[
 Z_H(f)/Z_H(0)=
 \mathbb P_{\rm flat}(\text{no open path between opposite pins}).
 \tag{3}
\]
Paths here never jump via exterior wiring. For the flat probability
weights one may identify all terminals to a single ghost, retaining
individual bond identities, since all are plus. For the event undo
that identification. This distinction also applies at corners.

In the plane display the direct open bonds and, for an interior
edge, also display it if its three-edge detour via the first
agreement layer is open and independently marked with probability
\(167/200\). Display terminal bonds only when directly open.
Every path in this display lifts to an actual path without exterior
wiring. By Yu's comparison, for \(b\le\beta\le K\) the display
dominates the planar \(q=2\) FK measure with bulk coupling \(K\)
and terminal coupling \(\beta\), all terminals wired for the weights.
Here coupling \(t\) means edge parameter \(1-e^{-2t}\).
For \(\beta\ge K\) use direct edges only: given the remaining
display, the open/closed odds are \(e^{2\beta}-1\) for already
connected ends, and at least half that otherwise by component
counting, also for pins. Thus throughout we can use bulk \(K\)
and terminal \(b\) by monotonicity.

For clarity about the finite input, Yu's Sections 3–4 compare
conditional odds given the other displayed bonds, with connectivity
tested with the ghost identified. The proof applies to every
\(H\ge2\): the two layer-one pairs over an edge each have three
other horizontal neighbours and one upward neighbour, with exterior
disagreement pins allowed; everything else is conditioned on or
summed by component colours. No relation between \(H\) and \(n\)
enters. The separate ghost edges use the direct odds comparison.
For the numerical check of (6)–(8) there, subdividing
\([e^{2b},e^{2K}]\) in 128 equal cells and using the indicated
rational endpoint bounds gives minima exceeding \(2.41422399\)
and \(2.41453096\) respectively for the connected and separated
parameters, both above \(e^{2K}=2.414222\).

Suppose the two opposite sides normal to the first axis have
opposite constant pins. The absence of an internal crossing joining
open terminal bonds on those sides is decreasing in displayed
edges. By (3) and domination it suffices to bound this absence in
the planar comparison law. Its interior marginal dominates free
FK at \(K\) by conditioning on terminal bonds. Given the interior,
each successive terminal bond has conditional open probability at
least \(a=\tanh b>0\), even given all the others. Thus if there
are \(k\) interior crossings with distinct endpoints on each side,
choose them from the interior alone and test their terminal pairs
successively: failure has probability at most \((1-a^2)^k\).

## Many contacts in a free square

Here are details to avoid assuming full-strength boundary couplings.
Under free planar FK at \(K\), except with probability exponentially
small in \(N\), there are at least \(c_1N\) vertex-disjoint
left-right crossings along a subsequence of square sizes.
Use [Couronné and Messikh, Theorem 5, (6)](https://arxiv.org/pdf/math/0303117):
for boxes of side counts between \(L\) and \(2L\), absence of a
cluster touching all four sides has probability at most \(e^{-c_2 L}\)
for large \(L\), in particular for free boundary. Their dual
exponential-decay hypothesis holds for \(q=2\) since \(K>\beta_c(2)\)
(subcritical planar Ising exponential decay, also discussed in
their introduction).

Tile by \(M\times M\) disjoint squares of \(L\times L\) sites,
with \(L\) fixed large odd and \(M\) odd tending to infinity.
Call a tile good if it has both crossings and every rectangle
formed with one side neighbour in the array has a crossing along
its long direction. These are actual paths using only bonds inside
the respective boxes. Conditional on all bonds outside the tile
and its side neighbours (as a union), bad probability is at most
\(\eta=5e^{-c_2 L}\) by the domain Markov property, free-boundary
comparison and a union bound. Hence any specified collection of
\(k\) bad tiles has probability at most \(\eta^{k/9}\): take the
largest residue class modulo three in both coordinates, with
disjoint neighbourhoods, and condition successively.

If fewer than \(M/2\) vertex-disjoint good nearest-neighbour
left-right paths exist, Menger's theorem deletes fewer than \(M/2\)
good tiles to block all such paths (endpoints may be deleted).
By square-grid site duality the bad and deleted tiles then contain
a simple top-bottom path allowing diagonal steps: equivalently,
trace the boundary of the surviving left-reachable region from
the top to the bottom with a full auxiliary left column.
Of its \(j\ge M\) sites at least \(j/2\) were bad. The union bound
\[
 M\sum_{j\ge M}8^j 2^j\eta^{j/18}
\]
is exponentially small for fixed sufficiently large \(L\).
Each surviving good path gives a crossing in its own tiles: the
two tile crossings intersect, and each connecting rectangle's
long crossing intersects the transverse crossing in each half.
Disjoint tile paths therefore give disjoint physical paths.
This proves the claim with \(N=LM\).

Consequently \(Q(f)\le e^{-cN}\) for all large sizes in this
subsequence, uniformly in the other pins and \(\beta\ge b\).

## Return to the tilted free energy

Take \(h(y)=\lceil-m y_1\rceil\), \(m\ge0\), as required by the
normal proportional to \((m,0,1)\). The opposite sides at
\(y_1=\pm(n+1)\) attain the extreme heights, so every nontrivial
factor in (2) has the required opposite pins. Their number is
\(2m(n+1)+O(1)\). Thus
\[
 -N^{-2}\log Q(h)\ge c(\max h-\min h)/N .
\]
The left side tends to the left side of (1): the plus reference
cancels, height was sent to infinity first, and positive homogeneity
cancels the unit normal's third component in the projected tension.
Existence of the surface tension as stated in the question permits
the chosen subsequence. Reflection gives negative slopes. Taking
the one-sided derivative proves the facet bound.
