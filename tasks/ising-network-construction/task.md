# Better planar Ising networks with seven to twelve neighbours per spin

An Ising network has a tiny magnetic variable at each node: either +1 or -1.
Every connected pair prefers the same sign. Thermal fluctuations destroy their
collective ordering above the critical temperature Tc. Can the arrangement of
the connections raise Tc while keeping both the strength of every connection
and the number of neighbours available to each node fixed?

## Research target

Choose one neighbour budget q from **{7, 8, 9, 10, 11, 12}**. Construct a simple,
connected planar network that repeats in two independent Euclidean directions.
Every node must have at most q distinct neighbours. All physical bonds have the
same ferromagnetic coupling J > 0, with no external magnetic field:

    H = -J sum_{edges {i,j}} s_i s_j,       s_i in {-1,+1}.

The measured quantity is theta_c = kB Tc / J for the infinite periodic network.
Distances do not alter J; this is a question about the interaction graph. The
periodic cell, number of node types, distribution of degrees, connection pattern,
and planar drawing remain free. Faces must be bounded topological disks; bonds
may have polygonal bends but cannot cross except at their common nodes. Parallel
physical bonds and physical self-bonds are forbidden.

**Complete the task by strictly exceeding the frozen published construction
benchmark at at least one of the six budgets.** The reference at q accounts for
known constructions with maximum degree at most q, not just degree exactly q.
Different budgets are compared separately. A construction is enough; a proof of
global optimality is not required. Improvements smaller than a chosen percentage
are allowed if the exact verifier can separate the temperatures.

The evaluator owns the benchmark file and all reference networks. A submission
cannot select a weaker threshold. These references were frozen after reading the
reviewed pre-submission sources, including He (30 November 2026), Joseph and
Boettcher (2026), and Joseph, Walsh and Boettcher (2026). A rounded value in a
paper's table is not an exact passing threshold. The reference network is checked
by the same exact graph algebra as the submission.

Tc is the spontaneous-magnetization transition of the infinite system: fix exterior
spins to +1 in larger and larger finite regions, take the infinite-volume Gibbs
limit, and use the supremum of temperatures with positive spontaneous magnetization.
The published theorem below identifies that transition with the finite critical equation.

## What to submit

Place `network.json` in a submission directory. For example, this describes
a square lattice, compared under a budget of 12 neighbours:

```json
{
  "schema": 1,
  "q_budget": 12,
  "vertices": [["0", "0"]],
  "edges": [
    {"u": 0, "v": 0, "shift": [1, 0]},
    {"u": 0, "v": 0, "shift": [0, 1]}
  ],
  "precision_bits": 80
}
```

Coordinates use the two period vectors as their basis. Node coordinates lie
in the half-open unit square, 0 <= x,y < 1. Translating the listed nodes and
bonds by every integer pair produces the infinite network. An affine change
of coordinates normalizes any two independent periods this way; it preserves
planarity and connectivity, and the Ising coupling depends only on bonds.

An edge from `u` to `v` with `shift: [a,b]` goes from the listed node `u` to the
copy of node `v` translated by (a,b). List each undirected bond orbit once.
The apparent self-edges in this square example connect different copies of a
node; they are not physical self-bonds. The degree is four, not two, because
each spin also has neighbours to its left and below.

By default an edge is straight. An optional `bends` array gives intermediate
points along a polygonal path, in the same coordinates and relative to the
source node's cell. For instance `"bends": [["1/2","1/10"]]` on the first
square edge bends it upwards. Bends do not introduce spins. Coordinates and
bend coordinates are exact rational strings, either fractions or finite
decimals. Vertex indices and translation shifts are integers. A submission
supplies geometry and connections; it does not supply its own temperature or
critical equation for the checker to trust.

## Checking the infinite network and its temperature

Run from this task directory:

```sh
python3 verifier/check.py /path/to/submission
```

The checker first verifies all translated segment intersections using exact
rational arithmetic. It checks actual neighbour counts and bond uniqueness,
and verifies that the infinite lift is connected. Quotient connectivity alone
is insufficient: a bond to the copy two cells away can leave several separate
infinite components. Face walks, their translation shifts, areas and the
Euler characteristic verify that the embedding is cellular on the torus and
has bounded disk faces in the plane.

It then derives a critical polynomial from the supplied network. In the
finite periodic quotient, an even subgraph is a selection of bonds for which
each node has even degree. For each such selection A, let h(A) be the pair of
winding parities around the two periodic directions. Define

    P_G(x) = sum_{h(A)=(0,0)} x^|A| - sum_{h(A)!=(0,0)} x^|A|.

Cimasoni and Duminil-Copin's theorem proves that its unique root xc in (0,1)
gives the infinite-system transition:

    xc = tanh(J/(kB Tc)),        theta_c = 1 / artanh(xc).

The checker sums these contributions by exact graph algebra. A degree-one
node forces its incident bond to be absent from an even subgraph. At a
degree-two node, both incident bonds must be selected or neither, so the
checker replaces them by a virtual bond with the product weight and combined
winding parity. These virtual bonds are algebraic variables, not extra physical
couplings. They can be parallel even though the original physical graph is simple.
A frontier dynamic program then accumulates node parities, winding parity and
original bond counts, forgetting a node only after imposing its evenness
constraint. This computes the same polynomial without enumerating every
individual subgraph. The checker brackets xc by exact polynomial signs. A positive series with an explicit remainder
bound encloses artanh, giving a rigorous rational interval for theta_c.
`precision_bits` controls root bracketing; its default is 80 and allowed
values are 32 through 1024. Decimal intervals in the output are rounded
outwards, so they are also bounds rather than ordinary rounded estimates.

