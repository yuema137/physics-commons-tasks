# A quadratic population obstruction and a near-arch face requirement

**Partial result for [PC-91129](https://openrsi.foundation/openrsi-physics/commons/p/PC-091129/).**
Use the original unit disks, gravity, right-angle walls and strict local
test against all simultaneous displacements. Draw the straight contact
graph of disk centers, **without** wall rays. Count sides by boundary-walk
length, counting a bridge twice if traversed twice. Let \(F\) count its
bounded faces with at least five sides. Then
\[
 \boxed{\quad N\ \ge\
 \frac{(W-2F-8)_+^2}{24(1+\sqrt2)} .\quad}                       \tag{1}
\]
In particular arches made with just triangular and quadrilateral bounded
faces, even with arbitrarily many different edge directions, need
quadratically many disks as the opening grows. The same holds whenever
\(F\le(1/2-\epsilon)W\) for fixed \(\epsilon>0\).

There is a localization not implied by the total count. Write \(f(x)\)
for the lower chain height, and \(F_H\) for those faces counted by \(F\)
whose **entire closure** lies in
\[
                 |x|<W/2,\qquad f(x)\le y\le f(x)+H .
\]
For every \(H>1\),
\[
 W\le 2F_H+8+2(H-1)+\frac{3(1+\sqrt2)N}{H-1}.                    \tag{2}
\]
For instance if \(N\le K W\) and \(0<\epsilon<1/2\), take
\(H=1+3(1+\sqrt2)K/\epsilon\). Then
\(F_H\ge (1-\epsilon)W/2-O_{K,\epsilon}(1)\): a linear population
cannot put all the needed large faces far above the arch.

**Comparison and scope.** [Zhang and Cui, proposal 9965, §§4, 7–10, 14](https://github.com/DelicateNorman/hopper-arches/blob/5c4e9778f5fb1210fdbd5d240e87065a9a89f9c7/proof.md)
give the rank and lower-chain facts used below and exclude a fixed finite
direction menu for unbounded width. [Soga, 10561, Parts I–III](https://github.com/gawakkyu0603-bit/physics/blob/49810b82790525eb0aaa798898b97f8c49c56c49/OpenRSI-Physics/physics-commons-pc91129/solution.md)
obtains \(W\le N\operatorname{arsinh}(101/237)+O(1)\) by layer counts.
Here the new test counts independent rotations of edge classes in a
moving convex window, rather than contact rows in a fixed number of
layers. It rules out even subquadratic populations with sparse large
faces. It does not improve the unconditional linear coefficient or settle
existence when both the population and the contact structure are free.

## 1. Inputs from strict stability

We may assume \(W>0\). The active distance and wall rows have trivial
common kernel: otherwise translate each center along its kernel velocity,
choosing the sign with nonpositive total vertical velocity. The active
squared distances have zero linear and nonnegative quadratic terms, the
walls are linear, and inactive constraints have slack. This contradicts
strictness. Each contact component meets both walls; otherwise translation
down the single incident wall, or straight down if free, lowers the energy.
No connectivity assumption on the entire graph is needed. A component
cannot be enclosed by a cycle of another component: it would have a
wall contact strictly inside a polygon contained in the wedge.

We recall the lower-chain argument to make precise which properties are
needed. At every center there must be nonvertical contacts to left and
right, counting the outward continuations of the reaction lines at the
walls; otherwise a horizontal displacement alone is feasible at unchanged
height. Draw the left rays with slope 1 and the right rays with slope
\(-1\). Nonvertical edges extend to left-to-right paths. Contact segments
cannot cross by unit separation, and the rays are outside the wedge.
The lowest graph is continuous, lies below all centers, and its finite
part is a chain between the walls. At an interior wall point the
corresponding exterior ray would take precedence on that side, so only
the ends of the chain touch walls.

The gravity gradient is a nonnegative combination of the active rows
by finite-dimensional cone duality: otherwise a straight feasible descent
exists by the same squared-distance argument. Orient horizontal force
flow left to right. At each lower vertex the common incoming and outgoing
horizontal magnitude times the difference of the incoming and outgoing
chain slopes is at least one. Indeed the incoming chain is steepest among
incoming contacts, the outgoing chain least steep among outgoing contacts,
and any vertical contact pushes down. Thus successive finite edge angles
strictly decrease in \((-\pi/4,\pi/4)\). In particular \(f\) is concave
and 1-Lipschitz on the span, which contains \([-W/2,W/2]\) since each
endpoint has height at least \(W/2\). The graph of \(f\) on this interval
is made of actual contact edges. No bounded face extends below it there:
a point strictly below the graph can escape vertically downwards, as the
vertical segments also have both endpoints on or above the graph.

## 2. A rotation count inside a convex window

Take a bounded convex window containing no wall contacts and with no
centers on its boundary. Keep the induced graph \(G\) of its centers.
Write \(q\) for the number of contacts from these centers to omitted
centers. Each bounded face of \(G\) is an original bounded face: its
closure lies in the convex hull of the retained vertices, hence inside
the window. No omitted vertex can be inside it, and no extra edge can
enter its interior without crossing its boundary or having an endpoint
there (an edge joining retained endpoints was already kept). Nor can
there be a separate component of \(G\) enclosed by a cycle of another:
its path to a wall would have to cross the enclosing cycle. Thus bounded
faces have single boundary walks. In particular a walk of length three
or four bounding positive area is a triangle or a simple quadrilateral.

Make equivalence classes of unoriented edges of \(G\) by identifying
all three sides of each triangular bounded face, and opposite sides
of each quadrilateral bounded face, taking transitive closure. Write
\(k\) for the class count and \(b\) for the number of remaining bounded
faces. Then
\[
                              k\le 2b+q.                         \tag{3}
\]
Indeed assign a scalar \(\alpha_C\) to each class. For an oriented edge
\(uv\) in that class prescribe the velocity difference
\[
                 v_v-v_u=\alpha_C J(p_v-p_u),
\]
where \(J\) is rotation through a right angle. Around a triangle the
sum is zero. A simple equilateral quadrilateral is a rhombus (the two
other corners lie at the two circle intersections about a diagonal),
so opposite oriented boundary vectors cancel separately. Each other
bounded face requires at most two scalar equations for zero sum. These
sums suffice: every simple cycle is the oriented sum of enclosed facial
walks by cancellation, and closed walks decompose into cycles and
backtracks. Integrate along paths starting with zero velocity at one
root per component. This gives a linear assignment, injective in the
surviving class parameters since each class has a unit edge. Set all
outside velocities to zero. The \(q\) crossing contacts cost at most
\(q\) further scalar equations; all internal bars already have zero
length derivative. If \(k>2b+q\), the resulting nonzero vector violates
the kernel test.

Within a class all unoriented directions agree modulo \(\pi/3\).
Thus in any interval where the chain angles have range strictly less
than \(\pi/3\), each retained chain edge supplies a different class.
This use of angle variation does not assume a direction menu for the
packing.

## 3. Moving the cuts

Put \(J_0=[-W/2,W/2]\). Choose a split \(x_0\in J_0\) so that on each
side the chain angles lie in a single closed quadrant half-interval
\([0,\pi/4]\) or \([-\pi/4,0]\). This is possible by monotonicity,
using an endpoint if necessary. For \(1<t<H\), take two windows: in
each of the subintervals of \(J_0\) cut at \(x_0\), remove length \(t\)
at each end (use the empty set if exhausted), then take
\[
                           0<y<f(x)+t
\]
over its remaining open interval. These windows are convex by concavity.
No wall center can have \(|x|<W/2\). Boundary coincidences occur at
only finitely many parameters for the disk centers.

The two remaining lengths sum to at least \(W-4t\). Each interval
loses at most two units of projected length to incomplete chain edges
at its ends, and a full edge projects to at most one. Hence by (3),
adding over the two windows,
\[
              W-4t-4\le 2F_H+q(t),                               \tag{4}
\]
where \(q(t)\) is the sum of the crossing counts. The windows are
disjoint; their bounded faces lie in the required band by Section 1.

For a center in \(J_0\) let \(g(x)\) be the distance to the nearest
of the two endpoints and the split, and set \(g=0\) outside \(J_0\).
This is 1-Lipschitz. Extend \(f\) constantly beyond the two endpoints
of \(J_0\), a 1-Lipschitz extension for this calculation. Membership
in the union of the windows is exactly
\[
                         y-f(x)<t<g(x).
\]
The windows are separated by at least \(2t>1\), so a unit edge cannot
join the two interiors. Its contribution to the integrated crossing
count is bounded by the sum of the endpoint differences of the two
thresholds: disagreement requires disagreement in at least one of the
two inequalities. The respective bounds are \(\sqrt2\) by Cauchy–Schwarz
and 1 by the Lipschitz property. Unit separation gives degree at most
six by the angle bound at a center. Consequently
\[
                   \int_1^H q(t)\,dt\le 3(1+\sqrt2)N.
\]
Averaging (4) proves (2). Replacing \(F_H\) by \(F\) and choosing
\(H-1=\sqrt{3(1+\sqrt2)N/2}\) gives (1).
