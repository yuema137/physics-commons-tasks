# Polyhedra that can rest on only one face

**Field:** classical mechanics (rigid-body statics) and discrete geometry.
**Literature and public-data search:** 2026-12-15. The pull-request claim
files were read on that date; three early pull requests could not be read
because of rate limiting.

## The question

A die can rest on any of its faces. A Gömböc, a smooth convex body made
of uniform material, has exactly one stable and one unstable balance
position, so it always rights itself. What is the smallest number of flat
faces a uniform convex polyhedron needs to behave like a Gömböc?

## Setting

**Object.** A convex polyhedron P in three-dimensional space, filled
with material of uniform density. Its centre of mass c is therefore the
centroid of the solid. Lengths have no units, and the problem is
unchanged under translation, rotation and scaling. F, E and V are the
numbers of faces, edges and vertices. A face is a maximal flat
two-dimensional part of the boundary, so coplanar triangles count as one
face.

**Balance points.** P rests on a horizontal, frictionless table under
uniform gravity. A boundary point x is an equilibrium when the plane
through x perpendicular to x − c touches P only from outside. In other
words, x is a critical point of the distance |x − c| on the surface. This
is Definition 1 of Domokos, Kovács, Lángi, Regős and Varga (2020). There
are three kinds:

* a **face** is a stable equilibrium (counted by S) if the foot of the
  perpendicular from c to the face's plane lies strictly inside the face;
* an **edge** is a saddle (counted by H) if the foot q of the
  perpendicular from c to the edge's line lies strictly inside the edge,
  and q − c lies strictly inside the angle spanned by the outward
  normals of the two adjacent faces;
* a **vertex** v is an unstable equilibrium (counted by U) if
  (v − c)·(w − v) < 0 for every neighbouring vertex w.

When every equilibrium is non-degenerate, the Poincaré–Hopf theorem
gives S − H + U = 2, alongside Euler's V − E + F = 2. A cube has S = 6,
H = 12 and U = 8.

**Non-degeneracy.** Polyhedra with a degenerate equilibrium are not
accepted. A degenerate equilibrium is a boundary point x where x − c lies
on the boundary of the normal cone, rather than strictly inside it.
Exactly these exact ties are rejected:

1. a foot on a face's plane that lies on the boundary of that face, with
   no edge test negative;
2. a foot strictly inside an edge, with q − c on one of the two bounding
   normals and not outside the angle;
3. a vertex where (v − c)·(w − v) ≤ 0 for every neighbour w, with
   equality for at least one w. This includes a foot exactly at an edge
   endpoint.

A zero in a test whose other signs already rule out an equilibrium is
ignored. One example is a zero product at a vertex that also has a
positive product.

**Classes.** P is *monostable* if S = 1, *mono-unstable* if U = 1 and
*mono-monostatic* if S = U = 1 (then H = 0).

**Free variables.** The whole shape: any number of faces, any proportions
and any symmetry, given by rational vertex coordinates or by rational
half-spaces.

**Records.** The primary target is F for a mono-monostatic P, smaller
being better. The secondary records are F and V for a monostable P. The
report-only item, which is not scored, is V for a mono-unstable P. The
far target, also not scored, is a mono-monostatic P with F ≤ 20.

## Why it matters

V. I. Arnold asked whether a convex homogeneous body with only two
equilibria exists, and Várkonyi and Domokos (2006) answered with the
Gömböc. Domokos et al. (2020) note that a polyhedral part's resting
faces govern industrial part feeders and the classification of crystals
and fragments. They offer a prize of 10⁶/C(1,1) US dollars for the
exact value of C(1,1), where C(P) = (F + E + V) − (S + H + U) and C(S,U)
is the infimum of C(P) over all polyhedra with those S and U (their
Definitions 2–3).

## What is known

* **1969.** Conway and Guy build the first monostable homogeneous
  polyhedron, with 19 faces and 34 vertices.
* **2011.** Bezdek reports a monostable polyhedron with 18 faces and 18
  vertices in a workshop abstract, without coordinates.
* **2014.** Reshetov gives monostable polyhedra with 14, 15, 16 and 17
  faces as integer face normals. The 14-face body has V = 24 and
  (S, H, U) = (1, 1, 2).
