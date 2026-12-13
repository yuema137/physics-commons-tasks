# Metronome clusters: independent scientific review

Review date: 2026-12-13. Package:
`research/iypt-batch/tasks/metronome-clusters/`.

Status: **scientific review complete; no unresolved concrete defect found in
the reviewed broad definition.** One confirmed initial-condition defect was
repaired. The eight independent post-repair regression theorems compiled and
were replayed by Lean's kernel checker. The exact-target wrapper rejected a
true but irrelevant proof about the broad question. All five additional wrong
proof controls were rejected; their receipts distinguish the older instance.

## Scope and initial directions

1. Compare the actual nonlinear pendulum/beam equations and the memory-dependent
   escapement with the primary paper. Stop after independent equation and energy
   controls either establish a discrepancy or agree at the tested states.
2. Inspect the real-valued definitions of trajectories, periodicity, attraction
   and cluster identity for scientifically incorrect acceptance or exclusion;
   exercise model controls and false research proofs in the actual checker.
   Stop after reproducing and addressing any concrete defect, not after solving
   the open cluster question.

The task is proof-only. Floating-point trajectory integration is not accepted
as a periodic-orbit or stability certificate.

## Finding: outgoing pre-switch boundary data prevented attraction

Severity: **Medium**. Confidence: **Confirmed**. Status: **repaired and
independently regression checked**.

The original `Attracting` quantified over all nearby states satisfying the
closed angular flight region with the orbit's current controller mode. Its
neighborhood radius was uniform over all phases of the orbit.

Consider an upward zero crossing. Immediately before this event the controller
is `waitPositive`, whose closed region is angle <= 0. A state exactly at angle
0 with positive angular velocity is admitted by that closed region. It is
arbitrarily close to the reference orbit shortly before the crossing.

However, `IsSolution` starts its first positive-duration flight at time zero
and keeps the initial controller fixed until the next knot. This old waiting
mode requires angle <= 0 throughout the flight. Continuity of angular velocity
keeps it positive for a sufficiently short initial interval, so the angle
immediately becomes positive. No such old-mode first flight exists. The same
problem occurs at the upper push threshold with an outward velocity.

Thus the original nearby-solution existence requirement could fail for an
ordinary transverse switching orbit for an initialization artifact. This
could support a nonexistence result about a malformed attraction definition
rather than about the intended physical motion. No full research-target proof
or counterexample was produced in this review.

Reproduction: `boundary_control.py` and `boundary-obstruction.json` specify the
concrete state and the original contradiction. `BoundaryObstruction.lean`
expresses the local obstruction using the real mean value theorem. The
pre-repair source hash is
`f212d8b609a0d56bd17d5599b696591bae9394cf473b7bd21408c80b368117ae`;
the original copied definitions are retained in `lean-controls/` as the
baseline reproduction fixture.

The builder added `RightModeAdmissible` and `RightAdmissible`: at an active
initial boundary, velocity must point into the selected mode's region. Outgoing
pre-switch controllers are reset before being used as initial data. The
periodic target also requires `Regular`, so its reference controller is
right-initialized at every phase. `Attracting` now quantifies over those nearby
compatible initial data while retaining existence and convergence of their
complete solutions. The closed regions inside `IsSolution` remain unchanged.
This preserves resting solutions as model controls and does not fix the defect
by making nearby-solution existence vacuous. The revised statement explicitly
uses this nongrazing class.

## Equation and source checks

The paper's two Euler--Lagrange equations were reconstructed as a coupled
linear mass system in the beam and pendulum accelerations. An independent
Gaussian-elimination implementation, rather than the task's eliminated formula,
agreed with `model.rhs` on 90 fixed-seed states for populations 1, 3 and 7.
The largest acceleration difference was 1.43e-14. A finite-difference check of
the mechanical energy derivative agreed with supplied torque work minus
viscous dissipation, with largest absolute discrepancy 3.70e-10.

The two-stage escapement in the primary text agrees with the four remembered
modes. In particular, torque depends on the armed pallet and position; it is
not simply a function of the velocity sign. Figure 9 supplies the stated
support and damping parameters for its example; selecting seven oscillators
and a half-radian angle cap is the task instance, not an experimental result.

The first implementation required seven distinct time shifts of one primitive
angular waveform. That is a concrete subclass of phase-locked motion, not all
possible seven-cluster states with differing waveforms. The user has now
explicitly rejected those additional fixed-instance restrictions. The replacement
`NewClusterMotion` leaves every finite population and shared positive physical
parameter choice available, uses full nonlinear equations, and asks for at
least six groups. Labels are surjective and their equality is equivalent to
equality of the complete same-time angle, velocity and controller histories.
Different groups can have different waveforms and amplitudes. Thus neither
duplicate labels nor a shared-waveform ansatz inflate the group count.

