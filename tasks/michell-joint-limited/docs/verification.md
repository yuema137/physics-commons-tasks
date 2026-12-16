# What is checked, and why it is exact

The reconstruction and the V_T sanity check below were done with
preparation scripts that are not part of this package. Their results are
shipped as `examples/published-k*` and `verifier/baselines.json`, which
the checker and tests use directly. The source article and its Online
Resources are cited in `docs/literature.md`.

## Problem data, as extracted from the source

From Fairclough & Gilbert (2020), Section 4.2, Fig. 9 and Online Resource 1:

| Item | Source statement | Value used |
| --- | --- | --- |
| Domain | Fig. 9: grey rectangle 5d wide, 4d high, 11 × 9 grid of nodes at spacing d/2 ("fully connected ground structure", 99 nodes, 4851 members) | [0,5] × [1/2, 9/2] |
| Supports | Fig. 9: two pins on the left edge, 2d apart, on grid rows 3 and 7 of 9; Online Resource 1 nodes `0, 0, 1.5` and `1, 0, 3.5` | pins at (0,3/2), (0,7/2) |
| Load | Fig. 9: arrow labelled 2Q, downward, at the middle of the right edge; Online Resource 1 node `2, 5, 2.5` | (0,−2) at (5,5/2) |
| Stress limits | Section 2.1 uses σ_T, σ_C; no Michell-specific values given | σ_T = σ_C = 1 (see below) |
| Units | "V_T = 39.43Qd"; areas in Online Resource 1 | d = Q = σ = 1; volume in Qd/σ |
| Self-weight, buckling | Not mentioned for this example; Section 2.1: buckling only via reducing σ_C | none |
| V_T | "can be found using equations derived by Chan (1960) to be V_T = 39.43Qd" | 39.43, treated as rounded |

The Online Resource coordinates use the frame above. The figure is
consistent with it: the 9 grid rows are y = 1/2, 1, …, 9/2.

**Equal stress limits.** The paper does not state σ_T and σ_C for this
example. Equal limits are implied three ways. First, Chan's Michell
cantilever solution, which the paper uses for V_T, assumes equal limits.
Second, the paper's Section 1 contrasts its Michell discussion with
"Prager (1978) extends these rules to the case where σ_T ≠ σ_C". Third,
and decisively, the Online Resource areas and the published percentages are
reproduced only with σ_T = σ_C. For the 3-joint truss the tension and
compression bars have equal forces √26 Q and lengths √26 d. The listed
areas are 5.10 = √26 for both. The volume 52 is 31.88% above 39.43,
matching the published +31.9%.

