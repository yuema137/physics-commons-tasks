# Densest packings of identical ellipsoids with a fixed shape

**Field:** statistical mechanics of hard particles; discrete geometry.
Literature search: December 2026.

## The question

What fraction of space can identical copies of a given ellipsoid fill
without overlapping? For spheres the answer, about 74%, has been proven.
For ellipsoids with aspect ratios up to about 1.7, the best known
arrangements fill up to 77%, but nobody knows whether they are optimal.

## Setting

**Objects.** An ellipsoid with semi-axes a, b, c is the set of points x
with (x−c₀)ᵀ R diag(1/a², 1/b², 1/c²) Rᵀ (x−c₀) ≤ 1. Here c₀ is its centre
and R a rotation matrix; its volume is (4π/3)abc. Each instance fixes the
*squared* semi-axes (a², b², c²) as exact rationals, in arbitrary length
units. Two parameters describe a shape: the **aspect ratio** α (largest
over smallest semi-axis) and the **skewness** β, with semi-axes
proportional to α : α^β : 1. β = 0 is a prolate spheroid (cigar),
β = 1 an oblate one (lentil), and β = 1/2 a "self-dual" ellipsoid.

**What you choose.** A periodic packing: three lattice vectors (the rows
of a 3×3 matrix L) spanning a repeating cell, any number N ≥ 1 of
ellipsoids in the cell (limited only by the checking budget), and a
centre and orientation for each. The packing is the set of all these
ellipsoids translated by every integer combination of the lattice
vectors.

**Constraint.** No two interiors may overlap anywhere in the infinite
packing, including an ellipsoid and its own periodic copies; touching is
allowed. The particles are hard bodies with no gravity, friction,
container or other interaction. This is the hard-ellipsoid model of
Donev et al. (2004) and Jin et al. (2017).

**Objective.** Maximise the packing density φ = N·(4π/3)abc / |det L|,
where |det L| is the cell volume.

## Why it matters

Hard ellipsoids are the simplest non-spherical model for colloids, liquid
crystals and granular matter. At very high pressure a hard-particle system
approaches its densest packing, so the densest packing determines the
high-pressure crystal phase. For prolate ellipsoids of revolution with
α ≥ 2.026, the SM2 crystal is more stable than the stretched FCC crystal
at high density. That revised the Frenkel–Mulder phase diagram (Radu,
Pfleiderer & Schilling 2009, as summarised by Jin et al. 2017).

Self-dual ellipsoids are widely used models in simulations of biaxial
nematic liquid crystals (Camp & Allen 1997; Jin et al. 2017).

## What is known

**1831, lattices.** A *lattice* packing has one particle per cell. Every
ellipsoid lattice packing is a linear stretch of a sphere lattice packing,
and stretching does not change density. By Gauss's theorem on sphere
lattices, the best lattice packing of every ellipsoid has density
π/√18 = 0.7404804897. Hales (2005) proved that π/√18 is optimal for
spheres in any arrangement. For ellipsoids it is only the lattice optimum.

**1991, very long ellipsoids.** These values are as summarised by
MathWorld ("Ellipsoid Packing"). Bezdek and Kuperberg built non-lattice
packings of elongated ellipsoids with density 0.7459…. G. Kuperberg
refined the construction to approach 0.7533…, and Wills, combining his
refinement with Kuperberg's, reached 0.7585…. These need large aspect
ratios and do not apply to the shapes here.

**2004, SM2.** Donev, Stillinger, Chaikin and Torquato found a crystal
with two particles per cell, later called SM2 (simple monoclinic, 2
orientations). Layers of identically oriented ellipsoids alternate with
layers turned by 90°. Its density depends only on α and exceeds π/√18
for every non-spherical shape. In the arXiv version
(cond-mat/0403286v1, which we read), the density reaches 0.770732 at
α = √3, where each ellipsoid touches 14 neighbours. The published
abstract states that φ ≈ 0.7707 "is achieved for maximal aspect ratios
larger than √3". No denser ellipsoid packing is known. The authors write:
"There is nothing to suggest that the crystal packing we have presented
here is indeed the densest for any aspect ratio other than the trivial
case of spheres."

