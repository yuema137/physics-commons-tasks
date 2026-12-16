# What is checked, and why it is exact

The submitted object is one finite convex polyhedron with rational data.
No differential equation, optimizer tolerance or experimental input enters
the verdict. All decisive comparisons are signs of integer expressions.

## 1. Input normalisation

Every number is an exact rational. A vertex (x, y, z) becomes the reduced
homogeneous integer vector (X, Y, Z, W) with W > 0. A half-space
a·x ≤ b becomes a primitive integer vector (a1, a2, a3, b). Multiplying a
half-space by a positive rational changes nothing. The input is rejected
if b ≤ 0, so that the origin is strictly inside every half-space, or if a
normal is zero, or if two rows coincide.

## 2. Exact convex hull (untrusted)

Vertex input uses the points themselves. For half-space input, write
d_j = a_j / b_j, the "polar points", stored homogeneously as
(a_j, b_j). Because 0 is interior,
P = {x : d_j·x ≤ 1} is bounded iff 0 is interior to Q = conv{d_j}.
Facets of Q correspond to vertices of P: the facet plane A·y + D = 0,
with D < 0, gives the vertex (A, B, C)/(−D). Vertices of Q correspond to
facets of P, and edges of Q to edges of P. A polar point that is not a
strict vertex of Q is a half-space that is redundant or that touches P only
in an edge or a vertex. An exact zero of D means 0 lies on ∂Q, so P is
unbounded. Both cases are rejected.

The hull is an exact Quickhull on homogeneous integer points, as in
Barber, Dobkin and Huhdanpaa (1996). A face is "visible" from a point only
for a strictly positive plane value. Coplanar triangles are then merged
into polygons by comparing primitive plane vectors. The hull is used only
as a proposal; Section 3 proves its output correct. If some submitted
element is not a strict vertex of the hull, the checker recomputes and
certifies the hull of the remaining elements. It then checks exactly that
the excluded element lies inside the certified polytope (vertex input), or
that its half-space contains every certified vertex (half-space input).
Only after that check does it return `invalid`. A failure of either step
is an internal error, never a verdict.

## 3. Certificate that the complex is the boundary of the polytope

Let K be the proposed complex: rational vertices, and faces f with integer
planes a_f·x = b_f and vertex cycles. The checker verifies exactly:

* **C1.** Each vertex of a face lies on the face's plane.
* **C2.** Each face cycle is strictly convex about its outward normal.
  This means ((v−u)×(w−v))·a_f > 0 at every corner. The cycle also winds
  exactly once. The test counts half-plane transitions of the edge
  directions in an orientation-preserving coordinate projection.
* **C3.** Every directed edge occurs exactly once, and so does its
  reverse. The faces around each vertex form one cycle. The face graph is
  connected and V − E + F = 2.
* **C4/C5.** Every vertex v not on face f satisfies a_f·v < b_f strictly.

**Claim.** C1–C5 imply that K is exactly the boundary complex of the
polytope R = conv(vertices) = ∩_f {a_f·x ≤ b_f}. In particular F, E, V are
its true face, edge and vertex numbers. For half-space input, R is the
submitted polytope.

*Proof.* By C5 every plane a_f·x = b_f supports R. By C1 and C2, the face
polygon f is a two-dimensional convex polygon in R ∩ {a_f·x = b_f} ⊂ ∂R.
The polygons form a closed, connected, oriented surface |K| (C3). The
inclusion map g: |K| → ∂R ≅ S² sends every face onto a region of ∂R. It
preserves orientation, because the cycles are counter-clockwise about the
outward normals (C2).

The relative interiors of different faces have disjoint images. A
relative interior point of polygon f has a planar neighbourhood inside R.
A support plane through that point therefore contains the neighbourhood,
so it is the plane of f. By C5, no other face lies in that plane.

So a generic point of ∂R has at most one preimage, with local degree +1.
The degree of g is then 0 or 1. It is not 0, since some points have a
preimage. Hence every generic point of ∂R is covered exactly once. Since
|K| is compact, g(|K|) = ∂R.

Every facet of R therefore lies in one of the planes a_f·x = b_f, and is
covered by the single polygon in that plane. So the facets of R are
exactly the polygons. The polygon corners are strict (C2), so they are
exactly the vertices of R. Finally,
R ⊆ ∩_f {a_f·x ≤ b_f} ⊆ ∩_{facets} = R. ∎

### 3b. How C5 is established: a linear-size local certificate

The checker normally proves C5 from two local conditions, both checked
exactly in time linear in E:

