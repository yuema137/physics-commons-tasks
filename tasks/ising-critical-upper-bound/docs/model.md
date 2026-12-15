# Finite graph encoding and the physical statement

`proof/Challenge.lean` freezes a combinatorial encoding of the same class of
periodic Euclidean planar graphs used by the numerical route. It does not ask
solvers to prove a bound for hyperbolic tilings, arbitrary nonplanar graphs or
small numerical samples of the infinite lattice.

For n vertex orbits and m unoriented edge orbits, a `Network n m` specifies
source and target vertices, a pair of integer translations for each edge, a
cyclic rotation of the incident directed edges at every vertex, and the oriented
boundary walks of its faces. A directed edge is a pair `(edge, reverseFlag)`;
`false` follows the stored edge and `true` reverses it. The next face dart is the
predecessor of the reversed dart in the cyclic order at its target. Repeated
vertices and bridges on a face boundary are permitted.

`Admissible G q` checks:

1. No physical self-loop, and no two edge orbits describe the same physical bond
   in either orientation. Loops or multiple bonds on the quotient remain allowed.
2. The rotation preserves origins and has exactly one orbit on the darts at
   each vertex. The face lists partition the darts, follow the face permutation,
   are nonempty and have zero integer winding.
3. The Euler relation n-m+F=0. A connected orientable rotation system with this
   relation specifies a cellular torus map. Attaching one disk to each face walk
   is the standard construction of that surface; its faces are disks even when
   a boundary walk repeats a bridge.
4. Connectivity of the infinite voltage cover. For each quotient vertex,
   a path reaches a representative lift from the root. After fixing those
   representative shifts p, the residual voltages
   p(source)+shift-p(target) generate both unit translations by integer linear
   combinations. This is a finite certificate that the translation subgroup is
   all of Z²; mere connectedness inside the drawn cell does not suffice.
5. Each vertex has at most q incident darts. The physical graph is simple, so
   this counts distinct physical neighbours, including two different copies
   reached by opposite ends of a quotient loop.

The zero winding of each face says the voltage map factors through the torus
homology. Its image is all of Z² by condition 4. A surjective homomorphism from
the torus's Z² first homology to Z² is an isomorphism. The corresponding cover
is therefore the universal cover, a Euclidean plane, with bounded disk faces
and a cocompact Z² action. The graph is locally finite because the quotient is
finite. Conversely a periodic planar graph of the stated kind gives exactly
such rotation, face and voltage data. A planar periodic embedding can be drawn
with finitely many rational polygonal segments per edge orbit after a small
perturbation preserving the finite torus embedding.

The numerical verifier checks a concrete rational periodic drawing and extracts
these same rotations and faces. The Lean predicate specifies the topology
without requiring a particular choice of coordinates. Neither route fixes the
size or shape of the physical lattice.

# What is proved in the kernel

The submitted theorem, for the evaluator-bound claimed degree q0, is exactly

    ∀ q n m G, 6 ≤ q → q < q0 → Admissible G q → ExactMaxDegree G q →
      0 ≤ criticalPolynomial G (candidateWeight q).

`ExactMaxDegree` requires the degree cap at every vertex and equality at at
least one vertex. Thus the statement classifies graphs by their actual maximum
degree, without relying on an unstated monotonicity of the curve under a larger
reported budget. A paired exact network witness must have actual maximum degree
q0 and a critical temperature strictly above the curve at q0. The exclusion
theorem alone gives a lower bound; the witness alone gives an upper bound; only
the matching pair determines the minimum.

The polynomial explicitly sums the signed even edge subsets of the finite torus
graph. Its homology sign comes from the edge shifts modulo two. This is also
what the numerical verifier computes, using generic degree-one/two elimination
and frontier parity dynamic programming to combine even-subgraph contributions.

The real definitions of the curve, its triangular constant and its two limits
are present in the frozen source. There is no supplied upper-bound axiom,
arbitrary temperature function, tabulated interpolation or presumed optimum.
The two analytic limits exist by the results used in Joseph–Walsh–Boettcher,
Sections VII–VIII (v2 equations 76, 84 and 93, together with the Section II
curve definition). Lean's total `limUnder` notation agrees with the ordinary
unique real limits in this domain. This task does not separately formalise
those published convergence results.

The topological correspondence above and the theorem connecting the polynomial
root to the thermodynamic Ising critical point are mathematical reductions used
to state the task. They have not been reproved in Lean in this package. Thus a
successful Lean run proves the displayed lower-degree polynomial inequalities from its frozen
finite graph and exact real definitions. Its interpretation as a critical-
temperature bound uses the source-backed reductions described here. This is
analogous to stating a continuum observable by an established exact formula.

Cimasoni–Duminil-Copin (2013), Theorem 1.1, gives the unique root x_c in (0,1),
P(x)>0 for x<x_c and P(x)<0 for x>x_c. Since theta=1/artanh(x) decreases on
(0,1), P(t*(q))>=0 is equivalent to theta_c<=theta*(q). Squaring this polynomial
or comparing an unsigned Kac–Ward determinant would lose the needed sign;
neither checker does that.

# Numerical curve certification

The copy of `verifier/ising_curve.py` comes from the batch's shared support code.
Its interval endpoints are fractions and its rounding is outward. A derivation
of the infinite-iteration tail is in `curve-definition.md`. At degrees 6*2^r,
the exact Apollonian recurrence gives much tighter intervals. At other degrees
the general certified interval converges more slowly; overlapping bounds are
inconclusive. Exact equality with the conjectured upper curve cannot be
resolved by merely increasing finite interval precision.