* **2020.** Domokos et al. prove that every homogeneous tetrahedron has
  S ≥ 2 and U ≥ 2. They also describe mono-unstable polyhedra with 18
  vertices, schematically only.
* **2022.** Lángi proves that mono-monostatic polyhedra exist, without an
  explicit example.
* **2024.** Bozóki, Domokos, Papp and Regős (arXiv:2401.17906; not
  refereed, with no journal reference as of 2026-12-16) prove V ≥ 7 for
  mono-unstable polyhedra.
* **September 2026.** Schettini Gherardini, in an AI-assisted,
  unrefereed preprint, gives the first explicit mono-monostatic
  polyhedra, with 56,946 and 272,971 faces, certified in exact
  arithmetic. He asks: "Does a (homogeneous) mono-monostatic polyhedron
  with at most 20 faces exist? More modestly: does one with fewer than
  10³ faces exist?"
* **December 2026.** Public, unrefereed, AI-generated bodies with 114,
  113 and then 112 faces appear in pull requests (PRs) to the
  `lefttosolve2/open-math-agents` repository and on Zenodo. They answer
  the "fewer than 10³" question.
  - MathWorld ("Gömböc", updated 2026-12-15) also reports a 112/330/220
    body, citing an unrefereed Hexagon preprint by J. Weigl, which the
    task builders did not open.
  - Unrefereed PRs claim mono-monostatic lower bounds from F ≥ 10 to
    F ≥ 13 and monostable lower bounds from F ≥ 8 to F ≥ 13.
  - K. Jiang's *The Lone Facet Theorem* (Zenodo, 2026-12-14) is an
    unrefereed preprint produced with AI and computer assistance. It
    claims that no strictly monostable homogeneous convex polyhedron has
    13 or fewer faces, which would make Reshetov's 14 optimal. The task
    builders' independent partial check found no errors. They exactly
    re-checked the hand-proved depth-four certificates, the case
    accounting over rooted trees, the 14-face example and a small sample
    of the computer certificates. The main computer-assisted exclusion of
    13 faces has not been independently reproduced, so F ≥ 14 is treated
    as claimed, not established. A valid 13-face monostable body would
    refute it. Jiang's strict monostability is compatible with ours. This
    checker is stricter, so every body it accepts satisfies Jiang's
    condition.

| scored record | best verified value | source | status |
| --- | --- | --- | --- |
| mono-monostatic F | **112** (E = 330, V = 220) | Granaria, PR #264534 (2026-12-12); mikkolaaks0, PR #286371 (2026-12-13) | public data, unrefereed, AI-generated; re-verified by the checker; not known to be optimal |
| monostable F | **14** | Reshetov 2014 | refereed; optimal if the Lone Facet claim holds |
| monostable V | **24** | Reshetov 2014 (the same body) | refereed |

**Bounds.**

* Refereed: F, V ≥ 5 for S = 1 or for U = 1 (Domokos et al. 2020,
  Theorem 4).
* Preprint (arXiv:2401.17906): V ≥ 7 for U = 1. Since a five-faced
  polyhedron has at most six vertices, this gives F ≥ 6 for S = U = 1.

**Mono-unstable bodies.** Flassig's unrefereed Zenodo dataset claims
F ≥ 7 and V ≥ 8. Unrefereed PRs claim examples with V = 14 or 15 and
ship coordinates. The task builders verified one of them: PR #297305
(2026-12-15) gives a body with (S, H, U) = (2, 1, 1) and F/E/V =
24/36/14. The other PRs were not checked. This item remains report-only,
with no baseline.

## What has been tried

The task builders ran two pilot searches with this package's checker.
Details are in `docs/pilot-searches.md`.

* **Face deletion** (shipped as `tools/deletion_search.py`; about 7
  minutes per 112-face body on one core). From each 112-face body, every
  single half-space (112 cases) and every pair (6,216 cases) was
  deleted. No result was mono-monostatic; single deletions usually gave
  (2, 1, 1) or (1, 1, 2). Single deletions from the 113- and 114-face
  bodies also failed.
* **Local optimisation** (about 5 CPU-hours; the scripts are not
  shipped). This covered merging adjacent faces, deleting a face and
  tilting its neighbours, and hill climbing on the face planes. It
  produced 111-face bodies that are exactly valid with S = 1, but
  (S, H, U) = (1, 1, 2) or worse. The margin of the extra unstable vertex
  was driven down to about 10⁻⁸ without ever crossing zero.

