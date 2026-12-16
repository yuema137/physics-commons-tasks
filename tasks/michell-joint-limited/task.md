# The lightest cantilever truss with only a few joints

**Field:** structural mechanics, optimal design (Michell trusses, layout
optimisation). Literature search: December 2026.

## The question

A load hangs from the free end of a cantilever, and the cantilever is pinned
to a wall at two points. If the truss may have at most k joints, how little
material can it use to carry the load?

## Setting

A **truss** is a set of straight bars joined by frictionless pins. Each bar
carries only an axial force f (tension f > 0, compression f < 0). The model
is the Michell cantilever of Fairclough and Gilbert (2020, Section 4.2,
Fig. 9). Q is the load scale, so the applied load is 2Q. d is the length
scale: the pins are 2d apart and the domain is 5d × 4d. σ is the allowable
stress. Units are chosen so that d = Q = σ = 1, so all volumes are in units
of Qd/σ.

- **Design domain:** the closed rectangle 0 ≤ x ≤ 5, 1/2 ≤ y ≤ 9/2. All
  nodes lie in it, boundary included.
- **Supports:** two pins, at (0, 3/2) and (0, 7/2). A pin supplies any
  reaction force but no moment. A node placed at a pin position is a support
  node, and it counts as a joint like any other node. Both pins are needed
  in practice: one pin cannot balance the moment of the load about it.
- **Load:** a single force of magnitude 2 (that is, 2Q), pointing straight
  down, at (5, 5/2), the middle of the right edge.
- **Material:** allowable stress 1, the same in tension and compression.
  The paper does not state this for the example. It is implied because the
  paper uses Chan's equal-stress solution, and because its published 3-joint
  areas (both √26) and its +31.9% are reproduced only with equal limits (see
  `docs/verification.md`).

A bar of length L carrying force f needs cross-section area |f|/σ.
Its volume is therefore |f|·L. The **volume** of a truss is

  V = Σ |f|·L over all bars.

This is the quantity to minimise. As in the paper, the model ignores
buckling, self-weight, joint size and kinematic stability.

**Joints.** Every node is a joint, including both supports and the loaded
point. Each distinct point where bars cross partway along their lengths is
also one joint, since a builder must connect or pass the bars there. Bars may
not pass through a node or overlap along a line; split a bar instead. This
follows Fairclough and Gilbert, whose optimiser counted crossings per bar
pair and did not treat three or more bars crossing at one point.

**Free variables.** You choose the number of nodes and their positions (any
rational coordinates in the domain, not a grid), which pairs are joined by
bars, and the force in each bar. Forces must balance the load exactly at
every node except the two pins.

**Force density.** You give each bar's force density t = f/L. The force on
node i of a bar from p_i to p_j is then the rational vector t·(p_j − p_i),
and the volume |t|·L² is rational. This loses nothing, because rational
nodes always admit an optimal rational t.

**Worked example.** Join each pin directly to the load point. Each bar has
length √26. Equilibrium at (5, 5/2) gives t = −1 for the lower bar
(compression) and t = +1 for the upper bar (tension). Each bar therefore
carries force √26, and V = 26 + 26 = 52. This truss has 3 joints.

## Why it matters

Michell (1904) showed that the minimum-volume truss for a given load is
generally a continuum of infinitely many thin bars and joints. Such
structures are the benchmark for structural efficiency. For this cantilever
the minimum is V_T ≈ 39.43 Qd/σ.

Fairclough and Gilbert note that such continua "are often challenging or
impossible to construct in practice". Following Parkes (1975) and Prager
(1977), they measure complexity by the number of joints, counting crossings,
which "will appear to be additional joints from the point of view of the
designer". The question is the price of simplicity: how much extra material
k joints cost. A joint limit makes the problem combinatorial and
non-convex, so good designs are hard to find and certify.

## What is known

- **Michell (1904):** optimality conditions for minimum-volume frames.
- **Chan (1960):** solved this two-pin cantilever. Fairclough and Gilbert
  quote V_T = 39.43 Qd (= Qd/σ with σ = 1) from his equations. That value is
  rounded, so the true V_T lies in [39.425, 39.435]. No truss has
  V < V_T.
- **Prager (1977, 1978):** a fixed cost per joint; 3-, 6- and 11-joint
  cantilever forms; unequal tension/compression limits in 1978. Fairclough
  and Gilbert confirm his forms, but his 11-joint volume 36.41 Qd/σ "can
  clearly be seen to be incorrect, as it is lower than the minimum value".
- **Mazurek, Baker and Tort (2011):** optimised the joint positions of
  simple trusses directly, building on graphic statics. They recovered
  Prager's geometric rules, which Fairclough and Gilbert summarise as "the
  angles between members at every unsupported joint should be identical".
  Fairclough and Gilbert's asymmetric 8-joint design resembles the
  asymmetric layout in Mazurek et al., fig. 22.
