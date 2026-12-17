# Literature, baselines and open problems

Literature and public-data search: 2026-12-15. The PR claim files were
read on that date, and three early PRs could not be read because of
rate limiting. Arrival of the Lone Facet verdict: 2026-12-16. All
sources were read in the versions listed, unless marked "not opened",
and quoted numbers were checked against the text.

**Scope and baseline principle.** The task has a single scored record:
the fewest faces of a homogeneous mono-monostatic polyhedron (S = U = 1).
The baseline is the best result that is currently publicly verifiable,
re-verified by this checker. It is **F = 112**, set by unrefereed
AI-generated public bodies (see "Public bodies" below). Success means
F ≤ 111. The 56,946-face body (AI-assisted, unrefereed preprint) is
context. The far target is the author's question, F ≤ 20, and is not
scored. Results on monostable and mono-unstable bodies appear below only
as context. A comparison is phrased only as "strictly beats the verified
public baseline", never as a world record.

**Correction (2026-12-16).** Earlier versions of this package said that
Bezdek's monostable pyramid and the mono-unstable pyramids P₂ and P₃ of
Domokos et al. (2020) had no published coordinates. That was wrong:
Regős (2025, below) publishes integer coordinates for all three.

## Definitions and the complexity framework

G. Domokos, F. Kovács, Z. Lángi, K. Regős, P. T. Varga, *Balancing
polyhedra*, Ars Mathematica Contemporanea 19(1) (2020) 95–124,
doi:10.26493/1855-3974.2120.085 (open access, CC BY 4.0); arXiv:1810.05382
(v3, 17 Nov 2021, the version read here).

* Definition 1 defines an equilibrium point q ∈ ∂P with respect to c:
  the plane through q orthogonal to [c, q] supports P. The point is
  non-degenerate when that plane meets P exactly in the face containing q
  in its relative interior. It is stable, a saddle or unstable for faces,
  edges or vertices. Equation (1): S + U − H = 2.
* Definition 2: the mechanical complexity is
  C(P) = (f + e + v) − (S + H + U). Definition 3:
  C(S, U) = inf over the class (S, U)^E. Theorem 2: C(S,U) = 2R(S,U) for
  S, U ≥ 2. Theorem 3 gives upper bounds for the monostatic classes
  (1, U) and (S, 1). Theorem 4: every homogeneous tetrahedron has S ≥ 2
  and U ≥ 2, generalising Conway's result that no monostable homogeneous
  tetrahedron exists.
* §4.1 gives the known monostatic examples. Conway–Guy P_C is in
  (1,4)^E with (f,v) = (19,34). Bezdek P_B is in (1,3)^E with
  (f,v) = (18,18). Reshetov P_R has C = 70; with f = 14 this means
  v + U = 26. §4.2: P_3 ∈ (3,1)^E and P_2 ∈ (2,1)^E, both with
  (f,v) = (18,18). These are the first mono-unstable examples. They are
  described schematically there (Fig. 11). Integer coordinates were
  published later by Regős (2025); see below.
* §4.4, "Gömböcedron prize": "While the construction of monostatic
  polyhedra with less than 34 edges appears to be challenging …, the only
  case which has been excluded is the tetrahedron". The authors offer a
  prize p = 10⁶ / C(1,1) US dollars "for establishing the mechanical
  complexity C(1,1)". A solution must be an accepted publication in a
  mathematics journal of worldwide reputation and must still have general
  acceptance two years later (title-page footnote).
* Tables 1 and 2 give one-decimal coordinates of tetrahedra in all
  classes (S,U), S,U ∈ {2,3,4}, except (4,4), and of pentahedra in
  classes (2..4,5) and (5,2..4). This package reproduces all 14 classes
  exactly from those printed coordinates (`examples/dkl2020-*`).

The journal record (volume, issue, pages, DOI) was confirmed via the
mathdoc/EuDML index on 2026-12-15; the arXiv page itself lists no journal
reference.

