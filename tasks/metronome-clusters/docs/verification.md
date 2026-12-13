# Verification and physical correspondence

`Definitions.lean` is the checking statement, not an assumption that a numerical
flow exists. It defines positions, velocities, controller modes, complete
trajectories, periodicity, attraction and general synchronized clusters, at freely chosen shared physical parameters.

## Equations

Solving the coupled accelerations in the two published Euler–Lagrange equations
gives the denominator

    M + n*m - m*sum(cos(phi_i)^2) = M + m*sum(sin(phi_i)^2).

For positive M and m this denominator is positive. The diagnostic source instance has M=m=1, hence denominator at least one. `denominator_positive` proves positivity for
every real state; `test_original_mass_equations` substitutes the independently
computed accelerations back into both original equations. The mechanical
energy balance used as a second independent control is

    dE/dt = sum(M_i*omega_i) - c_phi*sum(omega_i^2) - c_x*v^2.

No small-angle expansion is used in the vector field.

## Hybrid solution definition

The knot sequence is strictly increasing, starts at zero and is unbounded.
This supplies a complete, non-Zeno partition of forward time. Position and
velocity are continuous on the whole half-line. Controller modes are constant
on each half-open flight; the ODE holds on every open flight. Its endpoints
obey the closed allowed angular region. Each changed controller mode obeys
the threshold and crossing-direction reset rule. Consequently an outward
crossing cannot be silently omitted: the old region would be violated just
after the guard. Extra knots with no controller change allow ordinary smooth
subdivision and resting solutions.

The exact statement allows simultaneous transversal switches. A numerical
Floquet calculation would need event-time sensitivity and a justified treatment
of split event orders. The proof checker makes no claim that ignoring these
issues is valid. `model.saltation` contains the usual one-event formula only
as a diagnostic; it is not an acceptance criterion.

## Attraction and nonvacuity

For every point on the orbit and every sufficiently nearby mode-compatible,
right-initialized mechanical state, `Attracting` requires a complete forward solution.
It also quantifies exponential convergence of every such solution to the orbit,
with its phase free. Thus the universal convergence condition cannot pass
because there are no nearby solutions. The continuous mechanical norm is
used across event-time shifts; a discontinuous controller-label distance would
be inappropriate for ordinary orbital attraction.

Initial controller states use the post-switch convention. At an active region
boundary, `RightModeAdmissible` requires velocity pointing into that region.
For example an upward zero crossing uses push-positive, not the pre-switch
wait-positive mode. The reference orbit is regular under the same convention.
Without this condition a uniform neighborhood just before a switch would
include an old-mode boundary state with no positive first flight, artificially
preventing attraction. This defect was found in independent review and repaired;
the old-mode exclusion and new-mode admission have exact Lean regression lemmas
and executable Python controls. The general `IsSolution` still admits ordinary
resting trajectories; it was not made empty to avoid the boundary case.

The full motion has primitive period T. Every pendulum crosses both drive
thresholds and remains a libration. Cluster labels are surjective, and equality
of labels is equivalent to equality of complete angle, velocity and controller
histories. At least six distinct clusters are required, and a complete
fixed-point-free antiphase pairing is excluded. The number of pendulums and
shared positive physical parameters are existentially chosen for a positive
answer; a negative answer negates that entire existential.

## Proof checking

The runtime first validates the installed Lean and Mathlib revisions. It copies
the fixed definitions and only the submitted Lean text into a fresh temporary
project. A separately generated theorem requires `Candidate.solution` to have
the selected positive or negative target type. The checker rejects unsupported
executable proof-source constructs and all transitive axioms except propext,
Classical.choice and Quot.sound. Each local module is replayed by `leanchecker`.
This replays its declarations in the trusted imported environment; it is not a
separate implementation of Lean's kernel. Mathlib is pinned trusted input.

The two claim kinds are checked separately. Asking for a proof of P or a proof
of not-P does not mean accepting the tautology P-or-not-P.

## Controls

`Controls.lean` proves positivity of the mass denominator, that a positive-push
to negative-wait reset needs the positive threshold, that the zero mechanical
state is a solution, that a constant knot sequence is rejected, and that the
resting trajectory cannot satisfy the old SevenClusters regression predicate.
The primary target is NewClusterMotion, in the parametric General namespace. The numerical tests verify
mass elimination, the energy identity, escapement memory, return-before-gamma
rules and exact preservation of the in-phase symmetry in the diagnostic code.

An accepted research proof is not included, since finding one would solve the
research target. The positive model controls exercise successful compilation,
axiom diagnostics and kernel replay; the wrong-goal and unfinished proofs
exercise rejection in the actual submission checker.

## Concrete trial answers

`trials/run.py` invokes the public checker on three supplied proof files: a
proof of the wrong proposition, a desired conclusion introduced as an axiom,
and an unfinished proof. It requires the specific expected rejection reason,
so an unavailable compiler does not count as a successful negative trial.
The separate model-control case invokes `tools/check_environment.py` and
requires successful kernel replay of genuine known model results. The runner
records these as different case kinds in `trials/results.json`. No accepted
complete research proof has been tested; the model-control result does not
establish the open existence or nonexistence claim.
