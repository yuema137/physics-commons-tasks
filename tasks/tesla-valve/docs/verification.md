# What the checker proves

The input frontend parses rational coordinates and triangulates each simple polygon exactly. Its triangle union is passed to Lean together with the submitted Reynolds parameter and pressure bounds. The generated `Instance.lean` imports the actual continuum model in `PrimaryDefinitions.lean`.

`Definitions.lean` states the pointwise steady equations and actual derivatives. `WeakVelocity.lean` states genuine weak derivatives and the integrated momentum equation. `PrimaryDefinitions.lean` selects a continuous, locally unique branch from signed flux −1 to 1 through rest. There is no discretization, assumed energy estimate, or uniqueness axiom in the target.

The proof checker copies only the explicitly catalogued task-owned modules into a fresh directory and compiles their reachable import dependencies in order. It compiles the submission, then checks `Candidate.solution` against the generated claim. The final theorem may depend only on propext, Classical.choice and Quot.sound. All compiled model/proof modules and the generated Instance, Solution and Audit are independently replayed by leanchecker. The receipt records their source hashes. Generated input and frozen source contents are checked before acceptance.

The known straight-channel submission proves the complete target at Re=1/100: pressure drops 6/6, ratio 1, and primary-branch continuity and local uniqueness. Its proof derives the needed energy estimates from the actual weak equations, a proved vertical Poincare inequality and elementary algebra. This baseline is the validation control; improving the ratio is the open design question.