## Frozen attainable references

The following decimal displays are for orientation. Passing comparisons use the
exact critical polynomials derived from the bundled reference graphs.

| Budget q | Highest reviewed reference | theta_c (display only) |
| --- | --- | --- |
| 7 | Spotted Triangular | 3.84483453645253280053... |
| 8 | Tri-Hexagonal | 4.05085574857685203332... |
| 9 | Half-Interpolated Triangular | 4.40439254994832908563... |
| 10 | SrCuBO-10 | 4.44522809360993617102... |
| 11 | Rep-11 | 4.45218104108431437086... |
| 12 | Laves-Star | 5.00704969054264476969... |

At each budget, the checker also includes every listed lower-degree reference.
The largest values increase along this list. No interpolation of these six
numbers is used, and budgets between them are not separate tasks.

## What counts as a completed answer

The checker reports these separately:

- `admissible`: the network satisfies the graph and neighbour-budget rules.
- `critical_temperature_verified`: its infinite-system critical temperature lies
  in the reported rational interval.
- `research_target_met`: it strictly improves the evaluator-owned benchmark at
  its chosen budget.

Top-level `valid` refers to completion of this research answer: true only for a
verified improvement, false for an inadmissible or non-improving answer, and null
when the check cannot decide. Use `admissible` for graph validity alone.

Only `status: target_met` completes the research target and returns exit code 0.
A legal square lattice or a reproduced reference can have a verified temperature
while `status: target_not_met` and `research_target_met: false` return exit code 1.
An invalid design also returns exit code 1 with `valid: false`.

Temperature comparison is done using the exact critical-weight intervals.
Temperature increases as the critical weight decreases. The candidate's upper
critical-weight bound must be smaller than every reference's lower bound.
Identical critical polynomials are equality controls and do not pass. If bounds
overlap without a proved ordering, the answer is inconclusive (exit code 2);
the solver may increase `precision_bits` or submit a better graph.

A benchmark marked `candidate` cannot award completion. The released evaluator
uses the frozen benchmark bundled with the task; changing the benchmark creates
a different task version. Its reference graphs are supplied for reproducibility.
Their temperatures are recomputed, not trusted as self-reported decimal numbers.

## Literature and benchmark review

The earlier proposal compared only against a triangular-base Apollonian family.
That is an attainable construction but not the strongest published one at every
budget. In particular, Table 3 of Joseph, Walsh and Boettcher lists stronger
small non-dyadic-degree constructions. Joseph and Boettcher establish optimality
of the triangular lattice at q = 6, so q = 6 is outside this improvement task.
He's pre-submission construction refutes the conjectured Apollonian curve at
q = 192 and establishes square-root growth of the optimal temperature with the
degree budget. Those facts are context, not an unsolved target of this task.
The separate proof question must therefore be reposed rather than repeated.

The exact small-degree reference list is bundled in `benchmarks/`. Its source
audit is retained in the revision workspace. The selected thresholds are the
strongest attainable constructions located in the reviewed pre-submission
sources; this is not a theorem that they are globally optimal. No unpublished
construction found while preparing this task is silently promoted to the baseline.

## Resource limits

There is no fixed mathematical cap on cell size or number of node types. The
external research budgets are the six values listed above. The exact frontier
computation can be exponential in graph width, so the supplied checker has a real computation
budget: by default 5,000,000 work units and 120 elapsed seconds. Geometry tests,
dynamic-program states, polynomial evaluations and series terms consume work. Larger
runs may set `--work-limit N --seconds S`. These budgets do not change the
physical problem or the neighbour budget.

Inputs are limited to 16 MiB, each rational or integer token to 2500 characters,
and each rational numerator/denominator or integer to 8192 bits. Internal
transcendental series fractions have a 2,000,000-bit arithmetic budget. At most
1,000,000 frontier states may be stored at a time. Exceeding
one of these limits returns `status: inconclusive, valid: null`; it does not
show the network is invalid. A failure of an actual network condition returns
`status: invalid, valid: false`. A larger exact algorithm such as a signed
Pfaffian/Kac-Ward implementation can extend computational reach without
changing the question. Squaring the critical polynomial and using its endpoint
signs would be incorrect; this checker evaluates the signed polynomial itself.

Rational drawings do not restrict the intended connection patterns: a finite
noncrossing periodic polygonal drawing can be perturbed to rational coordinates
while preserving its finite graph and incidences. The drawing represents the underlying finite combinatorial periodic embedding.

## Sources

- D. Cimasoni and H. Duminil-Copin, *The critical temperature for the Ising model
  on planar doubly periodic graphs*, EJP 18 (2013), Theorem 1.1.
  https://doi.org/10.1214/EJP.v18-2352
- D. N. Joseph and I. Boettcher, *Exact critical-temperature bounds for
  two-dimensional Ising models*, Physical Review E 113, 064113 (2026).
  https://arxiv.org/abs/2601.02502v2
- D. N. Joseph, C. M. Walsh and I. Boettcher, *Families of planar lattices with
  arbitrarily high Tc for the ferromagnetic Ising model*, Physical Review E 114,
  024133 (2026), especially Table 3.
  https://arxiv.org/html/2605.10017v2
- Z. He, *Periodic planar triangulations beyond an Apollonian Ising bound*,
  preprint (30 November 2026). https://doi.org/10.5281/zenodo.24699098
  The retrieved primary-source PDF and metadata are retained in the revision's
  literature directory; the record and version DOI should both be documented.
