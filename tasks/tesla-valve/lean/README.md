# Continuum proof target

`Definitions.lean` defines the geometry, actual fields, and classical steady
Navier–Stokes equations. `WeakVelocity.lean` defines genuine weak derivatives,
the no-slip H¹ test space, and the weak momentum equation.
`PrimaryDefinitions.lean` combines these in the submitted primary-branch target.
Geometry, Reynolds parameter, and rational pressure bounds are frozen into
`Instance.lean`. Submit `Candidate.solution : TeslaInstance.claim` in
`Solution.lean`.

The two pressure bounds come from one locally unique primary steady branch:
a continuous family for signed flux in [-1, 1], rooted at zero velocity and zero
pressure gradient. Continuity uses the H¹ velocity distance plus pressure-gradient
distance. At every point of the family, all sufficiently nearby actual steady
solutions at sufficiently nearby flux must have the same velocity and pressure
gradient as the family. Additive pressure constants are irrelevant. This
condition does not assert dynamical stability.

`PrimaryPoiseuille.lean` proves the complete primary claim for the empty straight
channel at Reynolds number 1/100, with forward and reverse pressure drops both 6.
The proof derives the relative-energy identity from the actual weak equations,
proves the vertical Poincare estimate, establishes uniqueness at this Reynolds
number, and proves continuity of the full branch. The final theorem is
`TeslaContinuum.straight_primary_claim`. The public checker accepted this complete
claim under a 4 GiB limit in 43.12 seconds, with all twenty local modules replayed
and only the three foundational axioms. The receipt is
[`docs/primary-poiseuille-check.json`](../docs/primary-poiseuille-check.json).

`Poiseuille.lean` also provides the separate classical endpoint control. The
older `lean/endpoint-pde-control.json` records that historical endpoint test;
it does not certify the later primary-branch model.

Accepted proof modules undergo a foundational axiom audit and sequential
`leanchecker` replay of every local module. Sequential replay avoids loading
several independent Mathlib environments at once. The only permitted axioms are
`propext`, `Classical.choice`, and `Quot.sound`; no PDE existence, energy,
Poincare, or uniqueness axiom is allowed.
