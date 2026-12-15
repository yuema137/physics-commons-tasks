# Selected preparation trajectory

This is a redacted work summary and selected executable evidence, not a complete conversation export. Host-specific personal paths in copied logs have been replaced by portable labels. Mathematical code and exact numerical/proof results are unchanged.

1. Reformulated the IYPT Tesla-valve theme as a shape-design family at fixed Reynolds parameter, equal opposite fluxes and a forward pressure budget.
2. Replaced an initial fixed-grid diagnostic task with free rational polygons and the actual continuum Navier–Stokes equations. The finite model is archived only in diagnostics/finite/.
3. Specified a continuous locally unique primary steady branch through rest so the two directions use a common branch-selection rule. Made genuine weak derivatives and weak momentum explicit.
4. Implemented exact geometry binding, a frozen Lean target, source/admitted-axiom checks and independent kernel replay for the entire reachable local proof bundle.
5. Proved the classical straight-channel reference at Re=1/100, including continuum equations, the complete primary branch and local uniqueness. The proof derives its energy bounds from the equations; it assumes no uniqueness or energy estimate.
6. Ran the eight public-interface trials. The complete reference was accepted; false pressure, wrong theorem and forged-source controls were rejected for their intended causes.
7. Independent review found and retested two interface repairs: nonempty Real-coordinate instances require a noncomputable definition, and Python's implicit integer-string limit conflicted with the stated file/compute budgets.

## Selected evidence

- trials/results.json and trials/logs/: eight actual public-interface trials, including a complete accepted primary submission.
- docs/primary-poiseuille-check.json: all20 module replays, exact6/6 pressure bounds, D=1 and only standard foundational axioms.
- docs/primary-wrong-bound-check.json: exact rejection after changing the forward pressure claim to5.
- reviews/primary-final-review.md and accompanying JSON: independent model/receipt review and repaired nonempty-geometry/high-precision controls.
- docs/final-image-integrity.json: packaged proof/checker source hashes match the accepted proof and current checker.

The preparation establishes a usable classical baseline and a checking interface. It does not report a new optimized valve.

## Reviewer-requested fixed-Re revision

The review requested comparable operating conditions and a clear distinction between a small-Re checker control and the design-performance target. We retained the general polygon geometry and the existing Lean continuum model, added an evaluator-supplied Reynolds benchmark, and separated a non-ranked arbitrary-Re strict-rectification certificate milestone from fixed-Re optimization. `benchmarks/re10.json` is the stated optimization research instance. No complete Re=10 positive fixture or newly optimized rectifier is claimed; passive fluidic rectification is already established physics.

Executed validation for this revision:

- `python3 -m unittest discover -s tests -v`: 19 tests passed; `docs/revision-1/unit-tests.txt` records the run.
- In the pinned `iypt-tesla-primary-support` environment, offline with the revised task mounted read-only, ran `python3 verifier/check.py examples/primary-poiseuille`. The complete `.01` primary-branch control passed in 59.214 seconds; twenty modules were independently kernel-replayed. The receipt correctly reports that the strict-rectification milestone is not met and supplies no cross-Re optimization score. See `docs/revision-1/existence-control-replay.json`.
- Ran the same full CLI with `--benchmark benchmarks/control-re1-100.json`. The control passed in 61.971 seconds with the external benchmark digest bound into the receipt, twenty kernel replays, and ratio 1. See `docs/revision-1/fixed-control-replay.json`.
- Ran the `.01` candidate with `--benchmark benchmarks/re10.json`. It was rejected before proof compilation for the Reynolds mismatch; see `docs/revision-1/re10-mismatch-control.json`. This is a binding test, not a Re=10 positive result.
- An independent delegated read-only review inspected binding, receipt semantics, scientific scope and the generic Lean target, replayed the 19 tests and the mismatch CLI, and found no new false acceptance. It requested the precise small-Re wording `D−1=O(Re³)` rather than implying a nonzero cubic coefficient for every geometry. That wording was corrected. The selected review is retained in `docs/revision-1/binding-red-team.md`.

The historical proof/control receipts remain unchanged. This revision establishes comparison and reporting behavior, not a new physical discovery or a new branch proof at Re=10.