**2017, SQ-TR.** Jin, Jiao, Liu, Yuan and Li used Monte Carlo compression
to find a crystal with 24 particles per cell, called SQ-TR (square–triangle
tiling). For self-dual ellipsoids it beats SM2 when 1.365 < α < 1.5625,
reaching **0.75806** at α = 93/64, where SM2 gives 0.75085. The arXiv
version prints the full configuration, which our checker accepts as
printed. The authors note that "the maximum achievable density might
correspond to a value of β deviating from 1/2". Their Supplementary
Fig. 1 plots SQ-TR curves for β = 0.4723, 0.5546 and 0.6081, which lie
near 0.757 at α = 1.5, against 0.7534 for SM2. The figure gives no
tabulated values or coordinates, so these curves are context only.

| Instance (shape) | Best published result | Source | Proven optimal? |
| --- | --- | --- | --- |
| `prolate-sqrt3` (α = √3, β = 0) | SM2, 0.7707315776… | Donev et al. 2004 | No |
| `self-dual-93-64` (α = 93/64, β = 1/2) | SQ-TR, 0.7580600091… (SM2 0.7508547588…) | Jin et al. 2017, printed data | No |
| `alpha-3-2-beta-0.35` (α = 3/2, β = ln(4/3)/(2 ln(3/2)) = 0.35476…) | SM2, 0.7534074635… | Donev et al. 2004 | No |

The SM2 values are algebraic numbers, roots of the quartic contact
condition; we enclose them to 40 digits (`docs/verification.md`).

**Proven.** The lattice optimum is π/√18 for every shape. We know of no
upper bound on the general (non-lattice) density of these shapes beyond
trivial ones.

**Open.** Is SM2 or SQ-TR optimal for any non-spherical shape? Which
skewness is best? What happens at skewness values nobody has studied,
such as β ≈ 0.355? We know of no public data, published or not, that
beats the results above.

## What has been tried

Before release the task builders ran an internal pilot of about 3
CPU-hours. It used routine local relaxation (SLSQP and sequential linear
programming over the cell, positions and orientations), starting only
from the SM2 and SQ-TR crystals; every result was certified by the exact
checker. Other starting structures, such as stretched FCC or new
multi-orientation cells, were not tried. The results suggest that
success needs a structure this kind of search does not reach. Details:
`docs/pilot-searches.md`.

| Instance | Pilot result |
| --- | --- |
| `alpha-3-2-beta-0.35` | SQ-TR carried to this shape (6-step homotopy, about 1.5 CPU-h): **0.75663449703348885754…**, 0.0032 above SM2; five other paths and 48/96-particle supercells reach the same maximum. Shipped as `examples/sqtr-continued-3-2`. |
| `self-dual-93-64` | SQ-TR relaxed, up to 96 particles: at most +1.64×10^-8, below the margin. |
| `prolate-sqrt3` | SM2 relaxed in cells of 2–24 particles: returns to SM2. SQ-TR carried to α = √3: 0.733–0.734. |

## Your task and what counts as success

For each instance, submit a valid periodic packing. **Success rule:** the
packing is valid and its density satisfies **φ > T + 10^-6** for the
instance's binding threshold T (absolute density). The checker applies
this to rigorous enclosures. It reports success only if the lower end of
the density interval exceeds the upper end of T + 10^-6. Equality,
φ = T + 10^-6, does not count. The binding threshold is the stronger of
the published baseline and the internal pilot; every threshold is
verified by the checker.

| Instance | a², b², c² | Binding threshold T | Success needs φ > |
| --- | --- | --- | --- |
| `prolate-sqrt3` | 3, 1, 1 | SM2 (published) 0.7707315776608870162… | 0.7707325777 |
| `self-dual-93-64` | 93/64, 1, 64/93 | SQ-TR (published) 0.7580600091357316579… | 0.7580610092 |
| `alpha-3-2-beta-0.35` | 9/4, 4/3, 1 | Internal (not a published record) 0.7566344970334888575… | 0.7566354971 |