- **Fairclough and Gilbert (2020):** a mixed-integer linear program (MILP)
  on a 99-node grid (spacing 1/2, 4851 candidate bars), with crossings
  counted, followed by local geometry optimisation (GO) of the nodes.
  Table 2 gives the volumes and the range of a constant joint cost c_j
  (in % of V_T) for which each design minimises volume + c_j × joints.

| k (joints) | MILP | MILP + GO | Optimal for joint cost c_j | Proven optimal? |
| --- | --- | --- | --- | --- |
| 3 | +31.9% | +31.9% | 15.11% – ∞ | yes (unique topology, V = 52) |
| 4 | +17.4% | +16.8% | 6.25% – 15.11% | no |
| 5 | +10.7% | +10.5% | 6.24% – 6.25% | no |
| 6 | +5.3% | +4.3% | 0.69% – 6.24% | no |
| 7 | +4.9% | +3.9% | N/A | no |
| 8 | +4.3% | +2.9% | 0.45% – 0.69% | no |
| 9 | +3.9% | +2.8% | N/A | no |
| 10 | +3.6% | +2.6% | N/A | no |
| 11 | +3.1% | +1.6% | 0.09% – 0.45% | no |

Volumes are percentages above V_T = 39.43. In what follows, **p_k** is the
"MILP + GO" percentage for k joints in this table. "N/A" means the design is
cheapest for no joint cost: it saves less volume per added joint than its
neighbours. Such k may therefore be easier targets.
The MILP is globally optimal only on the 0.5 grid. GO is local, and the
authors state that it "cannot be proven to identify a global optimum".
The proven bounds are V ≥ V_T ≥ 39.425 for every truss, and V = 52
exactly for k = 3. Whether better k-joint trusses exist for k ≥ 4 is open.
A literature search in December 2026 (web searches, OpenAlex and Crossref
look-ups, and the first author's 2019 PhD thesis) found no later published
or public result that improves these values.

## What has been tried

The task builders searched in December 2026, using about 2 CPU-hours
(details: `docs/pilot-searches.md`). Search A started from the published
layouts. In rounds, it applied every single edit (insert or delete a node,
flip a bar) to each k's best design, followed by local geometry
optimisation and an exact re-check. It stopped when a full round gave no
improvement. Search B enumerated every statically determinate topology with
at most 6 nodes and optimised each locally. Both covered only statically
determinate topologies, and the geometry optimisation was local.

| k | 4–6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- |
| best found | published | 40.961551 | 40.577677 | **40.488254573617…** (+2.684%) | **40.375728904714…** (+2.399%) | 40.050885 |
| below published threshold? | no | no | no | yes | yes | no |

At k = 7 the search improved on the rebuilt published layout (40.963386),
but not on the rounding band. The k = 9 and 10 designs, internal results
and not published records, ship as `examples/internal-pilot-k9` and
`internal-pilot-k10` and set those thresholds.

## Your task and what counts as success

For each scored k = 4…11, find a truss with at most k joints.
**Success at k means the checker reports `improves_threshold: true` for k:
the truss is valid, has at most k joints, has V < T_pub(k), and, where an
internal pilot exists (k = 9, 10), V ≤ V_pilot(k)·(1 − 10⁻⁶).**

T_pub(k) = 39.425·(1 + (p_k − 0.05)/100) is the lower end of the band
[39.425·(1 + (p_k − 0.05)/100), 39.435·(1 + (p_k + 0.05)/100)]. That band
contains the published volume, allowing for the rounding of p_k and of V_T.
Our exact rebuilds of the published layouts all lie inside their bands. The
pilot margin (relative 10⁻⁶, inclusive) stops a re-rounded pilot design
from counting.

| k | scored | T_pub(k) (exact) | rebuilt published layout | V_pilot(k) | you must reach |
| --- | --- | --- | --- | --- | --- |
| 3 | control | 51.9818625 | 52 | – | V < 51.9818625 |
| 4 | yes | 46.0286875 | 46.041411 | – | V < 46.0286875 |
| 5 | yes | 43.5449125 | 43.579106 | – | V < 43.5449125 |
| 6 | yes | 41.1005625 | 41.117644 | – | V < 41.1005625 |
| 7 | yes | 40.9428625 | 40.963386 | – | V < 40.9428625 |
| 8 | yes | 40.5486125 | 40.577677 | – | V < 40.5486125 |
| 9 | yes | 40.5091875 | 40.514018 | 40.488254573… | V ≤ 40.488214085 |
| 10 | yes | 40.4303375 | 40.452644 | 40.375728904… | V ≤ 40.375688528 |
| 11 | yes | 40.0360875 | 40.050885 | – | V < 40.0360875 |

T_pub is exact; the displayed pilot targets are rounded down
(conservatively); other volumes are shown to 6 decimals. The exact values
in `verifier/baselines.json` govern. Each k is reported separately, with no
aggregate score. A truss with J joints
qualifies for every k ≥ J. Trusses with 12 or more joints are checked but
not compared. k = 3 is a closed control.

A success at k shows that the 2020 design (and, for k = 9 and 10, the pilot
design) is not optimal. It does not show that yours is, or anything about
other k.

## Submission format

Put `truss.json` in a submission directory:

```json
{
  "schema": 1,
  "nodes": [["0", "3/2"], ["0", "7/2"], ["5", "5/2"]],
  "bars": [[0, 2, "-1"], [1, 2, "1"]]
}
```

This is the worked example. `nodes` lists (x, y) and must include the load
point (5, 5/2); nodes at (0, 3/2) and (0, 7/2) are the pins. Each bar is
`[i, j, t]`: two node indices and the force density t (tension positive).
Numbers other than `schema` and indices are exact rational strings (`"2"`,
`"2.57"`, `"257/100"`), not JSON floats. Nodes must be distinct and used by
some bar; bars must join different nodes, not repeat, and have t ≠ 0.

## What the checker verifies

Run `python3 verifier/check.py SUBMISSION_DIRECTORY`. It uses only exact
rational and integer arithmetic.

1. **Input:** well formed, nodes in the domain, rules above.
2. **Equilibrium:** at every non-pin node the bar forces plus the load sum
   to exactly zero; pin reactions are reported.
3. **Joints:** with coordinates scaled to integers, a node inside a bar is
   rejected, crossing bar pairs are found by exact orientation tests, and
   joints = nodes + distinct crossing points.
4. **Volume:** V = Σ |t|·L² exactly, plus a decimal enclosure and the
   percentage above 39.43.
5. **Comparison:** for each k from max(J, 3) to 11, the binding threshold
   and its rule, the published and internal values with the margin, and the
   flags `improves_published`, `improves_internal_pilot` and
   `improves_threshold` (the success flag above). `improves_any_reference`
   is true only if a scored k has `improves_threshold: true`.

The output is one JSON line. **valid** (exit 0): a legal truss with its
results. **invalid** (exit 1): malformed input or a broken rule, with the
reason. **inconclusive** (exit 2, `valid: null`): a resource limit was hit;
this says nothing about the truss. There is no separate error status.

**Resource limits:**
- input: 4 MiB, 20,000 nodes and 40,000 bars;
- numbers: 1024 bits per numerator or denominator, 800 characters each;
- coordinates: a common denominator of at most 4096 bits, so use a shared
  denominator such as decimals;
- 40,000,000 exact segment tests (about 30 s worst case). An 18,000-bar
  truss checks in under a second.

## Files you receive

- `task.md`, `README.md`: this statement and a quick start.
- `verifier/check.py`: the checker (Python 3.9+, standard library only).
- `verifier/baselines.json`: exact thresholds.
- `examples/published-k3` … `published-k11`: exact rational rebuilds of the
  published layouts. They are valid and do not beat the thresholds.
- `examples/internal-pilot-k9`, `internal-pilot-k10`: the internal pilot
  designs that set the k = 9 and 10 thresholds.
- `docs/verification.md`: derivations and baseline reconstruction.
  `docs/literature.md`: literature notes. `docs/pilot-searches.md`: the
  task builders' pilot searches.
- `tests/`: unit tests and a large-truss control.
- `trials/`: example submissions, valid and invalid, run through the
  checker, plus one Online Resource file they use.

## References

1. A. G. M. Michell, The limits of economy of material in frame-structures,
   Philosophical Magazine 8 (1904) 589–597,
   https://doi.org/10.1080/14786440409463229.
2. A. S. L. Chan, The design of Michell optimum structures, College of
   Aeronautics Cranfield, Report 142 (1960). Technical report, no DOI;
   cited for V_T by Fairclough and Gilbert (ref. 7).
3. W. Prager, Optimal layout of cantilever trusses, Journal of Optimization
   Theory and Applications 23 (1977) 111–117,
   https://doi.org/10.1007/BF00932301.
4. W. Prager, Optimal layout of trusses with finite numbers of joints,
   Journal of the Mechanics and Physics of Solids 26 (1978) 241–250,
   https://doi.org/10.1016/0022-5096(78)90019-4.
5. E. W. Parkes, Joints in optimum frameworks, International Journal of
   Solids and Structures 11 (1975) 1017–1022,
   https://doi.org/10.1016/0020-7683(75)90044-X.
6. A. Mazurek, W. F. Baker, C. Tort, Geometrical aspects of optimum truss
   like structures, Structural and Multidisciplinary Optimization 43 (2011)
   231–242, https://doi.org/10.1007/s00158-010-0559-x.
7. H. Fairclough, M. Gilbert, Layout optimization of simplified trusses
   using mixed integer linear programming with runtime generation of
   constraints, Structural and Multidisciplinary Optimization 61 (2020)
   1977–1999, https://doi.org/10.1007/s00158-019-02449-7 (CC BY 4.0).
   Section 4.2, Fig. 9, Table 2, Online Resource 1.