These near misses do not settle the question. The searches were local,
and a margin approaching zero shows neither that a 111-face body exists
nor that it cannot. No pilot targeted the secondary records.

## Your task and what counts as success

Construct a legal polyhedron that improves on a scored record:

| instance | class | measure | baseline | success |
| --- | --- | --- | --- | --- |
| **primary** | S = 1, U = 1 | F | 112 (public, verified) | **F ≤ 111** |
| secondary | S = 1 | F | 14 (Reshetov 2014) | **F ≤ 13** (values 5–12 are excluded only if unrefereed PR claims of F ≥ 13 hold, and 13 is excluded if the unrefereed Lone Facet claim holds, so this record may be unbeatable) |
| secondary | S = 1 | V | 24 (Reshetov 2014) | **V ≤ 23** |
| report only | U = 1 | V | none | not scored |
| far target | S = 1, U = 1 | F | — | F ≤ 20, not scored |

Each baseline is the best publicly verifiable result, re-checked by this
task's checker. There is no margin, because counts are integers. Each
record is reported separately, and there is no aggregate score.

A mono-monostatic body with 111 faces or fewer would show that the
public 112 is not optimal. It would not determine the minimum, and it
need not be the first such body anywhere. A 13-face monostable body
would refute the Lone Facet claim. You do not need to prove any lower
bound.

## Submission format

Put `polyhedron.json` in a directory, in one of two forms. In vertex
form, the polyhedron is the convex hull of the points:

```json
{"schema": 1,
 "vertices": [["0","0","0"], ["2","0","0"], ["0","2","0"], ["2","2","0"],
              ["0","0","2"], ["2","0","2"], ["0","2","2"], ["2","2","2"]]}
```

In half-space form, each row `[a1, a2, a3, b]` means
a1·x + a2·y + a3·z ≤ b:

```json
{"schema": 1,
 "halfspaces": [["1","0","0","1"], ["-1","0","0","1"], ["0","1","0","1"],
                ["0","-1","0","1"], ["0","0","1","1"], ["0","0","-1","1"]]}
```

Numbers are JSON strings holding exact rationals: an integer (`"3"`), a
plain decimal (`"0.125"`) or a fraction (`"7/9"`). Exponents such as
`1e-3` and bare JSON numbers are rejected. In half-space form the origin
must lie strictly inside every half-space (b > 0); translate the body if
it does not. The following are rejected:

* extra or duplicate keys;
* duplicate points or planes;
* points that are not vertices of the hull, i.e. inside it, on a face or
  in the middle of an edge;
* half-spaces that do not contain a two-dimensional face, i.e. redundant
  ones or ones touching only an edge or a vertex;
* unbounded or flat bodies.

Vertices where four or more faces meet are allowed.

## What the checker verifies

Run `python3 verifier/check.py DIRECTORY`. It uses only the Python
standard library, and every decision is an exact integer computation.

1. It computes the convex hull exactly. It then proves that the result
   is the boundary of a convex polyhedron: every face is a strictly
   convex polygon, the faces close up with V − E + F = 2, and the surface
   is star-shaped and locally convex.
2. It encloses the centroid in a rational box of width about 2⁻⁵¹². If
   that box is too coarse to decide a sign, it uses the exact rational
   centroid.
3. It decides every face, edge and vertex test exactly, rejects the
   degenerate ties listed above, and checks S − H + U = 2.

The last output line is JSON with the counts, the class, and for each
scored record the value, the baseline and
`strictly_beats_verified_public_baseline`. The possible statuses are:

* `valid` (exit 0): the counts are exact.
* `invalid` (exit 1): the input is malformed, not in convex position,
  redundant, unbounded or degenerate.
* `inconclusive` (exit 2): a resource cap was reached; no verdict.
* `error` (exit 3): an internal failure; no verdict.

The limits are 64 MiB of input, 400,000 points or half-spaces, 2,048 bits
per number and deterministic work budgets. A 112-face body takes under
0.1 s. Proofs are in `docs/verification.md`.

## Files you receive

* `verifier/check.py`: the checker.
* `examples/`: the public bodies (`public-*`, including the 112-face
  baseline and the 14-vertex mono-unstable body), Reshetov's bodies, the
  polyhedra of Domokos et al. (2020), and invalid controls.
