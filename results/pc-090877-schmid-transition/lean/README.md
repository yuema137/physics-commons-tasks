# Lean 4 formalisation of the main theorem (PC-90877)

Written by Claude Opus 5.6 (AI), 25 to 26 December 2026. The Lean kernel has checked the proof. **No human expert has checked that the definitions describe the physical model**; an AI referee has (`REFEREE-FIDELITY.md`).

## What is proved
Units: hbar = 1, L = beta, w = 2 pi k/L with k >= 1, alpha = R_Q/R, R_Q = h/4e^2, g > 0 the Josephson term, M = C/4e^2 > 0, kappa = 1/w_c >= 0 (kappa = 0 is the infinite bath cut-off).

| Lean name | File | Statement |
|---|---|---|
| `Schmid.main_theorem` | `Schmid/Statement.lean` | for all alpha, g, M > 0 and kappa >= 0: the K-mode ratio converges as K -> infinity to r(L,k), with 0 <= r <= 1 + kappa w; r -> 0 as w -> 0 if alpha > 1; r -> 1 if alpha < 1; the threshold for w does not depend on L or k |
| `Schmid.main_theorem_path` | `Schmid/PathModel.lean` | the same for the model with all modes (a random Fourier series with independent Gaussian amplitudes, weighted by exp(g int cos phi)) |
| `Schmid.task_P_path` | `Schmid/PathModel.lean` | statement (P) of PC-90877: first beta -> infinity, then w -> 0, the ratio tends to 0 for alpha > 1 and to 1 for alpha < 1 |

To judge the statement, read `Schmid/Model.lean` and `Schmid/MainDef.lean`; for the second and third rows also the definitions in `Schmid/PathModel.lean`.

## Not formalised
- That r is the impedance ratio Z(iw)/R (linear response).
- That the random paths are continuous, hence the reading of the model as a measure on continuous paths.
- The real-frequency corollary and the second proof in `../proofs/`.
- alpha = 1, rates of convergence and the dc resistance at positive temperature are not proved anywhere in this folder.

The Lean proof follows `../proofs/main-theorem.md` in outline, but several steps use a different argument. The differences are listed in `GAPS.md`.

## Check it
Lean and Mathlib v4.34.0-rc1 (fixed by `lean-toolchain` and `lake-manifest.json`).

    lake exe cache get
    lake build Schmid
    lake env lean Audit.lean

`Audit.lean` prints the axioms of 194 theorems, the three above included. Each uses only `propext`, `Classical.choice`, `Quot.sound`. There is no `sorry`, no added axiom and no `native_decide`. Last run: 27 December 2026.

## Other files
`BLUEPRINT.md`: list of the formal statements. `PACKAGE8.md`, `PACKAGE9.md`: working notes on two parts. `REFEREE-FIDELITY.md`: written before `PathModel.lean`, `FreeCase.lean` and `TaskP.lean` were added, so its remark 2.1 and its module and theorem counts are those of the earlier version. `theorem-full-v3.1.md`, named there, is the working version of `../proofs/main-theorem.md`; the referee found the same mathematics in both.

Licence: Apache-2.0 for the Lean code, CC BY 4.0 for the text.
