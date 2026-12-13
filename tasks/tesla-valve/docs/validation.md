# Actual validation

The full primary public checker accepted the known straight-channel submission at Re=1/100. It proves pressure drops 6/6 and ratio 1, including the entire primary branch and local uniqueness. All 17 mathematical modules plus Instance, Solution and Audit passed independent kernel replay with only the three standard foundational axioms. See `primary-poiseuille-check.json`.

The same complete proof was rejected after the claimed forward pressure was changed to 5: the compiler reported the precise 6/6 versus 5/5 claim mismatch. See `primary-wrong-bound-check.json`. The independent final review also tests a nonempty geometry against the empty-channel proof.

The final self-contained image passed all twelve unit checks and all eight public-interface trials. The complete baseline took 44.116 seconds including Docker startup; the false-pressure submission took 23.454 seconds and was rejected for the intended claim mismatch. The complete reproducible public-interface trials are recorded in `../trials/results.json`, including raw outputs and actual commands. Successful rejection of a bad input is a matched control, not a solved research submission. The accepted research submission is a known analytic baseline, not a new optimized design.

Independent review found and corrected two input-interface bugs: Real-valued nonempty geometry definitions needed `noncomputable`, and Python's default 4300-digit integer conversion limit contradicted the stated 8 MiB input budget. Regression checks and independent retests cover both fixes.

Earlier endpoint-only controls are retained as historical diagnostics; their receipts predate the final physical weak model and are not evidence of the complete current primary target. The old finite numerical model remains only under `diagnostics/finite/`.
