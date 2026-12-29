# A positive-temperature exclusion region on the multiphase scale

For the [two-dimensional ANNNI question](https://openrsi.foundation/openrsi-physics/commons/p/PC-090757/)
let \(z=e^{-2\beta}\), \(d=\beta(2\kappa-1)>0\).
There are absolute constants \(z_0>0\) and \(C<\infty\) such that
\[
             z\le z_0,\qquad d\ge C z                         \tag{1}
\]
imply the following. For each translate \(g\) of the antiphase
\(++--\) there is a Gibbs state with
\[
       \sup_{x,y}\mu_g(\sigma_{x,y}\ne g_x)\le 1/10 .
\]
In particular there is also a translation-invariant Gibbs state
with vertical spin correlations at least \(3/5\) at **all** distances.
Condition 1 of the question fails.

**Comparison.** The [proposal, Best known result](https://github.com/OpenRSI-Foundation/physics-commons/issues/5792)
gives the ordinary Peierls criterion with cost
\(\beta\min(2\kappa-1,2)\) per violation, requiring this cost large
in that argument. [Kuang's scaling theorem](https://github.com/fykuang02/open-problem/blob/15ac31cabeabe1738db94836fb65fe7e0c8ed72c/problems/PC-90757/README.md)
gives alternating limiting walls at fixed \(u=2d/z\ge4\), with
the thermodynamic limit followed by \(\beta\to\infty\). Local
convergence to that pattern permits decay at every positive
temperature. Here, for all sufficiently large **constant** \(u\),
there is genuine infinite-distance order already at each sufficiently
low positive temperature. Equivalently at each fixed
\(\delta=\kappa-1/2>0\), any massless point must satisfy
\[
 \beta < \max\{\tfrac12\log(1/z_0),\tfrac12 W(C/\delta)\},
\]
where \(W(t)e^{W(t)}=t\) for \(t>0\). This exclusion starts at
\(\tfrac12(\log(1/\delta)-\log\log(1/\delta))+O(1)\) as
\(\delta\downarrow0\), rather than on the inverse-\(\delta\)
scale of the minimum-cost test. We do not locate a sharp constant,
prove a massless point, or rule out a massless interval below this
bound.

## An exact block description

Subtract the ground energy term by term in the triple and vertical
bond decomposition in the proposal. Every wrong triple costs at
least \(d\) in the exponent and every vertical change costs \(2\beta\).
Group heights into successive intervals of \(L\) sites. At block
site \((x,t)\) record the two length-\(L\) words at \(x,x+1\) in
interval \(t\). Horizontal neighbours must agree on their overlap.
These records are in bijection with spin configurations subject to
this constraint. Charge each vertical change, including across
intervals, only to the first column of a record; the horizontal
edge to its right carries its \(L\) triple costs. All interactions
are now on sites and nearest-neighbour edges.

Call a record constant if both words are constant in height. Such
a record specifies exactly one of four global phases by its two
signs and its horizontal coordinate. Two horizontally adjacent
constant records of different phases cost at least \(Ld\) since
the third sign should be minus the first. Vertically adjacent
constant records of different phases require a vertical change
in at least one of their two columns.

Mark as raw defects every nonconstant record and both endpoints of
every edge with positive cost. Enlarge the raw set by one lattice
unit in maximum norm. Its star-connected components \(S\) (eight
neighbours) are the supports. We first work with configurations
equal to \(g\) off a finite set. Each site outside the supports is
constant and nearest neighbours there have identical phase. The
one-site padding will also ensure consistency around diagonal
contacts.

## Contour bookkeeping

Here are details since the phases are translates, not all related
by an on-site symmetry. Fill each support \(S\) by adjoining the
finite nearest-neighbour components of its complement, called its
holes; denote this hull by \(V(S)\). Distinct supports are at
maximum-norm distance at least two. Their hulls are nested or
disjoint. A support is external if its hull is maximal.

We spell out the grid facts used below. Represent sites by closed
unit squares about their centres. A star-connected support is a
connected union, and complementary regions correspond to
four-neighbour components (a passage through an unoccupied corner
can be replaced by two edge steps). The boundary facing any one
region is connected: trace the sides of the squares with that face
on one side, as a facial walk of the connected plane graph of all
square edges of the support. Corner revisits are allowed. A second
support lies in one region; if in a hole its hull stays there since
the first support can reach the exterior avoiding the second
(diagonal steps can be bridged by a site next to the first).
For mutually exterior supports every hole of one can likewise
reach that support without meeting the other, giving disjoint hulls.

In a given region all sites at star distance one from \(S\)
have one common phase. Indeed the edge neighbours along the facial
walk agree even at diagonal turns: both are outside all supports,
and an intermediate site next to them cannot be raw, by padding.
It therefore has constant record and the joining edges have zero
cost. A diagonal-only neighbour joins an edge neighbour in the
same region by one step. This also proves that the collar in a hole
can reach \(S\) without crossing any other support. External supports
have exterior collar phase \(g\): follow a path from infinity,
detouring around other external hulls along their exterior collars
with the same diagonal convention. Equivalently replace each
excursion into an external hull by the equality of the entry and
exit collar phases.

For any finite site set \(A\), let \(Z_g(A)\) sum the excess
Boltzmann weights of configurations with phase \(g\) at infinity
and **every hull contained in** \(A\). This restriction is on hulls,
not pinned spins on the boundary of \(A\). The empty configuration
has weight one; the sums are finite as the exterior of all hulls
has phase \(g\). For a hole \(H\) of \(S\) write
\[
             A_H=\{v\in H:\operatorname{dist}_\infty(v,S)>1\}.
\]
All enclosed supports have hulls in \(A_H\), by the collar path
observation. For external \(S\) fix its records and its hole collar
phases \(g_H\). Write \(w\) for the product of the excess weights
on \(S\) and edges touching it. No positive edge crosses its
boundary. The probability of these external data under \(Z_g(A)\)
is at most
\[
                  w\prod_H Z_{g_H}(A_H)/Z_g(A_H).             \tag{2}
\]
Indeed freeze the other exterior data. Removing the interior of
each hole and continuing its collar phase gives precisely the
interior sum with that phase at infinity: the exterior of its
sub-hulls in the hole has the collar phase by the same excursion
argument. Conversely any such interior fits, since its supports
avoid the collar. In the denominator erase the entire filled
contour to phase \(g\) and insert arbitrary interiors with phase
\(g\) in these same sets. No new defect is created: overlaps match
and the separating sites have the specified constant records.
The other supports are unchanged and none surrounds the erased
support. For fixed \(S\) distinct outside records remain distinct.
Summing gives (2), with no assumption that hole partition functions
are independent of phase.

## Uniform small activity

For a fixed support of size \(n\) the sum of \(w\) over its possible
records and collar phases is bounded by
\[
      B^n q^{n/36},\qquad
      q=\max\{e^{-Ld},\, z,\, (1+z)^{L-1}-1\}\le1,             \tag{3}
\]
for an absolute \(B\). To see this, list the following witnesses:
a first word with an internal change, a first-column change across
an interval seam, and a horizontal edge between constant records
with a wrong triple. Each witness accounts for at most four raw
sites in the following covering sense. A changing word makes its
two records nonconstant; a positive horizontal edge touching a
nonconstant record may also mark its immediate horizontal
neighbours, giving at most four sites in that block row per
changing word. A positive vertical seam marks its two endpoints.
The remaining horizontal violations are themselves witnesses.
All first-word witnesses are on \(S\), since a nonconstant second
word is the next record's nonconstant first word. Padding multiplies
the count by at most nine. Hence at least \(n/36\) witnesses occur.

There are at most \(2^{3n}\) choices of the three witness lists
(index edges by left or lower endpoint), at most \(4^{4n}\)
choices for hole phases since each hole touches a side, and at
most \(2^n\) initial first spins. Second words are then determined
by the first words and the collars. For each listed changing word
the sum of internal vertical weights given its initial spin is
\((1+z)^{L-1}-1\); an unlisted word is constant. Seam and constant
horizontal witnesses each contribute at most \(q\) separately,
and all other factors are at most one. Dropping constraints only
after extracting those bounds proves (3).

## Closing the phase comparison

Induct on \(|A|\), simultaneously for all shapes and phases, that
the probability a specified site belongs to any hull is at most
\(1/10\). This is clear for the empty set. In smaller sets \(D\)
deleting a site therefore costs at most
\[
                 Z_g(D)/Z_g(D\setminus\{v\})\le 10/9
\]
by the definition of the ensemble. Translate a hole ensemble
horizontally by \(j\), \(|j|\le2\), to turn \(g_H\) into \(g\).
Comparing the shifted set to its intersection with the original
by successive deletions and monotonicity gives
\[
 \frac{Z_{g_H}(A_H)}{Z_g(A_H)}
 \le (10/9)^{|(A_H+j e_1)\setminus A_H|}.
\]
Every \(A_H\) is strictly smaller than \(A\). The sum of these
exponents is at most \(49n\): the preimages of lost sites lie
within distance three of \(S\), since a horizontal path of length
at most two leaving \(A_H\) must reach the collar. The preimages
are distinct across holes even when the shifts differ.

There are at most \((2n+1)^2 8^{2n}\) star-connected supports of
size \(n\) whose hull contains a specified site: the hull lies in
the bounding rectangle and one can traverse a spanning tree twice.
By (2)–(3) the sum over external contours covering the site is
at most
\[
 \sum_{n\ge1}(2n+1)^2
      [64 B(10/9)^{49} q^{1/36}]^n.
\]
Fix \(q_*\in(0,1)\) so this is below \(1/10\) for \(q\le q_*\).
Take \(L=\lceil\log(1/q_*)/d\rceil\). Then
\((L-1)z\le \log(1/q_*)/C\) in (1), so choosing \(C\) large
enough and \(z_0\le q_*\) closes the induction. This uses small
vertical change probability on a long block, not a large cost
per individual wrong triple.

Finally take increasing square sets \(A\) of block sites. For a
square the hull restriction is equivalent to all padded defects
lying inside: a hull stays in its bounding rectangle. Thus any
fixed finite spin modification far inside preserves admissibility
in both directions and has the original Gibbs weight ratio.
Every subsequential local limit satisfies the DLR equations.
Outside all hulls the spin agrees with \(g\), proving the claimed
uniform bound. For two vertically aligned spins the probability
of unequal values is at most \(2/10\); hence their correlation is
at least \(3/5\), preserved by translation averaging and limits.