* **L1 (star shape).** A rational point o lies strictly inside every face
  plane. For half-space input o is the origin; otherwise it is a 2^-60
  rounding of the vertex mean. One ray from o meets the relative interior
  of exactly one fan triangle, and meets no triangle edge or vertex.
  Directions are tried from a fixed list until one is generic.
* **L2 (local convexity).** At every vertex v, take any two faces f ≠ g
  through v. Every vertex of g that is not on f satisfies
  a_f·x < b_f.

*Proof that C1–C3, L1 and L2 imply C5.* By C2 and L1, every fan triangle
(v₀, v_i, v_{i+1}) has det(v₀−o, v_i−o, v_{i+1}−o) = λ(b_f − a_f·o) > 0,
with λ > 0. So radial projection from o maps each triangle onto a
spherical triangle, preserving orientation. Across an edge, the two
adjacent triangles have opposite orientations of the edge, so their
images lie on opposite sides of it. The radial map ρ: |K| → S² is
therefore a local homeomorphism except possibly at vertices, where it
might wrap several times around. Its degree is the number of preimages
of a regular value, with every local degree +1. L1 exhibits a regular
direction with one preimage, so deg ρ = 1. A vertex at which ρ wrapped
k ≥ 2 times would give nearby regular values at least k preimages,
contradicting degree 1. Hence ρ is a homeomorphism.

The set R = {o + t(x−o) : x ∈ |K|, 0 ≤ t ≤ 1} is then compact,
connected and star-shaped, with ∂R = |K|. It is locally convex at every
point. Interior points are trivial. Near a point inside face f, R is the
half-space a_f·x ≤ b_f, because o lies on that side. At a vertex v, every
face through v lies in the cone C_v = ∩_{f ∋ v} {a_f·x ≤ b_f} by L2.
These faces form an embedded disc in ∂C_v. By invariance of domain the
disc fills ∂C_v near v, so R coincides with the convex cone C_v near v.
Points inside edges are covered by the same argument at an endpoint.

By the Tietze–Nakajima theorem (a closed, connected, locally convex
subset of Rⁿ is convex), R is convex. Each face plane supports R locally
along a two-dimensional piece of ∂R, so it supports R globally. Suppose a
vertex x not on f satisfied a_f·x = b_f. Then the convex set R ∩
{a_f·x = b_f} would be a connected flat region of ∂R covered by at least
two faces in the same plane. Two of these would share an edge, which
contradicts L2 strictly. So C5 holds. ∎

If no suitable o or generic ray is found, the checker falls back to the
global test below. That never changes a verdict, only the running time.
The test suite checks that a non-convex, star-shaped closed surface (a
cube with an inward dent) is rejected by L2 and also by the global test.

### 3c. Global fallback

The fallback checks C5 directly without all-pairs work. The vertices are
placed in a k-d tree with leaves of size at most 8. The box of each vertex is rounded
outward to integers at scale 2^64. A tree node is pruned for face f only
when the maximum of a_f·x over the node's integer box is strictly smaller
than b_f·2^64. Pruning is therefore always sound. Vertices in unpruned
leaves are tested exactly.

## 4. Centroid

Choose the origin as apex and triangulate each face cycle as a fan from
its first vertex, (v0, v_i, v_{i+1}). By the divergence theorem the signed
tetrahedra sum to the exact volume and first moment, whatever the
position of the origin. With d = det(v0, v_i, v_{i+1}),

    6·vol = Σ d,      24·moment = Σ d·(v0 + v_i + v_{i+1}),
    c = Σ d·(v0+v_i+v_{i+1}) / (4 Σ d).

The checker first computes an **enclosure**. It floors each term at
precision 2^−K (K = 512) in integer arithmetic. Each sum then lies in
[S, S + n]·2^−K, where n is the number of terms. Interval division gives
a rational box for c. The box is replaced by a dyadic centre C/2^K and a
common radius R/2^K that contain it.

For small bodies the precision is raised automatically. If the largest
vertex coordinate is about 2^−s, K grows by 3s + 64 bits, because volumes
scale as length³. If the volume enclosure is still not strictly positive,
the checker tries the next precision and then the exact centroid. Only
if all of these fail does it return `inconclusive`. Floating-point values
are used only in heuristics, never for a decision. If they overflow, the
local certificate is skipped and the global test is used instead. Any
unexpected exception is reported as `status: "error"` with exit code 3,
never as a verdict.

The exact rational centroid has a denominator that grows with the number
of distinct vertex denominators. It is computed only if some sign is
undecided, and only while its size stays below 2,000,000 bits. If it is
unavailable, the checker retries with K = 2048 and K = 8192. A sign still
undecided after that gives `inconclusive`. An exact zero can only be
certified with the exact centroid.