The complete system has a positive primitive mechanical/controller period;
every pendulum crosses beyond both escapement thresholds and remains between
minus pi and pi. A fixed-point-free involution must pair all individual pendula
by a half-period shift to trigger the antiphase exclusion. The existence route
selects some population, shared parameters and orbit; the nonexistence route
negates this entire existential. Ruling out an arbitrarily selected parameter
instance is insufficient. No additional concrete discrepancy was found in
these quantifiers. The old seven-copy model remains only a regression fixture.

The general mass factors were checked algebraically against both original
equations. An additional 90 states with varied positive masses, stiffness,
gravity, damping and torque agreed with the original coupled mass-system
solve, maximum acceleration difference 1.99e-13. Their energy-work discrepancy
was at most 3.80e-9. These numerical controls retain the diagnostic length and
escapement-angle parameterization; they do not validate every real parameter.

The 2017 primary article *Huygens' clocks revisited* was independently checked
for the closely related mixed-mode states. It studies two pendula and uses a
continuous Van der Pol escapement approximation. It therefore does not directly
settle this at-least-six-cluster question for the four-mode switching system.
This is a scope comparison, not a proof that no publication answers the target.

## Execution evidence

Run from the repository root:

```sh
python3 research/iypt-batch/red-team/metronome-clusters/independent_checks.py
python3 research/iypt-batch/red-team/metronome-clusters/boundary_control.py
```

`independent-results.json` and `independent-checks.log` record the equation
controls. This script replays the archived original definition; use
`run_broad_controls.py` for the repaired broad definition. Independent Lean
controls test nonvacuous attraction, a positive
period, exclusion of constant angular waveforms and necessary reset direction.
Actual checker submissions include a true but irrelevant resting-periodic
theorem, excluded-middle statements under both claim kinds, an assumed target
and an unfinished proof. All five were rejected. The three well-formed wrong
theorems first compiled successfully and then failed the exact-type `Audit`
wrapper; the new-axiom and unfinished proofs were rejected at source admission.
`false-proof-controls.json` preserves the receipts. The legacy run began before
the target was broadened: its first wrapper names the old seven-copy target,
while later wrappers name the broad target. Therefore the separate final broad
excluded-middle check below tests the final proposition explicitly.

For the final broad definition, `BroadControls.lean` adds eight independently
written checks of the repaired initial-boundary predicates, exclusion of
grazing initialization, existence of nearby complete solutions, genuine group
identity, and physical-parameter quantification. Run
`python3 research/iypt-batch/red-team/metronome-clusters/run_broad_controls.py`
with the pinned Mathlib environment to reproduce compilation and kernel replay.
The reviewed broad definition SHA256 is
`2cf874750dea426878e1b4445e5d69d9a221268464d80c4a089328eeceda2761`.
The eight controls compiled successfully and `leanchecker -v Definitions
BroadControls` replayed both modules with exit status zero. The complete receipt
is `broad-controls.json`.

The actual checker compiled the true excluded-middle theorem
`NewClusterMotion ∨ ¬ NewClusterMotion`, then rejected it at the trusted exact
target wrapper. The complete receipt is `broad-false-proof.json`.
The final package Python suite passed all 14 tests; its receipt is
`final-python-tests.log`. Independent varied-parameter mechanical controls are
recorded in `varied-mechanics.json`.

After these controls, the builder changed only environment discovery to avoid
runtime Lake writes in a read-only container: the checker directly resolves
the pinned Lean toolchain and reads package paths from `lake-manifest.json`.
The exact goal, compilation, axiom audit and kernel-replay checks are unchanged.
That code change was inspected and `environment()` was called successfully;
the builder owns the final container retest. The receipts above describe the
actually executed host checks, not an independent final-container run.

## Sources

- Czolczynski, Perlikowski, Stefanski and Kapitaniak, *Clustering and
  synchronization of n Huygens' clocks*, Physica A 388 (2009), 5013–5023,
  sections 4–6 and Figure 9.
  https://doi.org/10.1016/j.physa.2009.08.033
  https://www.perlikowski.kdm.p.lodz.pl/papers/physa2009.pdf
- The pinned task definitions, actual proof checker, model code and recorded
  independent calculations in this directory.
- Willms, Kitanov and Langford (2017), *Huygens' clocks revisited*,
  section 2.1 and discussion: https://pmc.ncbi.nlm.nih.gov/articles/PMC5627120/ .

The review does not establish existence or nonexistence of the proposed
cluster motion, completeness of the published classification, or kernel
correctness independently of Lean and the pinned Mathlib dependency.