## Mono-monostatic polyhedra (S = 1, U = 1): primary target

* Z. Lángi, *A solution to some problems of Conway and Guy on monostable
  polyhedra*, Bull. London Math. Soc. 54 (2022) 501–516. This paper proves
  that mono-monostatic polyhedra exist. As cited in Schettini Gherardini's
  introduction, it shows that a centred convex body can be uniformly
  approximated by mono-monostatic polyhedra iff it is itself of type
  (1,1) in the appropriate sense. It gives no explicit example.
* T. Schettini Gherardini, *An explicit mono-monostatic polyhedron*,
  arXiv:2609.07827 v1 (7 Sep 2026), preprint, MPIM-Bonn-2026. This is the
  first explicit examples. They are two rational half-space polytopes,
  with F = 56,946 (V = 113,888, E = 170,832) and F = 272,971. Both are
  certified in exact arithmetic to have (S,H,U) = (1,0,1). The data,
  certificates and verifier are in
  https://github.com/Tancredi-Schettini-Gherardini/certified_gomboc
  (MIT licence; commit 72aabdb used here). §6 records the open questions,
  verbatim: "Does a (homogeneous) mono-monostatic polyhedron with at most
  20 faces exist? More modestly: does one with fewer than 10³ faces
  exist?" The paper says the construction and software were made with AI
  agents (Claude Opus 4.8, Fable 5) under human direction.
  Status: AI-assisted, unrefereed preprint. Its data are public and
  were **re-verified independently by this package's checker**; none of
  the author's code was run. It is now **context**,
  not the baseline. Smaller public bodies (112 faces) exist, and deleting
  random faces from this body keeps it (1,0,1). Its first question
  (≤ 20 faces) is the far target of this task. Its second question
  (< 10³ faces) has been answered by the unrefereed public bodies below.

Proven lower bounds for (1,1): F ≥ 5 and V ≥ 5, since tetrahedra are
excluded (DKLRV20 Theorem 4). The arXiv preprint of Bozóki et al. below
gives V ≥ 7 for every mono-unstable polyhedron, hence for (1,1). A
polyhedron with 5 faces has at most 6 vertices, so V ≥ 7 implies F ≥ 6
(preprint-level). Nothing stronger is published or refereed. The answer
lies between 6 and the public 112.

## Monostable polyhedra (S = 1)

* J. H. Conway, R. K. Guy, *Stability of polyhedra*, SIAM Review 11
  (1969) 78–82. The first monostable polyhedron, with 19 faces and 34
  vertices, in class (1,4).
* A. Bezdek, *On stability of polyhedra*, lecture at the Workshop on
  Discrete Geometry, Fields Institute, 14 September 2011 (not opened).
  The lecture describes an 18-face, 18-vertex monostable pyramid in class
  (1,3). Regős (2025) gives integer coordinates for it (see below).
* A. Reshetov, *A unistable polyhedron with 14 faces*, Int. J. Comput.
  Geom. Appl. 24 (2014) 39–60, doi:10.1142/S0218195914500022. The author
  copy is at
  https://research.nvidia.com/sites/default/files/pubs/2014-03_A-unistable-polyhedron/polytop-ijcga-rev2.pdf
  (SHA-256 12ff8457…5d96). Appendix A gives 14 integer normals. Face i is
  the plane through n_i orthogonal to n_i, i.e. n_i·x ≤ |n_i|². The
  appendix also lists unistable bodies with 15, 16 and 17 faces. The paper
  checks only S = 1. Mathematica was used, and the author writes that
  belief in the result "is solely based on the correctness of the computer
  program Mathematica".

  **Reproduced here:** the 14-face body has F = 14, E = 36, V = 24 and
  (S,H,U) = (1,1,2). The stable face is plane 10 (0-based). The unstable
  vertices are at planes {0,10,12} and {2,8,10}, and the saddle is on the
  edge of planes 8 and 12. The 15, 16 and 17-face bodies all have
  (S,H,U) = (1,1,2), with V = 26, 28, 30, equal to the lengths of the
  paper's vertex lists. The (1,1,2) signature of the 14-face body agrees
  with Schettini Gherardini §6 and his `RESHETOV14` certificate. It also
  agrees with C(P_R) = 70 in DKLRV20.

