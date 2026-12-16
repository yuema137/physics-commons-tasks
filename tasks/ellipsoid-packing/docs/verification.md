# What is checked, and why it is exact

## Objects

The instance has squared semi-axes (a2, b2, c2), which are positive
rationals. Ellipsoid i has a rational centre c_i and a rational quaternion
q_i. Write R_i for the exact rotation matrix of q_i/|q_i|. Its entries are
rational: each is a quadratic form in q divided by |q|^2. Define

    S_i = R_i diag(a2,b2,c2) R_i^T,      A_i = S_i^{-1} = R_i diag(1/a2,1/b2,1/c2) R_i^T,
    q_i(x) = (x - c_i)^T A_i (x - c_i) - 1.

The closed ellipsoid is {q_i <= 0}, and its interior is {q_i < 0}. Both
S_i and A_i are exact rational matrices. The semi-axes themselves, such
as sqrt(93/64), are never needed.

The periodic packing is valid when no two distinct copies have
intersecting interiors. This includes a particle and its own translates.

## Pair predicate (decisive, exact)

For mu in [0,1] let

    m(mu) = min_x [ (1-mu) q_i(x) + mu q_j(x) ]
          = mu (1-mu) r^T (mu S_i + (1-mu) S_j)^{-1} r - 1,   r = c_j - c_i.

The second line is the standard series combination of two quadratic
forms. This is the Perram–Wertheim contact function minus 1.

**Separation certificate (elementary).** Suppose m(mu) >= 0 for some mu
in (0,1). Then (1-mu) q_i(x) + mu q_j(x) >= 0 for every x, so no x has
q_i(x) < 0 and q_j(x) < 0 together. The interiors are disjoint.

**Completeness.** The function f(x,mu) = (1-mu) q_i + mu q_j is convex
in x and linear in mu, and [0,1] is compact. Sion's minimax theorem gives

    inf_x max(q_i(x), q_j(x)) = max_{mu in [0,1]} m(mu).

The interiors meet iff some x has max(q_i,q_j) < 0, that is iff the left
side is negative. Hence the interiors are disjoint **iff max m >= 0**.
This is the Perram–Wertheim criterion. m is concave, being a minimum of
functions affine in mu, and m(0) = m(1) = -1.

**Polynomial form.** Let M(mu) = mu S_i + (1-mu) S_j. This matrix is
positive definite on [0,1], so det M > 0 there. Then

    P(mu) = mu(1-mu) r^T adj(M(mu)) r - det M(mu) = det M(mu) * m(mu)

has degree at most 4 and the same sign as m on [0,1]. The checker clears
all denominators. It works with the integer polynomial D^3 d^2 P, where
D is the common denominator of S_i and S_j and d that of r. This is a
positive multiple of P. P(0) = -det S_j < 0 and P(1) = -det S_i < 0.
By concavity, {m >= 0} is an interval. So:

* P has no root in (0,1): the interiors overlap.
* exactly one distinct root (a double root): the ellipsoids touch at one point. This is allowed.
* two distinct roots: the ellipsoids are strictly separated.

**Algorithm per candidate pair.**

1. If |r|^2 > 4*max(a2,b2,c2), the pair cannot overlap and is skipped. Equality is still tested, so that exact contacts are counted.
2. If |r|^2 < 4*min(a2,b2,c2), the inscribed balls overlap, so the pair is invalid.
3. If r^T A_i r < 1 or r^T A_j r < 1, one centre lies inside the other ellipsoid, so the pair is invalid.
4. Build P exactly. Maximise m approximately in floating point by
   golden-section search; m is concave. Round to mu~ = k/2^30. If
   P(mu~) > 0, evaluated exactly in integers, the pair is separated
   (certificate above).
5. Otherwise run an exact Sturm sequence with rational arithmetic and count
   the distinct roots of P in (0,1). Zero roots: overlap. Then the
   checker also tries to print a witness point x(mu~), the minimiser of
   (1-mu~) q_i + mu~ q_j. Each printed witness has been checked exactly to
   satisfy q_i < 0 and q_j < 0. One or two roots: no overlap.

Floating point only selects a candidate certificate. Every decision is
made by exact integer or rational arithmetic.

**Equal orientations.** For a particle and its own translate by a
lattice vector v, the interiors of E and E+v meet iff v lies in the
interior of E - E = 2E. That is, iff v^T A v < 4, an exact quadratic
test.

**Contact count.** `exact_contacts` counts exact touchings: pairs whose
Sturm count is exactly one root, plus self-image contacts with
v^T A v = 4 (each contact counted once, since v and -v describe the same
pair). Centre distance exactly 2 a_max is still tested, so contacts at
that distance are counted too. The count is informational only.

