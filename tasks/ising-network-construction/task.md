# Build a planar Ising network that stays ordered at a higher temperature

A two-dimensional Ising magnet has a spin at each node. Each spin is either +1
or -1. Connected neighbours prefer to point the same way. At low temperature
this can produce a collective magnetization; thermal fluctuations destroy it
above a critical temperature, Tc.

Can a better arrangement of the connections raise Tc without making each
connection stronger or allowing a node more neighbours? Design such networks
and determine their critical temperatures with rigorous error bounds.

## Physical model and design space

Use the zero-field ferromagnetic Ising model

    H = -J sum_{edges {i,j}} s_i s_j,       J > 0,       s_i in {-1,+1}.

All bonds have the same coupling J. Distance does not additionally change the
coupling: this problem concerns the connection pattern of the interaction
network. Compare the dimensionless critical temperature theta_c = kB Tc / J.

The infinite network repeats under two independent translations in the ordinary
Euclidean plane. It must be connected and locally finite. It admits a planar
embedding: bonds meet only at their common spin nodes, and each complementary
face is a bounded topological disk. A face boundary may traverse a dangling
bond in both directions. No physical self-bonds or repeated bonds are allowed.

Choose an integer neighbour budget q >= 6. Every spin has at most q distinct
neighbours. At each q, seek the highest theta_c you can achieve. Different
budgets are compared separately. The primitive cell, number of node types,
degree distribution and connection pattern are free. They are not restricted
to regular lattices, triangulations, or a prescribed construction family.

Tc is the transition of the infinite periodic system, not a finite sample's
estimated transition. More precisely, fix exterior spins to +1 in increasingly
large finite regions, take their infinite-volume Gibbs limit, and let Tc be
the supremum of temperatures with positive spontaneous magnetization. The
finite equation below identifies that physical Tc by a published theorem.

The objective is construction and certified performance. A universal proof
that no network can do better is the separate companion task,
[the critical-temperature bound conjecture](../ising-critical-upper-bound/task.md).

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

`status: verified` means the network is admissible and its critical temperature
lies in the reported interval. This is a performance result for that network.
There are no performance levels. Reproducing an included example tests the
interface; it is not a new network design or a research improvement.

## Reference constructions and scientific comparison

The output compares the submitted network with a **named attainable baseline**:
the triangular lattice followed by n Apollonian face subdivisions, with
6*2^n <= q < 6*2^(n+1). The comparison uses certified intervals, not rounded
numbers. In this construction every triangular face receives a new spin
connected to its three corners. Existing bonds remain. It doubles the maximum
degree. Its critical weight transforms exactly by

    g(x) = 2x / (1+x+sqrt(1+6x-7x^2)),       x0 = 2-sqrt(3).

The baseline temperature is 1/artanh(g^n(x0)). At q=12 the first subdivision
is the Laves-Star lattice; the provided network has a certified temperature
between 5.00704969054264476969 and 5.00704969054264476970.

This baseline is not asserted to be the strongest published construction at
every budget. The 2026 paper reports other families that do better between
successive doubled degrees. A result above this baseline is therefore reported
as exactly that. A claim to improve published performance must also compare
with the strongest relevant known constructions under the same budget. The
paper's rounded table entries alone are not strict comparison certificates.
The companion task concerns a conjectured upper curve, not an attainable
reference at every q.

The comparison baseline is frozen to the published construction family above.
A construction found while preparing or solving this task is submitted as a
separate solution; it does not change this reference threshold. The task keeps
verified performance and research attribution separate.

## Resource limits

There is no fixed mathematical cap on cell size or q. The exact frontier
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
while preserving its finite graph and incidences. The universal companion
statement uses the corresponding finite combinatorial periodic embeddings.

## Known-answer trials and sources

Run `python3 trials/run_trials.py` to execute the public checker on the square,
triangular, Laves-Star and degree-24 Apollonian lattices, a larger periodic
cell, a curved-bond drawing, and a dangling-bond example. The same script runs
invalid crossing, disconnected-lift, duplicate-bond and degree-budget cases,
as well as resource-exhaustion controls. These are known-answer controls,
not new physical discoveries.

- D. Cimasoni and H. Duminil-Copin, *The critical temperature for the Ising model
  on planar doubly periodic graphs*, Electronic Journal of Probability 18,
  paper 44 (2013), Theorem 1.1, https://doi.org/10.1214/EJP.v18-2352;
  author's text: https://www.unige.ch/~cimasoni/temp.pdf.
- D. N. Joseph, C. M. Walsh and I. Boettcher, *Families of planar lattices with
  arbitrarily high Tc for the ferromagnetic Ising model*, Physical Review E 114,
  024133 (2026), https://doi.org/10.1103/y4zd-dffy;
  author version https://arxiv.org/html/2605.10017v2, especially Sections II,
  VIII, IX and Table III.
