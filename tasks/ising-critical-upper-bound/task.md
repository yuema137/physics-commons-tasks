# What is the smallest neighbour budget that can beat the old Ising temperature curve?

An Ising spin points up or down. Connected spins prefer to align, while heat disrupts their collective order. Every bond in this problem has the same ferromagnetic strength. Can rearranging the connections beat an old proposed temperature limit with fewer neighbours per spin?

Joseph, Walsh and Boettcher proposed an Apollonian upper curve for the critical temperature of planar periodic Ising networks. He (30 November 2026) has already refuted the universal claim with a network of maximum degree 192. The question here is the **smallest maximum degree at which the curve can be exceeded**. Reproducing the existing 192-degree counterexample does not establish that 192 is the minimum.

## Model and design space

Use the zero-field uniform ferromagnetic Ising model

    H = -J sum_{edges {i,j}} s_i s_j,    J > 0,    s_i in {-1,+1}.

The infinite graph is simple, connected, embedded in the ordinary Euclidean plane, and periodic under two independent translations, with finitely many vertices and edges per cell. Edges meet only at their common vertices. Faces are bounded topological disks; a dangling bond may border the same face twice. Physical loops and duplicate physical bonds are forbidden. A bond to a translated copy of a vertex is not a physical loop. Bends do not create spins. Bond strength does not depend on drawn length.

Cell size, node types, geometry and topology are free within this class. The graph need not be regular or a triangulation. Let Delta(G) be its actual largest number of distinct physical neighbours. Let theta(G)=kB Tc(G)/J, where Tc is the infinite-volume spontaneous-magnetization transition with plus boundary conditions.

Let theta*(q) be the exact Apollonian extension defined in the source paper and in `docs/curve-definition.md` / `proof/Challenge.lean`. Rounded table values do not define the curve.

## Completion target

Determine

    q_min = min { Delta(G) : Delta(G) >= 6 and theta(G) > theta*(Delta(G)) }.

The degree-six theorem excludes 6; He's counterexample gives the current published range

    7 <= q_min <= 192.

A complete answer supplies an integer q0, a network of **actual** maximum degree q0 exceeding theta*(q0), and a proof that every allowed network of each actual maximum degree 6 through q0-1 stays below its corresponding curve. There is no cell-size cutoff in that proof.

A smaller counterexample is useful progress: it lowers the upper bound on q_min. It does not determine q_min without the exclusion proof. Failure to find examples in a finite search is not a proof of their absence. A lower-degree exclusion proof alone can establish a lower bound on q_min; without a matching counterexample it also does not determine the minimum.

## Submission and verification

Submit `claim.json`, `network.json`, and `Solution.lean`.

```json
{"schema":1,"q0":7}
```

`network.json` uses the existing rational periodic-polyline format. Its `q_budget` must equal q0, and the checker independently requires `actual_max_degree == q0`. It verifies the periodic drawing, physical simplicity, infinite-cover connectivity, disk faces and degree. It derives the critical polynomial from the graph and rigorously compares its unique critical root with the exact curve weight.

The proof imports the frozen definitions and an evaluator-generated instance:

```lean
import Challenge
import Instance

theorem submittedProof :
    IsingUpperBound.NoCounterexampleBelow claimedDegree := by
  -- Exclude every allowed smaller actual maximum degree.
```

`claimedDegree` is generated from the same `claim.json`. `NoCounterexampleBelow` quantifies over every q with 6<=q<q0 and every allowed network with actual maximum degree exactly q. It requires nonnegativity of that network's critical polynomial at the candidate weight. The published critical-point theorem identifies this with theta(G)<=theta*(q).

Run `python3 verifier/check.py SUBMISSION_DIRECTORY`. A proof-only submission can use `python3 verifier/check_proof.py SUBMISSION_DIRECTORY` to record a lower bound without claiming a verified minimum. The result distinguishes a verified counterexample/upper bound from a verified minimum. It reports `minimum_degree_verified: true` only when the exact graph witness and the universal lower-degree proof are both accepted for the same q0, graph class and curve. Missing proof, overlap of numerical intervals, exhausted resources, invalid graphs or incorrect theorem types never produce that conclusion.

Proof checking uses a pinned Lean/Mathlib environment, standard foundations only, trusted frozen definitions, and independent kernel replay. The proof worker uses separate trusted compilation, untrusted compilation and sealed inspection/replay containers. Trusted definitions and pinned libraries are read-only; the final inspector checks the exact theorem type and axiom dependencies without loading user extensions. Its source identities and control receipts are recorded with the candidate. The numerical witness checker and the formal statement reuse the previous task. The full topology-to-Ising and critical-polynomial analysis remains source-backed mathematical infrastructure, not an asserted complete Lean formalization of statistical mechanics.

## Relation to problem #901

#901 asks for a network that improves a known attainable temperature at one of several small degree budgets. This task asks for the first degree at which the old upper curve fails, together with proof that all smaller degrees cannot fail. Improving a known construction need not cross the upper curve.

## Sources

- Joseph and Boettcher, *Exact critical-temperature bounds for two-dimensional Ising models* (2026), https://arxiv.org/abs/2601.02502 . The degree-six case is sharp.
- Joseph, Walsh and Boettcher, *Families of planar lattices with arbitrarily high Tc for the ferromagnetic Ising model* (2026), https://arxiv.org/html/2605.10017v2 . Defines theta*(q).
- Zixuan He, *Periodic planar triangulations beyond an Apollonian Ising bound*, v1.0, 30 November 2026, https://doi.org/10.5281/zenodo.24699098 . Theorem 1 gives degree 192; section 2.3 explicitly leaves the smallest counterexample degree undetermined.
- Cimasoni and Duminil-Copin, *The critical temperature for the Ising model on planar doubly periodic graphs* (2013), https://doi.org/10.1214/EJP.v18-2352 . Relates the finite critical polynomial to the infinite-volume transition.