**Independent cross-check (tests).** Wang, Wang and Kim (2001) give a
different algebraic criterion. Use 4x4 homogeneous matrices with interior
X^T A X < 0. The characteristic quartic det(lambda A + B) has a positive
root iff the ellipsoids are separated or externally touching. With the
sign convention used here, two unit spheres at distance d give
(lambda+1)^2 (lambda^2 - (d^2-2) lambda + 1). The unit tests build this
quartic exactly and count its positive roots by Sturm sequences. Across
210 random rational pairs placed near contact (78 overlapping, 132
separated; seed 20261215), both criteria give the same verdict, and
every printed witness point is re-checked. The tests
also cover an exact single-point contact (double root, reported as
touching), the same pair moved 10^-12 closer (overlap) and 10^-12 farther
(separated), and spheres.

## Enumerating all relevant periodic images

1. The lattice basis is LLL-reduced (delta = 3/4) in exact rational
   arithmetic. Integer row operations preserve the lattice, and the
   reduced cell volume is asserted equal to the submitted one.
   Fractional coordinates u = c B^{-1} are reduced mod 1. Translating a
   centre by a lattice vector therefore changes nothing (tested).
2. Overlap requires |r| < 2 a_max. For a displacement r = (du + n) B,
   |du_k + n_k| <= |r| * |column k of B^{-1}| < H_k. Here H_k is an
   outward-rounded rational upper bound of 2 a_max |col_k B^{-1}|. For each
   pair and each axis, every integer n_k with |du_k + n_k| <= H_k is
   enumerated. Outward rounding can only add candidates.
3. Self images use du = 0 and n != 0, and the short vectors are
   enumerated once. Particles with identical A share the test.
4. Periodic bins: on each axis use nb_k = max(1, floor(1/H_k)) bins, so
   each bin is at least H_k wide. Any pair that might overlap lies in the
   same or an adjacent bin on every axis, with wrap-around. Each unordered
   pair is visited once: neighbour keys are deduplicated and only j > i
   is kept. All its lattice shifts are then enumerated as in step 2.
5. Cheap sound rejection: if N (4/3) pi sqrt(a2 b2 c2) > |det L|, then
   with pi > 3.14159 the density would exceed 1, so the packing must
   overlap.

## Density and comparisons

The density is N (4 pi/3) sqrt(a2 b2 c2) / |det L|. The checker prints a
40-digit interval built from Machin-formula bounds on pi and 256-bit
rational bounds on the square root.

Decisions use the reduced density tau = N (4/3) / |det L|. This is an
exact rational, equal to density / (pi sqrt(a2 b2 c2)), and the factor is
the same for every packing of an instance. Each baseline stores a
rational interval [lo, hi] for its tau. The secondary verdict
`strictly_exceeds` is `true` if tau > hi and `false` if tau <= lo;
otherwise it is `null`. For the SQ-TR baseline lo = hi is rational, so
equality is decided exactly and reported as not exceeding.

**Primary verdict.** `exceeds_by_significance_margin` compares the density
enclosure [d_lo, d_hi] with the baseline's density enclosure [t_lo, t_hi]
shifted by the instance margin m = 10^-6. It is `true` if d_lo > t_hi + m
and `false` if d_hi <= t_lo + m; otherwise it is `null`. Both enclosures
have width below 10^-39, so `null` occurs only within 10^-39 of the
cutoff. `exceeds_all_verified_baselines_by_significance_margin` is the
conjunction over baselines (`true` only if all are `true`, `false` if any
is `false`). The margin exists because a published jammed packing can be
polished by about 10^-11 (`tests/polish-control.json`; unit test
`test_trivial_polish_is_strict_but_not_significant`).

## Baseline derivations

### SM2, exact (baselines/sm2.py)

Donev et al. take layers on a face-centred square lattice of side L. The
in-plane semi-axes p >= q lie along the square axes, and s is normal to
the layer. Each next layer is turned by 90 degrees and sits in the holes
at height h. Diagonal in-layer contacts give L^2 = 16 p^2 q^2/(p^2+q^2),
and this layout needs p/q <= sqrt(3). Consider the inter-layer pair at
offset (L/2, 0, h) with S1 = diag(p^2, q^2, s^2) and S2 = diag(q^2, p^2, s^2).
Both matrices are diagonal, so

    m(mu) = mu(1-mu) [ (L^2/4)/(mu p^2 + (1-mu) q^2) + h^2/s^2 ] - 1.

So the minimal spacing is h*^2 = s^2 g_min, where

    g(mu) = 1/(mu(1-mu)) - K/(1+t mu),   K = 4r^2/(1+r^2),  t = r^2-1,  r = p/q.

