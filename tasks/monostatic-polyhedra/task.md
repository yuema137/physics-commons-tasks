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

**Mono-monostatic.** P is *mono-monostatic* if S = U = 1 (then H = 0). For
context, P is *monostable* if S = 1 and *mono-unstable* if U = 1.

**Free variables.** The whole shape: any number of faces, any proportions
and any symmetry, given by rational vertex coordinates or by rational
half-spaces.

**Optimised quantity.** The face count F of a mono-monostatic P, where
smaller is better. This is the only scored quantity. The far target, a
mono-monostatic P with F ≤ 20, is not scored.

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

* **1969–2014 (monostable bodies, context).** Conway and Guy build the
  first homogeneous polyhedron with S = 1 (19 faces, 34 vertices). Bezdek
  (2011, workshop lecture) describes an 18-face, 18-vertex one, and
  Reshetov (2014) gives one with 14 faces and 24 vertices, whose
  (S, H, U) is (1, 1, 2).
* **2020.** Domokos et al. prove that every homogeneous tetrahedron has
  S ≥ 2 and U ≥ 2. They also construct mono-unstable 17-sided pyramids
  P₂ and P₃.
* **2022.** Lángi proves that mono-monostatic polyhedra exist, without an
  explicit example.
* **2024.** Bozóki, Domokos, Papp and Regős (arXiv:2401.17906, not
  refereed) prove V ≥ 7 for mono-unstable polyhedra.
* **2025.** Regős (Építés – Építészettudomány 53, 2025) publishes integer
  coordinates for P₂, P₃, Bezdek's pyramid P_B and a Conway–Guy-type
  polyhedron P_C. The task builders' checker confirms the following
  from the printed tables:
  - P₂: (S, H, U) = (2, 1, 1), with F = V = 18;
  - P₃: (3, 2, 1), with F = V = 18;
  - P_B: (1, 2, 3), with F = V = 18, a monostable body with fewer
    vertices than Reshetov's.

  None of the four is mono-monostatic. The printed P_C table gives
  (15, 17, 4), not the stated (1, 4), which may be a transcription
  issue in the table.
* **September 2026.** Schettini Gherardini, in an AI-assisted,
  unrefereed preprint, gives the first explicit mono-monostatic
  polyhedra, with 56,946 and 272,971 faces, certified in exact
  arithmetic. He asks: "Does a (homogeneous) mono-monostatic polyhedron
  with at most 20 faces exist? More modestly: does one with fewer than
  10³ faces exist?"