## 5. Equilibrium tests

For each directed edge u→w of a face f (counter-clockwise about the
outward normal a), define two linear functions of c. Here
e = w − u, and m = a × e points into the face.

    t(u→w)   = m · (c − u)        > 0 : the foot of c on the plane of f
                                        is strictly on the inner side of u w;
    σ(u→w)   = e · (c − u)        > 0 : the foot of c on the line u w is
                                        strictly beyond u towards w.

The term m·(foot − c) vanishes because foot − c ∥ a. Then:

* **face f stable** ⇔ t > 0 on all edges of f. If all t ≥ 0 and some
  t = 0, the foot lies on the face boundary, which is degenerate.
* **edge {u,w} saddle** ⇔ σ(u→w) > 0, σ(w→u) > 0 (the foot q is in the
  open edge), and t(u→w) > 0, t(w→u) > 0.

  Proof of the last two conditions: write q − c = α a_i + β a_j. Here
  t(u→w) is computed in face i and m_i·a_j < 0 by convexity. One finds
  t(u→w) = −m_i·(q − c) = β |m_i·a_j|, and similarly
  t(w→u) = α |m_j·a_i|. So both are positive iff q − c is in the open
  normal cone of the edge.

  If q is in the open edge, t ≥ 0 at both ends and one t is zero, the
  equilibrium is degenerate.
* **vertex v unstable** ⇔ σ(v→w) > 0 for every neighbour w. Note that
  σ(v→w) = −(v−c)·(w−v). For a convex polytope, the tangent cone at v
  is generated by the edge directions. So v − c ∈ int N(v) iff
  (v−c)·(w−v) < 0 on all of them. If all σ ≥ 0 and some σ = 0, the
  equilibrium is degenerate.

These are exactly the classical conditions; see Domokos et al. (2020),
Definition 1, and Schettini Gherardini (2026), Section 2. The brief for
this task wrote "c − foot" for the edge cone. The correct vector is the
outward one, foot − c, as in both papers and in Definition 1 (q − c is
normal to a support plane at q).

The definition of a degenerate equilibrium is a boundary point x with
x − c ∈ N(x) \ relint N(x). That definition is equivalent to the three
"some zero" cases above. A tie at an edge endpoint (σ = 0) is a candidate
equilibrium at that vertex, so it is decided by the vertex rule. A tie
whose other signs exclude an equilibrium is not degenerate and is ignored.

**Enclosure decision.** With c = C/2^K + δ, |δ_k| ≤ R/2^K, the scaled
quantity for t is m·(C W_u − X_u 2^K) = 2^K W_u · t(C/2^K). Its error is
at most W_u R ‖m‖₁. The sign is accepted only if the absolute value
exceeds that bound; σ is treated in the same way. With the exact centroid
C_e/D_e, the integer m·(C_e W_u − X_u D_e) has the sign of t.

**Consistency checks.** The checker verifies V − E + F = 2 and
S − H + U = 2. A violation of S − H + U = 2 among non-degenerate
equilibria would contradict Poincaré–Hopf, so it is reported as an
internal error.

## 6. Independent cross-checks in the test suite

`tests/oracle.py` reimplements the geometry by brute force. It forms all
candidate planes through point triples and builds face polygons with a 2-D
monotone chain. It computes the centroid with Fractions over cones from
the vertex mean. Faces are tested with an explicit foot of the
perpendicular. Edges use an explicit foot and Gram-system cone
coefficients. A vertex is unstable when it is the *unique global*
maximiser of (v−c)·x, and degenerate when it is a non-unique maximiser.

The suite compares checker and oracle on 500 random small integer point
sets: 268 legal, 211 with non-vertex points and 14 exact degeneracies.
It also uses 60 random rational points on ellipsoids (26 distinct (S,U)
classes) and Reshetov's 14- and 15-face bodies in both input forms. Further
tests cover the exact-centroid fallback, forced with a 2-bit enclosure,
and the inconclusive paths. A hand-built non-convex but star-shaped closed surface (a dented cube) is rejected by L2 and, separately, by the global k-d tree test, and forcing the global test reproduces the example verdicts. All agree.

## 7. Resources and determinism

The caps are listed in `task.md`. Work counters are bit-weighted:
(1 + bits/256)² per integer dot product, where bits bounds the operand
sizes. They are therefore deterministic and machine-independent.
Floating point is used only to choose the initial tetrahedron (by
approximate extreme coordinates) and the next insertion point (by an
integer-rounded distance score). Neither choice affects the verdict,
because the result is certified.
