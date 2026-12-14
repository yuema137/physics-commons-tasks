# Is there a universal temperature limit for planar Ising networks?

**Proposal status:** an author solution was found during preparation and is
planned as a separate submission. The question and checker below are independent
of that answer. The proposer does not claim this is still unanswered locally.

Imagine a two-dimensional network of spins, each pointing either up or down.
Two connected spins prefer to point the same way. Heat disrupts their alignment.
The critical temperature is the temperature at which spontaneous magnetic order
disappears in the infinite network.

Can a limit on the number of neighbours impose a sharp limit on this temperature,
even when we can redesign the whole network?

Consider the zero-field, uniform ferromagnetic Ising model

\[
H=-J\sum_{\{i,j\}\in E}s_i s_j,\qquad s_i\in\{-1,+1\},\quad J>0.
\]

Every bond has the same strength J. Distances in a drawing do not change this
strength. The network is an infinite connected simple graph embedded in the
ordinary Euclidean plane, periodic in two independent directions, with finitely
many vertices and edges per periodic cell. Edges do not cross except at shared
vertices. The complementary faces are bounded open topological disks. A bridge
may border the same face twice. A bend in a drawn edge is not an extra spin.
There are no physical self-loops or repeated bonds. A vertex in one cell may
connect to its copy in a different cell.

For an integer q>=6, each physical spin has at most q different neighbours.
There is no fixed cell-size bound in the mathematical problem. Define the
normalised critical temperature theta_c=k_B*T_c/J, where T_c is the infinite
system's zero-field spontaneous-magnetisation transition.

Joseph, Walsh and Boettcher (2026) proposed an explicit upper curve theta*(q).
**Prove that theta_c(G)<=theta*(q) for every allowed network G and every integer
q>=6, or refute the claim with one allowed network whose temperature is strictly
higher.** The claim is a conjecture, not a theorem supplied to the solver.

## The exact proposed curve

All logarithms below are natural logarithms. Set

\[
t_0=2-\sqrt3,\quad
 g(t)=\frac{2t}{1+t+\sqrt{1+6t-7t^2}},\quad
 h(t)=\frac{t(1+t)}{1-t+2t^2},\quad A=\frac2{\ln2}.
\]

An exponent in square brackets denotes repeated composition. Define

\[
\kappa_\triangle=\lim_{n\to\infty}
  \left(\frac1{g^{[n]}(t_0)}-2n+2\ln n\right),
\quad K_\triangle=A\ln6-2\ln(\ln2)-\kappa_\triangle,
\]

\[
t^*(q)=\lim_{n\to\infty}h^{[n]}
 \left(\frac1{A\ln(2^nq)-2\ln\ln(2^nq)-K_\triangle}\right),
\qquad \theta^*(q)=\frac1{\operatorname{artanh}(t^*(q))}.
\]

These are the paper's exact limits, with the exact triangular constant. The
limits exist in the parameter range above. The n=0 term in the kappa sequence
can be assigned any finite value without changing the limit; the frozen Lean
formula uses Lean's convention log(0)=0. A rounded constant such as K=1.024
or a table of three-decimal temperatures does not define the conjecture.

For q=6*2^r the curve passes through the known triangular-base Apollonian
construction: t*(q)=g^[r](t_0). At q=12 this gives

\[
\theta^*(12)=1/\operatorname{artanh}(g(2-\sqrt3))
 \approx 5.00704969054264477.
\]

A known network attains this value. At other q, a named construction may fall
below the candidate upper curve. Improving such a construction need not refute
the universal claim. The separate [construction task](../ising-network-construction/task.md)
asks for those designs; neither task requires completing the other.

## Why the question can be checked from a finite description

Periodicity lets us describe the infinite graph by one finite cell and the
integer translations of its bonds. Identify the cell boundaries to obtain a
graph on a torus. For an edge subset B having even degree at every vertex,
let w(B) be the sum of its edge translations, reduced modulo two in each
direction. Edge orientation does not matter modulo two. Define

\[
P_G(x)=\sum_{B\text{ even},\,w(B)=0}x^{|B|}
       -\sum_{B\text{ even},\,w(B)\ne0}x^{|B|}.
\]

The theorem of Cimasoni and Duminil-Copin (2013), Theorem 1.1, gives a unique
root x_c in (0,1), with P positive below the root and negative above it, and

\[
\theta_c=1/\operatorname{artanh}(x_c).
\]