**Joints.** Section 2.2 defines a joint flag v_j that is on when any
member with positive area touches node j. Constraint (6a) adds one flag for
each crossing pair of members to the same limit η. The 3-joint result has
exactly three nodes: two supports and the loaded node. Hence supports and
the loaded node count. The paper states that three or more members meeting
at one crossing point are not treated ("this extension will not be
considered further"). This task counts each distinct crossing point once.
The two rules agree whenever no three bars are concurrent at a crossing.

## Force densities: exact equilibrium and exact volume

A submitted bar (i,j,t) has force f = t·L, with L = |p_j − p_i|. Its force
on node i is f·(p_j − p_i)/L = t·(p_j − p_i), a rational vector. At every
node other than the two pins, the checker sums these vectors and the
external load in `fractions.Fraction`. Any non-zero residual is rejected.
Pins may take any reaction; the reactions are reported. They balance the
load and its moment automatically, because the bar forces are internal.

For one load case, the minimum volume of a truss with given members and
forces is attained by fully stressed bars, area |f|/σ. Its volume is

    V = Σ |f_b| L_b / σ = Σ |t_b| L_b².

L_b² is rational, so V is an exact rational and needs no square root.
The usual stress constraint |f| ≤ σ·a holds by construction, so no separate
"overstressed" state exists in this format. Supplying forces instead of
areas loses no designs: equilibrium plus σ-feasible areas is equivalent to
equilibrium plus V ≥ Σ|f|L/σ.

**No loss from rational force densities.** For fixed rational node positions
the volume-minimising forces solve a linear program with rational data,
so a rational optimal vertex exists. Forces f themselves are generally
irrational, which is why the format uses t.

**Not checked.** As in the source's plastic layout formulation, kinematic
stability is not checked: a truss that is a mechanism but balances this
one load is accepted. Buckling, joint mass and self-weight are also
ignored.

## Joint counting with exact integer geometry

All coordinates are multiplied by their least common denominator D, giving
integers. Then:

1. **Node inside a bar.** For each bar, nodes whose x lies in the bar's
   x-range are found by binary search over nodes sorted by x. Any node other
   than the two ends inside the y-range with orientation 0 is strictly
   inside the bar, so the design is rejected. Splitting the bar there with
   the same force gives an equivalent design. This rule also rejects any
   collinear overlap of two bars. If two distinct, non-duplicate collinear
   segments share a stretch of positive length, an endpoint of one lies
   strictly inside the other.
2. **Proper crossings.** Bars are sorted by minimum x and swept: bar b is
   compared with later bars until their minimum x exceeds b's maximum x.
   Then y-ranges are tested. Bars sharing an end node are skipped; after
   step 1 they can meet only at that node. Two other bars cross iff the
   integer orientations satisfy o(a,b,c)·o(a,b,d) < 0 and
   o(c,d,a)·o(c,d,b) < 0. A zero orientation means an endpoint lies on the
   other bar's line. It cannot lie inside that bar after step 1 and is not
   one of its ends, so no intersection occurs. The crossing point is
   computed as an exact rational, and distinct points are counted.
3. joints = number of nodes + number of distinct crossing points.

Duplicate nodes, duplicate bars, zero-length bars, zero force densities,
unused nodes and nodes outside the closed domain are rejected earlier. All
bars lie in the domain because the domain is convex.

The unit tests include an independent rational brute-force intersection
oracle over 300 random small trusses, a three-bars-concurrent case,
collinear chains, a near miss at distance 10⁻⁴⁰ and a 10⁻³⁰ force
perturbation.

## Published thresholds

The paper's Table 2 "MILP+GO" values p_k, k = 3…11, are percentages above
V_T, rounded to 0.1%. V_T = 39.43 is itself rounded. The published volume is
therefore only known to lie in

    I_k = [39.425 (1 + (p_k − 0.05)/100), 39.435 (1 + (p_k + 0.05)/100)].

**Reconstruction.** A preparation script read Online Resource 1 with a
strict numeric parser. For each k it took the listed layout and solved its
statically determinate equilibrium exactly. In every file, bars = 2·(nodes
− 2). It then moved the free nodes, keeping the topology, to lower the
volume. This is the paper's own geometry-optimisation step, done here with
Nelder–Mead and Powell in floating point. The resulting coordinates are
rounded to multiples of 10⁻⁶ and re-solved exactly. Only the exact
re-solved volume is used. The examples `examples/published-kN` are these
rational trusses.

**Correction of two resource files.** In the 6- and 11-joint files, the node
labels of the two supports are interchanged relative to the member list.
Read literally, three bar pairs cross in the 6-joint file (9 joints) and
eight in the 11-joint file (19 joints). The literal files give +195% and +326% volumes
and member areas inconsistent with the listed areas. After exchanging the
coordinates of nodes 0 and 1, all listed areas are reproduced to within
0.01, and the volumes are +4.280% and +1.576%. Both values agree with
Table 2 and with the symmetric drawings in Figs. 10–11. The trial
`esm6-labels-as-listed` keeps the literal file, so the checker counts 9
joints there.

**Results** (percent relative to 39.43):

| k | Table 2 | literal resource layout, exact | after light GO, exact | inside I_k |
| --- | --- | --- | --- | --- |
| 3 | +31.9 | +31.879 | +31.879 | yes |
| 4 | +16.8 | +16.768 | +16.768 | yes |
| 5 | +10.5 | +10.524 | +10.523 | yes |
| 6 | +4.3 | +4.280 (labels corrected) | +4.280 | yes |
| 7 | +3.9 | +3.890 | +3.889 | yes |
| 8 | +2.9 | +2.912 | +2.911 | yes |
| 9 | +2.8 | +2.788 | +2.749 | yes, at the edge |
| 10 | +2.6 | +3.932 | +2.594 | yes |
| 11 | +1.6 | +1.576 (labels corrected) | +1.575 | yes |

The 10-joint resource layout has near-collinear fan nodes. Its member
forces are sensitive to the two-decimal rounding of coordinates, and the
literal volume is +3.93%. A light GO returns it to +2.594%, consistent with
the paper. The 9-joint GO value, +2.749% relative to 39.43, is 0.001
percentage points below the rounding edge 2.75%. It remains inside I_k
because V_T itself is only known to within ±0.005. This is not evidence
that the paper's value is suboptimal or wrong, but it is noted. No
reconstruction falls below its published interval.

**Thresholds.** published_threshold_k = min(lower end of I_k, rebuilt
published volume), which equals the lower end of I_k for every k. A
submission improves on it iff V < published_threshold_k (`improves_published`).

For k = 9 and 10 there is also an internal pilot volume V_pilot from the
task builders' pilot searches (`docs/pilot-searches.md`): the exact
volume of `examples/internal-pilot-k9` or `-k10`. It is labelled "Internal
(not a published record)", and it was re-verified with this checker
when `baselines.json` was generated.
Improving on it requires V ≤ V_pilot·(1 − 10⁻⁶) (`improves_internal_pilot`).
The margin is the checker constant `INTERNAL_PILOT_MARGIN` = 1/1000000,
mirrored in `baselines.json`. `improves_threshold` is true iff every
threshold present for k is met. For k = 9 and 10 the internal one binds.

The success rule, in the same form as task.md: Success at k means the checker reports `improves_threshold: true` for k: the truss is valid, has at most k joints, has V < T_pub(k), and, where an internal pilot exists (k = 9, 10), V ≤ V_pilot(k)·(1 − 10⁻⁶).

Only scored limits (k = 4–11) set `improves_any_reference`. All comparisons
are exact rational comparisons. The tests check four cases: the pilot
itself, a real re-rounded copy about 2·10⁻¹² lower, and a volume 10⁻¹²
lower are all not improvements; V_pilot·(1 − 2·10⁻⁶) is an improvement.

## Sanity reproduction of V_T

A preparation script solved the plastic layout LP of the paper's equation
(1) with σ = 1 on uniform grids over the domain. It used either all node
pairs (full connectivity) or member adding. Every LP optimum is the volume of a
real truss, so it is an upper bound on the continuum optimum. Results:

| grid spacing | nodes | members | volume | above 39.43 |
| --- | --- | --- | --- | --- |
| 0.5 (paper's grid) | 99 | 4851 (full) | 40.452381 | +2.593% |
| 0.25 | 357 | 63546 (full) | 39.823676 | +0.998% |
| 0.125 | 1353 | 914628 (full) | 39.580868 | +0.383% |
| 0.125, domain y ∈ [−3/2, 13/2] | 2665 | member adding (stall stop) | 39.580868 | +0.383% |

The 0.5 row reproduces the paper's "40.45Qd, an increase of 2.6% over V_T"
and its member count 4851. This confirms the geometry, load magnitude 2Q and
units. The values decrease toward 39.43. Aitken extrapolation of the three
spacings gives 39.428, consistent with the published V_T = 39.43. The
widened domain gives the same volume, so the rectangle does not constrain
the optimum at this resolution. The fully connected h = 0.125 LP took
79 s with a peak memory footprint of about 2.6 GB. This is a consistency check, not a proof of Chan's
value. A rigorous lower bound would need a Michell dual (virtual
displacement) certificate and is outside the scope of the checker. The
checker only reports percentages relative to the published 39.43.

## Resource budgets

| quantity | limit |
| --- | --- |
| input file | 4 MiB |
| nodes / bars | 20,000 / 40,000 |
| numerator or denominator | 1024 bits; numeric string ≤ 800 characters |
| common coordinate denominator | 4096 bits |
| segment tests (node-in-bar candidates + bar-pair candidates) | 40,000,000 |

Measured with Python 3.9.6 on an Apple-silicon laptop:

* A 17,993-node, 18,000-bar truss, the 11-joint design with every bar split
  into 1000 pieces, is checked in 0.6 s. Its volume is identical to the
  unsplit design. See `tests/large_control.py`.
* A worst case of 3000 mutually overlapping long bars needs 22.5 million
  pair tests and finds 2.25 million crossings in 18 s.

Exceeding a budget gives `status:"inconclusive"`, `valid:null`, exit code
2. It does not mean the truss is illegal.