The other contact type is the mirror image mu -> 1-mu. Two particles
occupy volume L^2 h. Hence

    density_SM2 = 8 pi p q s / (3 L^2 h*) = pi (1 + r^2) / (6 sqrt(r^2 g_min)).

This is independent of s, as Donev et al. state. The condition g >= G on
(0,1) is equivalent to the cubic

    F_G(mu) = (1 + t mu) - K mu(1-mu) - G mu(1-mu)(1 + t mu)

having no root in (0,1), because F_G(0) = 1 and F_G(1) = 1+t > 0. Exact
Sturm counts and bisection enclose g_min in an interval of width
10^-60. The baseline is the largest of the SM2 densities over the
admissible in-plane axis pairs; for every instance this is the pair with
the largest ratio, alpha.

Consistency checks: the sphere value is pi/sqrt(18). At r = sqrt(3) the
density is 0.77073157766..., Donev's 0.770732. At r = 93/64 it is
0.75085475881..., Jin's "about 0.75085". For each instance a rational
SM2 packing exists, with lengths rounded up by 10^-12 relative. It passes
the checker, and lowering its layer spacing by 10^-9 produces an exact
overlap (tests). The trial runner rebuilds SM2 independently with Decimal
golden-section arithmetic and 10^-20 slack. Its densities agree with the
exact baseline to within 3x10^-20.

Rigour of h*: for convex bodies, the set of offsets t along a line at
which the interiors overlap is convex. By z -> -z symmetry it is
symmetric about h = 0 and contains h = 0. So it is (-h*, h*), and every
h >= h* is admissible. The density formula is therefore exactly the
supremum of the SM2 family.

### SQ-TR, reproduced (baselines/sqtr.py)

The printed Supplementary Data of arXiv:1608.07697 (24 particles, cuboid
cell, centres, semi-axis unit vectors) were parsed as untrusted text and
transcribed verbatim into `data/sqtr-jin2017-coordinates.json`. The
build, tests and trials read only that file; `baselines/sqtr.py --extract`
re-creates it from a re-downloaded PDF. Each
printed frame (orthonormal to 9x10^-10) becomes a quaternion rounded to
integers of size about 2^40. The resulting rational frames deviate from
the printed ones by at most 4.3x10^-10. The instance shape (93/64, 1,
64/93) is used exactly. The printed semi-axes are its 16-digit decimals,
and the product abc is exactly 1.

* With the printed cell and centres unchanged, the exact checker accepts
  the packing: 160 pair tests, no near-contact Sturm calls. Its density
  is 0.75806000848728106..., equal to the printed-data density to
  3x10^-18.
* Uniform compression with bisection on the scale (resolution 10^-14)
  stays valid down to scale 62499999982179/62500000000000
  (about 1 - 2.85x10^-10) and overlaps at 1 - 2.85x10^-10 - 10^-14 and
  below. The verified threshold is the compressed packing's exact
  tau = 3.2/|det L|, density 0.7580600091357316....
  The baseline threshold is max(printed-data density, this value). The
  compressed packing itself is reported as "not exceeding" (exact
  equality).

### Internal pilot for alpha-3-2-beta-0.35 (Internal, not a published record)

The binding threshold for each instance is the stronger of the published
baseline and the task builders' disclosed internal pilot (details in
`docs/pilot-searches.md`). Only for
`alpha-3-2-beta-0.35` is the pilot stronger. It starts from Jin et al.'s
printed SQ-TR coordinates and runs a 6-step shape homotopy to
(9/4, 4/3, 1). At each step the cell is expanded to remove overlaps, then
the cell, centres and orientations are relaxed with SLSQP (numpy/scipy,
about 1.5 CPU-hours; `baselines/internal_pilot/`). The resulting packing,
`examples/sqtr-continued-3-2`, is verified exactly: valid, 24 ellipsoids,
density 0.75663449703348885754..., 0.003227 above SM2. Its exact rational
reduced density is the threshold (lo = hi). The checker reports it with
`kind: internal_pilot` and the label "Internal (not a published record)".
The output field `binding_threshold` names the largest threshold and the
density needed to succeed (that threshold + 10^-6).

## Budgets and inconclusive results

* Each numeric token has at most 2000 characters. Each reduced
  numerator or denominator has at most 4096 bits.
* At most 200,000 ellipsoids, and a file of at most 16 MiB.
* 5x10^7 bin visits, 5x10^7 centre-distance tests and 2x10^6 exact pair
  tests.
* 10^10 work units. A pair test costs 40 (B/64)^2 units, where B is the
  bit length of P's largest coefficient. A Sturm run costs a further
  2000 (B/64)^2. LLL steps are charged similarly.

Exhausting any budget gives `status: inconclusive`, `valid: null`, exit
code 2. The packing is never called invalid in that case.