Consequently the requested upper bound is exactly P_G(t*(q))>=0. The frozen
Lean statement uses this finite polynomial form. It does not assume the desired
inequality. The established connection to the infinite Ising model, and the
finite encoding of a planar periodic graph, are explained in docs/model.md.

## Submit a proof

Put `Solution.lean` in a submission directory. Import `Challenge` and provide

```lean
import Challenge

theorem submittedProof : IsingUpperBound.UniversalUpperBound := by
  -- Your proof here.
```

The frozen definition quantifies over all finite vertex counts, edge counts,
allowed periodic graphs and integers q>=6. The graph definition includes physical
simplicity, connectivity of the *infinite* periodic cover, an orientable cellular
torus embedding, and the maximum-degree condition. It allows quotient loops and
multiple quotient edges that represent distinct physical bonds.

Run in the pinned Lean environment:

```sh
python3 verifier/check_proof.py /path/to/submission
```

The checker compiles the submission, requires the exact theorem type, audits its
axioms, and replays its compiled proof terms with `leanchecker`. Only the standard
foundations `propext`, `Classical.choice` and `Quot.sound` are permitted. Local
helper `.lean` modules and imports from the pinned library are allowed. Submit
helper source files, not precompiled modules. The checker compiles them in a fresh
directory and replays all their proof terms. A proof for only one q or only one
family can be useful research, but it does not answer the universal task.

## Submit a counterexample

Put `network.json` in a submission directory. It uses the same rational periodic
polyline format as the construction task. For example:

```json
{
  "schema": 1,
  "q_budget": 12,
  "vertices": [["0", "0"]],
  "edges": [
    {"u": 0, "v": 0, "shift": [1, 0]},
    {"u": 0, "v": 0, "shift": [0, 1]}
  ],
  "precision_bits": 80,
  "curve_iterations": 4096
}
```

This example is the square lattice, which is below the upper curve. Each edge
joins vertex u to vertex v in the cell translated by `shift`. An optional `bends`
array describes intervening rational points in the coordinates of u's cell.
All vertex coordinates lie in [0,1)^2. Normalising the two periodic translations
to the coordinate axes loses no graph topologies; an invertible affine map
preserves crossings and connectivity. All bonds still have strength J.

Run:

```sh
python3 verifier/check.py /path/to/submission
```

The checker first verifies the actual periodic geometry, physical neighbours,
infinite connectivity and disk faces. It then generates P_G itself and encloses
x_c using exact rational arithmetic. It independently encloses t*(q), including
a proved bound on the infinite-iteration remainder. It accepts only if the entire
x_c interval lies strictly below the entire t*(q) interval. Touching or overlapping
intervals produce `inconclusive`. A graph certified below the proposed curve gives
`not_a_counterexample`.

`precision_bits` ranges from 32 to 1024. `curve_iterations` ranges from 1 to
200000. The input file is at most 16 MiB; rational tokens at most 2500 characters;
integer arithmetic and graph calculations have the limits recorded in task.json.
The default graph budget is five million work units, a million active frontier
states, and 120 seconds. `--work-limit` and `--seconds` can raise the total
work and elapsed-time budgets.
These bound a computation, not the number of spins per mathematical unit cell.
Insufficient resources or precision return `inconclusive`, rather than claiming
that a graph disproves or satisfies the universal theorem. Current exact
frontier parity dynamic programming is most practical when the active boundary
has moderate size. Generic degree-one/two elimination improves many large cells.

## Reproduce the checks

```sh
python3 trials/run_trials.py
python3 trials/run_trials.py --with-proofs
```

The trials include square networks below the curve, an invalid physical loop,
a genuine Lean proof that the square encoding satisfies the graph conditions,
the exact square critical polynomial from the numerical checker, and rejected
incomplete or wrong-target proofs.
The public trial suite uses established controls. The separately prepared
author solution has its own input and complete verification record.

## Sources

- D. N. Joseph, C. M. Walsh and I. Boettcher, *Families of planar lattices with
  arbitrarily high Tc for the ferromagnetic Ising model*, Phys. Rev. E **114**,
  024133 (2026), https://doi.org/10.1103/y4zd-dffy;
  author manuscript https://arxiv.org/html/2605.10017v2, especially Sections II,
  VII–IX and Appendix F. The general optimality curve is conjectured.
- D. Cimasoni and H. Duminil-Copin, *The critical temperature for the Ising model
  on planar doubly periodic graphs*, Electron. J. Probab. **18**, no.44 (2013),
  https://doi.org/10.1214/EJP.v18-2352; author PDF
  https://www.unige.ch/~cimasoni/temp.pdf, Theorem 1.1.