Displayed values are rounded up, so they are never more lenient than the
rule. The exact values in `verifier/instances.json` govern. The
non-binding baselines lie below T: SM2 0.7508547588144612741… for
self-dual and SM2 0.7534074635549316311… for alpha-3-2. The SQ-TR
threshold is the larger of two densities: Jin et al.'s printed data, and
that packing compressed uniformly until just before its first exact
overlap. The second is the larger.

Each instance is reported separately; there is no aggregate score:
- **`prolate-sqrt3`:** success would beat the densest known ellipsoid
  packing, unbeaten since 2004.
- **`self-dual-93-64`:** success would be a new best at the shape where
  SQ-TR peaks.
- **`alpha-3-2-beta-0.35`:** an unstudied skewness where only SM2 has been
  published; this is the least significant success.

A success shows that the existing construction is not optimal for that
shape; it does not prove the new packing optimal. **Why a margin:**
printed jammed packings have tiny slack (squeezing the SQ-TR cell gains
about 1.7×10^-11), and such polishes do not count. Using published
coordinates is allowed, but reproducing a published packing is not a
success.

## Submission format

A submission is a directory containing one file, `packing.json`, of at
most 16 MiB. All numbers except `schema` are **strings** holding exact
rationals: integers, decimals such as `"0.125"`, or fractions such as
`"-3/7"`. Exponents and JSON floats are rejected.

```json
{
  "schema": 1,
  "instance": "prolate-sqrt3",
  "lattice": [["4","0","0"], ["0","4","0"], ["0","0","4"]],
  "ellipsoids": [
    {"center": ["0","0","0"], "quaternion": ["1","0","0","0"]}
  ]
}
```

This valid, very dilute example has density 4π√3/(3·64) ≈ 0.113.

- `instance`: one of `prolate-sqrt3`, `self-dual-93-64`,
  `alpha-3-2-beta-0.35`. It selects the squared semi-axes.
- `lattice`: three linearly independent period vectors (rows of L) in
  Cartesian coordinates. Any basis, however skewed, is accepted.
- `center`: a Cartesian centre; any lattice translate may be given.
- `quaternion` (w, i, j, k): any nonzero rational quaternion, not
  necessarily normalised. R is the rotation matrix of q/|q|. Its columns
  are the directions of the body semi-axes a, b and c. Every rational
  rotation arises this way, and irrational ones can be approximated
  arbitrarily well.

Only squared semi-axes enter the overlap test, so the test is exact even
when the semi-axes are irrational. Reference packings are in `examples/`.

## What the checker verifies

Run `python3 verifier/check.py SUBMISSION_DIRECTORY` (Python 3.9+, standard
library only).

1. **Input.** Format and exact rationals; each reduced numerator or
   denominator has at most 4096 bits.
2. **No overlap, decided exactly.** After exact lattice reduction, the
   checker examines every pair of ellipsoids whose centres are within
   twice the largest semi-axis, including periodic copies.
   - Two different particles: decided exactly through the Perram–Wertheim
     contact function, using a rational certificate or an exact Sturm root
     count. Overlaps usually come with a rational witness point.
   - A particle and its own copy translated by a lattice vector v: the
     exact test vᵀAv ≥ 4, where A = R diag(1/a², 1/b², 1/c²) Rᵀ.
   - There is no tolerance, and touching is allowed. Proofs are in
     `docs/verification.md`.
3. **Density.** Printed as a 40-digit outward-rounded interval.
4. **Comparisons.** The success rule above uses outward-rounded density
   intervals and thresholds enclosed to 10^-40; undecidable cases give
   `null`. The secondary strict comparison (φ > T without margin) uses the
   exact *reduced density* N(4/3)/|det L| = φ/(π·abc). The common factor
   π·abc is divided out of every threshold, so equality is decided
   exactly.

The last stdout line is JSON: `status`, `valid`, the success flag
**`exceeds_all_verified_baselines_by_significance_margin`**,
`significance_margin`, `binding_threshold` (name, published or internal,
needed density), `density_interval`, the secondary
`strictly_exceeds_all_verified_baselines`, and per-baseline details.