* **December 2026.** Public, unrefereed, AI-generated bodies with 114,
  113 and then 112 faces appear in pull requests (PRs) to the
  `lefttosolve2/open-math-agents` repository and on Zenodo. They answer
  the "fewer than 10³" question. A Hexagon preprint (2612.01635v1,
  "primarily AI-generated") reports a 112/330/220 body and a failed
  search at 111 faces; MathWorld ("Gömböc") cites it under the name
  J. Weigl. A later PR (#296967, 2026-12-15) claims another 112-face
  body with 164 vertices. Its coordinates are generated by code, which
  the task builders did not run, so it is unverified. Unrefereed PRs
  claim lower bounds from F ≥ 10 to F ≥ 13.
  For context on monostable bodies, K. Jiang's *The Lone Facet Theorem*
  (Zenodo, 2026-12-14) is an unrefereed, AI- and computer-assisted
  preprint. It claims that no strictly monostable homogeneous polyhedron
  has 13 or fewer faces. A partial check by the task builders found no
  errors, but its main computer-assisted step has not been reproduced.

| record | best verified value | source | status |
| --- | --- | --- | --- |
| mono-monostatic F | **112** (E = 330, V = 220) | Granaria, PR #264534 (2026-12-12); mikkolaaks0, PR #286371 (2026-12-13) | public data, unrefereed, AI-generated; re-verified by the checker; not known to be optimal |

**Bounds.**

* Refereed: F, V ≥ 5 (Domokos et al. 2020, Theorem 4, on tetrahedra).
* Preprint (arXiv:2401.17906): V ≥ 7 for U = 1. A five-faced polyhedron
  has at most six vertices, so F ≥ 6.
* Unrefereed claims only (context): F ≥ 10 to 13.

The minimum therefore lies between 6 and 112.

## What has been tried

The task builders ran two pilot rounds with this package's checker, with
different methods; details are in `docs/pilot-searches.md`. Neither round
produced a mono-monostatic body with fewer than 112 faces, and the search
was time-capped.

* **Round 1.**
  - Face deletion (`tools/deletion_search.py`, about 7 minutes per body)
    tried every single deletion (112) and every pair (6,216) from each
    112-face body, and every single deletion from the 113- and 114-face
    bodies. None of the results was mono-monostatic.
  - Local optimisation (about 5 CPU-hours: adjacent-face merges,
    delete-and-tilt moves, hill climbing) produced exact 111-face bodies
    with S = 1 but (S,H,U) = (1,1,2) or worse. The margin of the surplus
    unstable vertex went down to about 10⁻⁸ without crossing zero.
* **Round 2** (`tools/pilot_slp.py`, about 1.3 CPU-hours). Sequential
  linear programming re-optimised all 4F plane parameters jointly, with
  every equilibrium condition imposed as a linearised constraint. It
  started from 111-face deletions of the 112-face bodies, from the
  113/114-face bodies minus 2 or 3 faces, and from the round-1 near
  misses.
  - Every run stayed in (2,1,1) or (1,1,2). The total violation fell
    slowly, at best from 0.017 to 0.012.
  - In the round-1 near misses, the surplus saddle has a normalised
    margin of about 0.02 even though the surplus vertex margin is about
    10⁻⁸. The near misses are therefore not close to cancelling the
    surplus pair.

The searches were local around the public designs. They do not show
that 111 faces is impossible.

## Your task and what counts as success

Construct a legal, non-degenerate, homogeneous mono-monostatic polyhedron
with **F ≤ 111 faces**. That strictly beats the verified public baseline
of 112. The checker's success flag is
`strictly_beats_verified_public_baseline`. The far target, F ≤ 20, is
not scored. Counts are integers, so there is no margin.

A body with F ≤ 111 would show that the public 112 is not optimal. It
would not determine the minimum, and it need not be the first such body
anywhere. You do not need to prove any lower bound.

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

The last output line is JSON with the exact counts F, E, V, S, H and U,
`mono_monostatic`, and the single record: the value, the baseline 112 and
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
* `examples/`: the public mono-monostatic bodies (`public-*`, including
  the 112-face baseline), and controls. The controls are Reshetov's 14-
  and 15-face bodies, the polyhedra of Domokos et al. (2020), Regős's
  lattice bodies, a degenerate prism and malformed inputs.
* `data/reshetov2014_appendix.json` and `data/SOURCES.md`: Reshetov's
  integer normals, and the sources, licences and digests of all data.
* `tools/`: `fetch_published.py` downloads and verifies the 56,946- and
  272,971-face bodies. The folder also has conversion helpers and the
  pilot searches: `deletion_search.py`, and `pilot_slp.py`, which needs
  numpy and scipy.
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
* A. Bezdek, *On stability of polyhedra*, lecture at the Workshop on
  Discrete Geometry, Fields Institute, 14 September 2011 (no DOI or arXiv
  id). Cited from Domokos et al. (2020) and Regős (2025); not opened.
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
* K. Regős, *Homogeneous, monostatic lattice polyhedra, or the magic
  pyramid with 17 sides*, Építés – Építészettudomány 53 (2025) 203–217,
  doi:10.1556/096.2025.00142 (CC BY 4.0)
* Granaria, https://github.com/lefttosolve2/open-math-agents/pull/247861
  (113 faces) and https://github.com/lefttosolve2/open-math-agents/pull/264534
  (112 faces); mikkolaaks0,
  https://github.com/lefttosolve2/open-math-agents/pull/286371 (112 faces);
  Dr. Jo (F.R. Granaria AC), Zenodo, doi:10.5281/zenodo.25061767 (114
  faces). All are unrefereed and AI-generated, and the repository is
  Apache-2.0.
* Dr. Jo, *A homogeneous mono-monostatic convex polyhedron with 112
  faces …*, Hexagon 2612.01635v1 (2026-12-13/14), primarily AI-generated,
  https://hexagonmath.org/2612.01635v1 ; cited by E. W. Weisstein,
  "Gömböc", MathWorld, https://mathworld.wolfram.com/Goemboec.html
  (updated 2026-12-15), under the name J. Weigl
* K. Jiang, *The Lone Facet Theorem: the minimum number of facets of a
  strictly monostable homogeneous convex polyhedron*, Zenodo,
  doi:10.5281/zenodo.25196536 (2026-12-14), an unrefereed, AI- and
  computer-assisted preprint (context only)
* Unrefereed PRs claiming mono-monostatic lower bounds:
  https://github.com/lefttosolve2/open-math-agents/pull/294856 and
  https://github.com/lefttosolve2/open-math-agents/pull/296967 (F ≥ 13),
  #264534 (F ≥ 10) and #286371 (F ≥ 11)

Inspired by IYPT 2022 problem 7, "Three-sided dice".
