# Better planar Ising networks with seven to eleven neighbours per spin

An Ising network has a tiny magnetic variable at each node: either +1 or -1.
Every connected pair prefers the same sign. Thermal fluctuations destroy their
collective ordering above the critical temperature Tc. Can the arrangement of
the connections raise Tc while keeping both the strength of every connection
and the number of neighbours available to each node fixed?

## Research target

Choose one neighbour budget q from **{7, 8, 9, 10, 11}**. Construct a simple,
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

**Complete the task by exceeding, at one of the five budgets, both evaluator
references for that budget by at least the margin for that budget:**

- the strongest public construction with maximum degree at most q, and
- the evaluator's internal search threshold, labelled "Internal (not a
  published record)": the best certified design from a disclosed, time-capped
  optimisation run (see "What has been tried").

The certified lower bound of the submission's theta_c must exceed the larger
certified upper bound of the two references by at least the margin for that
budget (in units of J/kB): **0.01 at q = 7 and 8, 0.02 at q = 9, 0.05 at q = 10
and 0.10 at q = 11**. The margin stops re-rounding and one-step edits of a
reference from counting. It is larger where our time-capped search was still
climbing when it stopped (q = 9 to 11); at q = 11 it was still climbing, and
uncertified designs near theta_c = 5.01 were seen, so success there requires
more than 5.046. A proof of global optimality is not required.

The evaluator owns the benchmark file and all reference networks. A submission
cannot select a weaker threshold. A rounded value in a paper's table is not an
exact passing threshold. Every reference network is re-checked by the same exact
graph algebra as the submission.

Tc is the spontaneous-magnetization transition of the infinite system: fix exterior
spins to +1 in larger and larger finite regions, take the infinite-volume Gibbs
limit, and use the supremum of temperatures with positive spontaneous magnetization.
The published theorem below identifies that transition with the finite critical equation.

## What to submit

Place `network.json` in a submission directory. For example, this describes
a square lattice, compared under a budget of 7 neighbours:

```json
{
  "schema": 1,
  "q_budget": 7,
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

## Frozen references

Decimals are for orientation; outward-rounded certified intervals. Passing
comparisons use the exact critical polynomials of the bundled networks.

| q | Best public construction (theta_c) | Internal threshold (theta_c), cell size | Margin | Required theta_c lower bound |
| --- | --- | --- | --- | --- |
| 7 | Gowda q_max=7 lattice, 3.910668086757 | 3.950769018891, 38 vertices / 114 bonds | 0.01 | > 3.960769018892 |
| 8 | Gowda Lambda_8, 4.223461273886 | 4.225430262115, 50 / 150 | 0.01 | > 4.235430262116 |
| 9 | Gowda Lambda_9, 4.433753625487 | 4.464963991811, 52 / 156 | 0.02 | > 4.484963991812 |
| 10 | Gowda Lambda_10, 4.694269357510 | 4.807724438787, 55 / 165 | 0.05 | > 4.857724438788 |
| 11 | Gowda Lambda_11, 4.865862244492 | 4.946197129391, 42 / 126 | 0.10 | > 5.046197129392 |

For comparison, Joseph and Boettcher prove theta_c <= 1/artanh(tan(pi/(2q))):
4.30412, 4.96032, 5.61201, 6.26060 and 6.90696 for q = 7, ..., 11. The
conjectured Apollonian curve theta*(q) of Joseph, Walsh and Boettcher (about
3.9323, 4.1908, 4.4232, 4.6345 and 4.8282) is already exceeded at every listed budget,
so it is not a threshold here.

## What counts as a completed answer

The checker reports these separately:

- `admissible`: the network satisfies the graph and neighbour-budget rules.
- `critical_temperature_verified`: its infinite-system critical temperature lies
  in the reported rational interval.
- `research_target_met`: it exceeds every evaluator reference at its chosen
  budget by the margin. `exceeds_all_published_references` and
  `exceeds_all_internal_references` report the two layers separately.

Top-level `valid` refers to completion of this research answer: true only for a
verified improvement, false for an inadmissible or non-improving answer, and null
when the check cannot decide. Use `admissible` for graph validity alone.

Only `status: target_met` completes the research target and returns exit code 0.
A legal square lattice or a reproduced reference can have a verified temperature
while `status: target_not_met` and `research_target_met: false` return exit code 1.
An invalid design also returns exit code 1 with `valid: false`.

Each reference comparison is an exact algebraic comparison of the two critical
roots. Temperature increases as the critical weight decreases. Different
critical polynomials can have the same critical root: any k x l supercell of a
network describes the same infinite network, and its polynomial is a different
multiple of the primitive-cell polynomial. The checker therefore decides
equality by computing the exact gcd of the two polynomials over Q and testing,
with a Sturm sequence, whether that common factor has a root inside both
isolating intervals. By Cimasoni and Duminil-Copin each critical polynomial has
exactly one root in (0,1), so such a common root is the critical point of both.
Otherwise the isolating intervals are refined exactly until they separate. An
equal reference never passes. The margin test then uses the certified theta_c
intervals; if the submission's interval straddles the required bound the
result is inconclusive (exit code 2), and the solver may raise `precision_bits`.

A benchmark marked `candidate` cannot award completion. The released evaluator
uses the frozen benchmark bundled with the task; changing the benchmark creates
a different task version. Its reference graphs are supplied for reproducibility.
Their temperatures are recomputed, not trusted as self-reported decimal numbers.

## Literature, internal search and why the thresholds are layered

Joseph and Boettcher prove the triangular lattice optimal at q = 6, so q = 6 is
excluded. Joseph, Walsh and Boettcher (2026) give sample small-degree lattices
(their Table 3 lists examples, not optimised designs) and conjecture the
Apollonian curve theta*(q). He (30 November 2026) refutes that curve at q = 192
and proves square-root growth of the optimum. Gowda and Newton (Zenodo, 14
December 2026) give explicit lattices exceeding theta*(q) for every q >= 8 and
for q >= 10 respectively; their strongest lattices are the published layer above
(Newton's 6-vertex q = 11 lattice, 4.857117, is slightly below Gowda's).

At q = 7 no public construction exceeded theta*(7) ~ 3.93228 when this revision
was prepared; the best public lattice gives 3.910668. Our search did: a
12-vertex network with theta_c = 3.945934 and the bundled 38-vertex threshold
with 3.950769. The maintainer independently reported a 16-vertex example with
theta_c = 3.933409 in the companion issue #902. The q = 12 budget is dropped:
Laves-Star is no longer the best known (Gowda's 17-vertex lattice gives
5.207067; our search reached 5.275061), so "is Laves-Star optimal" is settled.

The internal thresholds are the best certified designs of a disclosed,
time-capped search; they are not published records and not proved optima. The
search was still gaining at some budgets when stopped (see "What has been
tried" in the proposal and `verification/internal-search.json`).

## Resource limits

There is no fixed mathematical cap on cell size or number of node types. The
external research budgets are the five values listed above. The exact frontier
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
- N. O. Gowda, *Refuting Apollonian Ising Optimality for Every Coordination
  Number q_max >= 8*, Zenodo preprint v1.1 (14 December 2026).
  https://doi.org/10.5281/zenodo.25194727 (v1.0: 10.5281/zenodo.25177556)
- T. Newton, *Counterexamples to the Apollonian Ising Temperature Bound*, Zenodo
  preprint (14 December 2026). https://doi.org/10.5281/zenodo.25183412