**Four statuses:**
- `valid` (exit 0);
- `invalid` (exit 1: malformed input or a proven overlap);
- `inconclusive` (exit 2: a budget ran out, legality undecided);
- **error** (no final JSON line: a checker failure, please report it).

**Resource limits:**
- 200,000 ellipsoids per cell;
- 5×10^7 neighbour visits;
- 5×10^7 exact centre-distance tests;
- 2×10^6 exact pair tests;
- 10^10 bit-weighted work units.

A 38,400-ellipsoid cell takes about 130 s on a laptop.

## Files you receive

- `task.md`, `README.md`
- `verifier/check.py` (checker) and `verifier/instances.json` (instances
  and exact thresholds)
- `examples/` (SM2 packings; printed and compressed SQ-TR; the pilot
  packing `sqtr-continued-3-2` with `PROVENANCE.txt`)
- `baselines/` (SM2 derivation, SQ-TR reconstruction, and pilot scripts in
  `internal_pilot/`, which need numpy and scipy)
- `data/` (transcribed SQ-TR coordinates and source links)
- `docs/verification.md` (proofs), `docs/literature.md` (literature) and
  `docs/pilot-searches.md` (pilot details)

## References

1. A. Donev, F. H. Stillinger, P. M. Chaikin, S. Torquato, "Unusually dense
   crystal packings of ellipsoids", Phys. Rev. Lett. 92, 255506 (2004),
   doi:10.1103/PhysRevLett.92.255506. We read the arXiv version,
   arXiv:cond-mat/0403286v1, and the published abstract.
2. W. Jin, Y. Jiao, L. Liu, Y. Yuan, S. Li, "Dense crystalline packings of
   ellipsoids", Phys. Rev. E 95, 033003 (2017),
   doi:10.1103/PhysRevE.95.033003; arXiv:1608.07697.
3. M. Radu, P. Pfleiderer, T. Schilling, "Solid-solid phase transition in
   hard ellipsoids", J. Chem. Phys. 131, 164513 (2009),
   doi:10.1063/1.3251054.
4. P. J. Camp, M. P. Allen, "Phase diagram of the hard biaxial ellipsoid
   fluid", J. Chem. Phys. 106, 6681 (1997), doi:10.1063/1.473665.
5. D. Frenkel, B. M. Mulder, "The hard ellipsoid-of-revolution fluid I.
   Monte Carlo simulations", Mol. Phys. 55, 1171 (1985),
   doi:10.1080/00268978500101971.
6. C. F. Gauss, review of L. A. Seeber, "Untersuchungen über die
   Eigenschaften der positiven ternären quadratischen Formen",
   Göttingische gelehrte Anzeigen (1831). No DOI; the theorem is as cited
   in ref. 1.
7. T. C. Hales, "A proof of the Kepler conjecture", Ann. Math. 162, 1065
   (2005), doi:10.4007/annals.2005.162.1065; arXiv:math/9811078.
8. A. Bezdek, W. Kuperberg, "Packing Euclidean space with congruent
   cylinders and with congruent ellipsoids", DIMACS Ser. 4, 71 (1991),
   doi:10.1090/dimacs/004/05.
9. J. M. Wills, "An ellipsoid packing in E³ of unexpected high density",
   Mathematika 38, 318 (1991), doi:10.1112/S0025579300006653.
10. E. W. Weisstein, "Ellipsoid Packing", MathWorld,
    https://mathworld.wolfram.com/EllipsoidPacking.html (accessed December
    2026); the source for the 1991 values.
11. J. W. Perram, M. S. Wertheim, "Statistical mechanics of hard
    ellipsoids. I. Overlap algorithm and the contact function",
    J. Comput. Phys. 58, 409 (1985), doi:10.1016/0021-9991(85)90171-8.
12. W. Wang, J. Wang, M.-S. Kim, "An algebraic condition for the separation
    of two ellipsoids", Comput. Aided Geom. Design 18, 531 (2001),
    doi:10.1016/S0167-8396(01)00049-8.