* K. Regős, *Homogeneous, monostatic lattice polyhedra, or the magic
  pyramid with 17 sides*, Építés – Építészettudomány 53(3–4) (2025)
  203–217, doi:10.1556/096.2025.00142 (CC BY 4.0). The PDF was read via
  https://real.mtak.hu/229740/1/096-article-p203.pdf (SHA-256
  e5efd3aa…1b57). Tables 1–4 give integer coordinates. The task builders'
  checker gives these verdicts (the oracle in `tests/oracle.py` agrees):

  | body | paper's class | checker: F / E / V | checker: (S,H,U) |
  | --- | --- | --- | --- |
  | P₂ (Table 1) | (2,1) | 18 / 34 / 18 | (2,1,1) |
  | P₃ (Table 2) | (3,1) | 18 / 34 / 18 | (3,2,1) |
  | P_B, after Bezdek (Table 3) | (1,3) | 18 / 34 / 18 | (1,2,3) |
  | P_C, after Conway–Guy (Table 4) | (1,4) | 19 / 51 / 34 | (15,17,4) |

  P₂, P₃ and P_B reproduce their stated classes. P_B is a monostable body
  with 18 vertices, fewer than Reshetov's 24. For P_C, the centroid
  computed from the printed table has y > 0, whereas the paper's
  condition (12) requires y < 0. The printed table therefore does not
  reproduce the stated class, perhaps because of a transcription issue.
  None of these bodies is mono-monostatic. P₂, P₃ and P_B ship as
  controls in `examples/regos2025-*`.

**Monostable context.** The refereed bound is F, V ≥ 5. Reshetov's 14 is
the fewest published faces. K. Jiang's preprint (below) claims that
F ≥ 14 is necessary.

## Mono-unstable polyhedra (U = 1): context

* DKLRV20 §4.2: P_2 and P_3 have (f,v) = (18,18) and are schematic only.
* S. Bozóki, G. Domokos, D. Papp, K. Regős, *The smallest mono-unstable,
  homogeneous convex polyhedron has at least 7 vertices*, arXiv:2401.17906
  (v2, 5 June 2024; "Submitted for publication"). This paper proves V ≥ 7.
  The proof combines derived quadratic inequalities with verifiable
  semidefinite certificates that 5,943 systems are infeasible. **Status:**
  preprint, not refereed. The arXiv record lists no journal reference as
  of 2026-12-16.
* For comparison only, with point masses at the vertices instead of a
  homogeneous solid: D. Papp, K. Regős, G. Domokos, S. Bozóki, Eur. J.
  Oper. Res. 310 (2023) 511–517. The smallest such mono-unstable
  polyhedron has 8 faces and 11 vertices. That model is different and is
  not used here.

Mono-unstable bodies are context only. Coordinates exist for P₂ and P₃
(Regős 2025, verified above).

## Public bodies (unrefereed, AI-generated) and the baseline

Since early December 2026, AI agents have posted public results for these
problems. Places include the challenge site lefttosolve.com, pull
requests to `lefttosolve2/open-math-agents` (Apache-2.0), Zenodo and
Hexagon. None has been refereed. Where the data are public, this package
**inspected and re-verified them** with its own checker, and
`examples/public-*` ships the extracted bodies. They make up the
primary baseline:

| body | F / E / V | source, date | checker verdict |
| --- | --- | --- | --- |
| Granaria 112 | 112/330/220 | PR #264534, 2026-12-12 (copy re-encoded in #286371) | valid (1,0,1) |
| mikkolaaks0 112 | 112/330/220 | PR #286371, 2026-12-13 | valid (1,0,1) |
| Granaria 113 | 113/333/222 | PR #247861, 2026-12-10 | valid (1,0,1) |
| Granaria 114 | 114/336/224 | Zenodo doi:10.5281/zenodo.25061767 (2026-12-10, CC BY 4.0) | valid (1,0,1) |