* `data/reshetov2014_appendix.json` and `data/SOURCES.md`: Reshetov's
  integer normals, and the sources, licences and digests of all data.
* `tools/`: `fetch_published.py` downloads and verifies the 56,946- and
  272,971-face bodies. The folder also has conversion helpers and the
  face-deletion search.
* `docs/`: `verification.md` (the mathematics of the checker),
  `literature.md` (an extended literature account) and
  `pilot-searches.md`.
* `tests/` and `trials/`: the unit tests and command-line trial records.
* `LICENSES/`, `NOTICE`, `SHA256SUMS` and `Dockerfile`.

## References

* J. H. Conway, R. K. Guy, *Stability of polyhedra*, SIAM Rev. 11 (1969)
  78–82, doi:10.1137/1011014 (as summarised in Domokos et al. 2020; not
  opened)
* P. L. Várkonyi, G. Domokos, *Mono-monostatic bodies: the answer to
  Arnold's question*, Math. Intelligencer 28 (2006) 34–38,
  doi:10.1007/BF02984701 (as summarised in Schettini Gherardini 2026;
  not opened)
* A. Bezdek, *On stability of polyhedra*, Workshop on Discrete Geometry,
  Fields Institute (2011) 2490–2491. Workshop abstract with no DOI or
  arXiv id; cited from Domokos et al. (2020) and not opened.
* A. Reshetov, *A unistable polyhedron with 14 faces*, Int. J. Comput.
  Geom. Appl. 24 (2014) 39–60, doi:10.1142/S0218195914500022
* G. Domokos, F. Kovács, Z. Lángi, K. Regős, P. T. Varga, *Balancing
  polyhedra*, Ars Math. Contemp. 19 (2020) 95–124,
  doi:10.26493/1855-3974.2120.085, arXiv:1810.05382
* Z. Lángi, *A solution to some problems of Conway and Guy on monostable
  polyhedra*, Bull. London Math. Soc. 54 (2022) 501–516,
  doi:10.1112/blms.12579 (as summarised in Schettini Gherardini 2026; not
  opened)
* S. Bozóki, G. Domokos, D. Papp, K. Regős, *The smallest mono-unstable,
  homogeneous convex polyhedron has at least 7 vertices*,
  arXiv:2401.17906 (preprint, not refereed)
* T. Schettini Gherardini, *An explicit mono-monostatic polyhedron*,
  arXiv:2609.07827 (2026), an AI-assisted, unrefereed preprint. Data at
  https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc ,
  commit 72aabdb
* Granaria, https://github.com/lefttosolve2/open-math-agents/pull/247861
  (113 faces) and https://github.com/lefttosolve2/open-math-agents/pull/264534
  (112 faces); mikkolaaks0,
  https://github.com/lefttosolve2/open-math-agents/pull/286371 (112 faces);
  rongou, https://github.com/lefttosolve2/open-math-agents/pull/297305
  (14-vertex mono-unstable body); Dr. Jo (F.R. Granaria AC), Zenodo,
  doi:10.5281/zenodo.25061767 (114 faces). All are unrefereed and
  AI-generated, and the repository is Apache-2.0.
* E. W. Weisstein, "Gömböc", MathWorld, updated 2026-12-15,
  https://mathworld.wolfram.com/Goemboec.html . This page cites J. Weigl,
  Hexagon 2612.01635v1 (unrefereed; not opened).
* K. Jiang, *The Lone Facet Theorem: the minimum number of facets of a
  strictly monostable homogeneous convex polyhedron*, Zenodo,
  doi:10.5281/zenodo.25196536 (2026-12-14), an unrefereed, AI-assisted
  and computer-assisted preprint
* R. Flassig, *Every homogeneous mono-unstable convex polyhedron has at
  least 7 faces and 8 vertices*, Zenodo, doi:10.5281/zenodo.25132848
  (2026-12-12), an unrefereed dataset
* Unrefereed PRs claiming lower bounds or mono-unstable examples, all at
  https://github.com/lefttosolve2/open-math-agents/pull/ followed by the
  number:
  - monostable faces: 224970, 261116, 273321, 287308, 298088;
  - mono-monostatic faces: 294856, 296967;
  - mono-unstable vertices: 241702, 295109, 297305, 298458.

Inspired by IYPT 2022 problem 7, "Three-sided dice".
