# Scientific review: periodic elastic complete-gap construction

Status: implementation and scientific review completed; ready for the user's
statement review. No Physics Commons proposal has been submitted.

The two initial attack directions were incorrect spectral counting and a
mismatch between finite computations and the claimed continuous geometry /
full wave-vector domain. Their executed controls and fixes are summarized
here. Earlier prototype findings are retained in AUTHOR-PROTOTYPE-REVIEW.md.

## Does acceptance establish the claimed continuous complete gap?

The current cell certificate uses exact conforming Dirichlet Rayleigh
bounds and an all-index nonconforming lower enclosure for a full-gradient
modified free-cell form. This form agrees with the physical energy on every
Bloch space. Domain inclusion therefore brackets every real Bloch vector
at once. The modified free problem is deliberately not confused with the
physical traction-free problem, and its three zero modes are retained.

The CR interpolation bound accounts for the continuous-to-discrete error.
The lower matrix is assembled rationally. The deterministic native LDL
factorization supplies only a proposal; an independently bounded one-sided
rounding error must be smaller than a rational verification shift. This
proves an upper bound on the matrix negative index, not an exact count
assumed from a numerical solver. The documented coefficient is conservative
for the actual sparse recurrence, including division substitution and the
normal/subnormal boundary. Runtime checks reject an unsupported floating
environment and unresolved arithmetic. An exact backend is also available.

Both independent read-only reviewers re-derived these statements and read
the critical implementation. Their final reviews are preserved verbatim
in ASTRA-BACKWARD-REVIEW.md and CLAUDE-BACKWARD-REVIEW.md. They found no
concrete false-acceptance defect within that inspected scope. Actual
executions below were performed by the parent agent, not attributed to
the reviewers. No claim of full-PDE Lean formalization is made.

The classic cube-inclusion control now passes the main checker for
`omega in (99/20,101/20)`, score `1/50`. It also passes the pinned offline,
read-only Linux container. The same structure scaled by two passes for
half the frequencies and the same relative width. Thus this is an executed
continuous 3-D gap control, rather than a finite band plot or a point-only
bound. It is an unoptimized classical geometry, not a new physical discovery.

## Can wrong counts, boundary conditions or geometry earn acceptance?

The following actual controls behaved as required:

- Omitting a Gamma translation or counting u and i*u as independent complex
  modes cannot pass the relevant Hermitian certificate.
- A known-spectrum nontrivial point bound succeeds; a claim beyond the exact
  frequency pi and a zero-stress replacement fail.
- The full composite input with a wrong band index fails the cell certificate.
- Nonzero Dirichlet trace, even when periodic seam values match, is rejected.
- A comparison shear outside its valid range and a nonbijective matrix order
  are rejected. Matrix counts and interpolation constants are recomputed.
- Replacing the composite with homogeneous epoxy does not pass the proposed
  gap using the same trial fields.
- A hole, a volume-preserving overlap/hole combination, incompatible opposite
  triangulations and seam field disagreement are rejected geometrically.
- A pointwise spectral interval cannot be promoted to a complete gap without
  the required full-domain margin in the original point/cover path.
- Resource exhaustion and ambiguous interval pivots are inconclusive.

Exact/native matrix tests compare rational congruence examples with known
inertia. Independent quadrature compares complex heterogeneous stiffness,
mass and complementary forms. New regressions cover missing zero diagonals
in the verification shift and an error allowance that is too small.

## Repairs and implementation choices

The original centroid-based search geometry could connect nominally separate
inclusions. Candidate generation was corrected; the final trial uses the
same exactly specified cube throughout refinement. Ordinary numerical scans
on changing material partitions are not called a mesh-convergence proof.

The first complementary anchor was sound but often unusably conservative.
Both reviewers confirmed why an overcount cannot be cured merely with more
accurate stresses. They agreed to the new all-k cell bracket. Their initial
direct-inertia / rank-penalty difference was resolved in favor of direct
inertia with a one-sided error bound; see CONSENSUS.zh.md.

The native test no longer assumes that every natural ordering yields a
conclusive interval result. It requires successful MMD agreement with exact
inertia and separately exercises uncertainty. The verification shift is
applied to every diagonal, including an implicit zero. Sparse reach checks
reject duplicate or lost updates. A symbolic work estimate avoids starting
a factorization that already exceeds the requested budget.

## Evidence and scope

VALIDATION.md links 26 passing test methods, 9 point/cover CLI controls,
6 full cell-bracket CLI controls, 3 nontrivial point-bound controls, the
host full positive replay, and the full positive/scale replays in the final
offline container. Source hashes, compiler/image pins and outputs are retained.

No false acceptance was observed in the executed scope, and neither reviewer
identified one in the inspected mathematical reduction. This does not assert
that testing exhausts all inputs. The broad physical problem remains general:
free material fractions, general rational lattice, finite polyhedral topology,
all polarizations, all real k and arbitrary band index. The cell bracket is
one sufficient proof method; it has not been made an extra physical
requirement on what counts as a band gap. No global optimality or priority
claim is attached to the reference control.