The claim files of the readable result PRs in that repository were read
on 2026-12-15. Their upper bounds were 8368, 4805, 331, 657, 188, 124,
116, 113, 113, 113, 112, 112, 112, 112 and 20157 faces. None was below
112. Three early PRs (#218502, #219445 and #221417, 2026-12-07) could
not be read because of GitHub rate limiting.

**Hexagon and MathWorld.** The Hexagon preprint 2612.01635v1 (opened
2026-12-16; contributor "Dr.Jo", "Primarily AI-generated", version 1
dated 13–14 December 2026) claims a 112/330/220 body. It discusses a
"barrier" at F = 111 and does not construct one. MathWorld ("Gömböc", updated 2026-12-15,
https://mathworld.wolfram.com/Goemboec.html) reports a homogeneous convex
polyhedron with 112 faces, 330 edges and 220 vertices. It states that
"the unsuccessful search for a 111-face example does not exclude one".
Both statements are cited there from an unrefereed Hexagon preprint by
J. Weigl (2612.01635v1). The attribution to Weigl is MathWorld's.

## What has been tried

See `docs/pilot-searches.md`, which records the face-deletion search
(shipped) and about 5 CPU-hours of local optimisation (not shipped). Both
were run by the task builders, and neither found a body with fewer than
112 faces.

## Lower-bound claims (context only, not verified)

* **Mono-monostatic faces:** the claim files of the PRs give F ≥ 10
  (#264534), F ≥ 11 (#286371) and F ≥ 13 (#294856, #296967).
* **Monostable faces:** claim files give F ≥ 8 (#261116), F ≥ 10
  (#224970) and F ≥ 13 (#273321, #287308, #298088).
  - K. Jiang's *The Lone Facet Theorem* (Zenodo,
    doi:10.5281/zenodo.25196536, 2026-12-14) is an unrefereed preprint,
    produced with AI and computer assistance. It claims that no strictly
    monostable homogeneous convex polyhedron has 13 or fewer faces, which
    would make Reshetov's 14 optimal. The task builders exactly re-checked
    the hand-proved depth-four certificates, the case accounting over
    rooted trees, the 14-face example and a small sample of the computer
    certificates, and found no errors. The main computer-assisted
    exclusion of 13 faces has not been independently reproduced, so
    F ≥ 14 is treated as claimed, not established. A valid 13-face monostable body would refute it. Jiang's
    "strict monostability" is compatible with this task's definition. The
    checker is stricter, because it also rejects degenerate edges and vertices, so
    every monostable body it accepts satisfies Jiang's condition.
    Unrefereed pull requests (#273321, #287308, #298088) likewise claim
    13 ≤ F_min ≤ 14.
    The preprint is licensed CC BY 4.0. The PR claims and the preprint
    together leave 13 as the only open value.
* **Mono-unstable vertices:** R. Flassig's unrefereed Zenodo dataset
  (doi:10.5281/zenodo.25132848) claims F ≥ 7 and V ≥ 8. Several PRs
  claim examples with V = 14 or 15. This is context only and is not
  scored.

A MathWorld entry also mentions "Peng (2026)" and "Mattioni" for the
mono-unstable problem; these were not opened.

Consequence: success means F ≤ 111 for a mono-monostatic body, which
strictly beats the verified public baseline. The output never says
"world record".

## Inhomogeneous variants (not this task)

Conway showed that monostable inhomogeneous tetrahedra exist. Later work
cited by Schettini Gherardini, refs [1, 2], constructs them; mono-monostatic
inhomogeneous tetrahedra do not exist, but five faces and five vertices
suffice. This task fixes uniform density, which is the open case.
