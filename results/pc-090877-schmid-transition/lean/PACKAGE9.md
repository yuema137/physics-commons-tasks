# Package 9: the model with all modes, free case, task (P)

26 December 2026. Written by Claude (AI); no human expert has checked it. It answers the recommendations of REFEREE-FIDELITY.md.
`MainStatement` and the definitions of Model.lean are unchanged (in Model.lean comments only).

## 1. The model with all modes (Schmid/PathModel.lean)

Definitions. On a probability space `P0` with independent standard Gaussians x_{k,b}:

- amplitudes sigma_k x_{k,b}, sigma_k^2 = 2/(L A(w_k)), k >= 1; independent (`amp_indep`), Gaussian with this variance (`amp_gauss`);
- path `xi t = lim_K sum_{k<=K} sigma_k (x_{k,0} cos w_k t + x_{k,1} sin w_k t)`; for every t the series converges almost surely (`xi_tendsto`), and in the mean at a rate uniform in t (`xi_norm`). Where it diverges the value is arbitrary;
- `refInf`: theta with Lebesgue measure on [0, 2 pi], times `P0`; weight exp(g int_0^L cos(theta + xi_t) dt);
- `rInf(L,k)` = (alpha/2 pi) w_k <|phi_{w_k}|^2>/L, where phi_w is the Fourier integral of the infinite path theta + xi, not an amplitude put in by hand. Almost surely the two agree (`fourier_xi`).

Theorems, for alpha, M, L > 0, g, kappa >= 0, k >= 1 (`main_theorem_path` and `task_P_path`: g > 0):

| Name | Statement |
|---|---|
| `Lat.rK_tendsto_rInf` | the literal rK(L,K,k) of Model.lean converges to rInf(L,k) as K -> infinity |
| `r_eq_rInf` | the function r of part 1 of `MainStatement` equals rInf for all L > 0, k >= 1 |
| `Lat.ZInf_pos` | the partition function of the model with all modes is positive |
| `main_theorem_path` | the Main Theorem, all four parts, with rInf in place of r |
| `task_P_path` | the ordered limits of PROBLEM.md for rInf: 0 for alpha > 1, 1 for alpha < 1 |

Proof: martingale convergence for the series, Fubini for "almost every t", dominated convergence for the interaction and for the
expectations, `PK_eq` for the link with the literal integrals. `cos_compare` was not needed.

**Not proved:** that the paths t -> xi_t are continuous (or have a continuous version), and that the law of xi is the Gaussian measure on the space
of continuous paths with covariance (1/L) sum_{w != 0} e^{iw(t-s)}/A(w). The model is a Gaussian random Fourier series; its reading as a path measure on continuous paths
remains a standard remark on paper. The reading of r as Z(iw)/R is linear response, also not a theorem.

## 2. Tests of the referee, now in the project

- Schmid/FreeCase.lean: `Free.free_PK` (P_K = 1/A), `Free.free_rK` (exact r at g = 0), `Free.fails_free` (`MainStatement` is false at g = 0, alpha > 1), `Free.weight_eq`, `Free.high_mode_K0`.
- Schmid/TaskP.lean: `task_P`.

The proofs are the referee's; I read the statements and compiled them. Only namespaces and two docstrings changed.

## 3. Documents

All corrections of section 5 of the report are made in BLUEPRINT.md, GAPS.md, PACKAGE8.md, Model.lean (comments), JunctionPins.lean and Freeze.lean (headers). Where the report asked to say that the identification of the K -> infinity limit is not formalised, the text now cites `Lat.rK_tendsto_rInf` and names what is still missing (continuity of the paths).

## 4. Checks

- `lake build Schmid`: success, 4005 jobs. All 107 modules are imported by Schmid.lean.
- `Audit.lean`: 194 of 194 theorems use only propext, Classical.choice, Quot.sound.
- No `sorry`, axiom or `native_decide`. No new `maxHeartbeats` (three older ones: Resistive, CovUpper, ChainLimit).
- MainDef.lean is unchanged (SHA-256 1a88ccd5...); Model.lean with comments removed is identical to the previous version.
- No kernel replay with `leanchecker` for the new modules.

(The number 9 is that of this work order, not of package 9 in the table of BLUEPRINT.md.)
