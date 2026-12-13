# Preparation and validation log

Date: 2026-12-13. This is local task preparation, not an autonomous solution run.

The source paper was opened and its sections 4–6, Figure 9 and escapement
description inspected. The source uses a two-stage memory mechanism. Replacing
it with a torque selected from instantaneous velocity, or certifying a smooth
ODE without event-time sensitivity, would change the scientific problem.

The full mechanical accelerations were derived by eliminating the coupled
mass matrix. The positive denominator identity and energy balance were used
as independent model controls. Four controller flight modes implement the
armed-pallet history, including a return through zero before a push reaches
its outer threshold.

A rigorous proof interface was selected for the concrete seven-clock instance.
The definitions use real trajectories, complete non-Zeno flight schedules,
the original switching rules, nonvacuous nearby forward existence, and
exponential attraction in the full mechanical state. Seven injective phase
offsets and a primitive common angular period exclude relabelling, resting and
repeated-traversal shortcuts. The negative claim is checked separately from
the positive claim, so excluded middle is not an answer.

An independent helper reviewed the definitions and compiled controls showing
that the rest trajectory solves the full definition but cannot satisfy the
target; the review record is retained in the batch support directory. This
was a definition review, not the batch's final scientific red-team pass.

Executed checks:

```sh
python3 -m unittest discover -s tests -v
IYPT_MATHLIB_ROOT=<mathlib-root> python3 tools/check_environment.py
IYPT_MATHLIB_ROOT=<mathlib-root> python3 verifier/check.py examples/false-proof
IYPT_MATHLIB_ROOT=<mathlib-root> python3 verifier/check.py examples/sorry
python3 tools/simulate.py examples/in-phase/seed.json --duration 40 --output examples/in-phase/diagnostic.json
python3 tools/simulate.py examples/three-cluster/seed.json --duration 300 --output examples/three-cluster/diagnostic.json
```

The Python suite initially passed 13 tests. Independent scientific review then
found a boundary-initialization defect: the uniform attraction neighborhood
included pre-switch controller labels at an outward initial crossing, while
the positive first-flight convention required the post-switch label. The repair
introduces right-initialized admissibility and explicitly regular reference
orbits, preserving full nearby existence. Exact Lean and Python regression
controls distinguish the old and new labels at zero and at gamma. The updated
Python suite has 14 tests. The environment check successfully
compiled Definitions and Controls, reported only the three permitted
foundational axioms, and replayed the local declarations with `leanchecker`.
The actual checker rejected the theorem of True because it has the wrong
target type; it rejected an unfinished proof before compilation. Exact
verdicts are in the validation files.

The event-resolved numerical examples explore known in-phase and three-phase
types of motion. Their return residuals are floating-point diagnostics. They
were not used to claim periodic existence or stability and did not pass as
answers to the open target. No seven-cluster solution, nonexistence proof or
new research result was produced in task preparation.

The package Dockerfile uses the batch's pinned shared Lean/Mathlib base. A
container build and final scientific red-team review are separate integration
checks, recorded by the parent batch process rather than presumed here.

Breadth revision: the research target is now Metronome.NewClusterMotion.
It permits arbitrary finite population size and shared positive physical
parameters, with general periodic cluster histories and at least six clusters;
complete antiphase pairing remains excluded. Fixed-seven/common-waveform
predicates survive as model regression helpers, not as the primary question.
The initial-mode boundary defect was repaired with strict inward compatibility
for regular reference orbits and nearby initial data. Independent review found
no further concrete defect in the generic definitions. Numerical controls and
finite-time convergence remain diagnostic only.

Final broadened Docker build passed 14 Python tests and model/control Lean
compilation, axiom checking and kernel replay. Definitions SHA256:
2cf874750dea426878e1b4445e5d69d9a221268464d80c4a089328eeceda2761.
The wrong positive and wrong negative theorem fixtures were rejected against
NewClusterMotion by the actual typed wrapper, rather than a fixture-specific
shortcut. Source text/path diagnostics in saved receipts are redacted.

The first read-only runtime test exposed Lake trying to reconcile a package URL
and write into the installed Mathlib tree. Its failure is retained in
validation-runtime-before-lake-fix.json. Runtime environment discovery now uses
Lean directly and the pinned manifest's compiled package paths, without Lake
resolution; dependency preloading remains a separate preparation command.
The repaired runtime proceeds without Lake mutation. A supplemental nobody-user
run found root-only cached .olean permissions in the shared base; its receipt
is validation-runtime-nobody-permission.json. The supported Docker command uses
the image's default user. Offline/read-only verification uses that user, and no
unprivileged-runtime support is claimed.

Final supported Docker runtime passed the offline/read-only check: Definitions
and Solution compiled; Audit correctly rejected True as NewClusterMotion in
32.461 seconds. No environment or file-write failure occurred. Final image
manifest digest: 583d6be1db74edc7b64a4f44f8c09a72ac954f6549594946309332a8f52014ca.

Undergraduate-readable English and Chinese statements now explain the shared
beam, four drive states, exact same-time cluster meaning, free population and
shared parameters, full pairing exception and attraction with a free phase.
Definitions.lean is unchanged (SHA2562cf874750dea426878e1b4445e5d69d9a221268464d80c4a089328eeceda2761).
Actual trials/run.py completed all four expected outcomes: wrongtype rejection
36.849s, new-axiom rejection0.042s, placeholder rejection0.059s, and separate
known-model-control compile/axiom/kernel replay46.509s. Full research-claim
acceptance remains untested because no complete research solution is supplied.
