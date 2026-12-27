# Referee report: fidelity of the Lean statement (Schmid transition)

26 December 2026. Referee: Claude Opus 5.6, an AI system; no human expert has checked this report. I did not write any of the project.
Compared: `Schmid/Model.lean`, `MainDef.lean`, `Statement.lean` with `sprint/S4-solvable/theorem-full-v3.1.md` (SHA-256 c39af60b...c44ab875, as stated in BLUEPRINT.md) and with `PROBLEM.md`. The mathematics of the public `main-theorem.md` that I compared (model, theorem, proof sections) is the same; the two files differ in status, credit and change-log text.
My Lean tests: `referee-fidelity/Check.lean` (not imported by the project; compiles; same three axioms).

## Verdict

| Item | Verdict |
|---|---|
| 1. Definitions | FAITHFUL |
| 2. Limit K -> infinity, junk values | FAITHFUL WITH REMARK (the link to the path measure is proved on paper only, in 2.1 below) |
| 3. `MainStatement` against the paper's theorem | FAITHFUL |
| 3'. Against the question (P) in PROBLEM.md | FAITHFUL WITH REMARK (full answer, given 2.1) |
| 4. Proof chain | FAITHFUL: no hole found |
| 5. GAPS.md, BLUEPRINT.md, docstrings | FAITHFUL WITH REMARK (nothing affects the theorem; a few sentences say too much, others are out of date) |

No MISMATCH.

## What is certified, in plain words

For all real alpha, g, M > 0 and kappa >= 0 the following holds. Take a circle of length L > 0 and a real periodic phase with a mean theta in [0, 2 pi] and K Fourier modes. Give it the weight exp(-(1/2L) sum_{0<|w|<=w_K} A(w)|phi_w|^2 + g int_0^L cos phi dt), A(w) = (alpha/2pi)|w|/(1+kappa|w|) + M w^2, against Lebesgue measure in theta and in the 2K real amplitudes. Let r_K(L,k) = (alpha/2pi) w <|phi_w|^2>/L at w = 2 pi k/L, k >= 1. Then r_K(L,k) converges as K -> infinity to a number r(L,k) with 0 <= r <= 1 + kappa w. If alpha > 1, for every eps > 0 there is w_0 > 0 such that r(L,k) <= eps for **all** L > 0 and k >= 1 with 2 pi k/L <= w_0. If alpha < 1, in the same sense r(L,k) >= 1 - eps. Here w_0 may depend on alpha, g, M, kappa, eps, but not on L or k. Nothing is said at alpha = 1, about rates, about real frequency, or about dc transport at positive temperature. That r is the impedance ratio Z(iw)/R is the linear-response reading of this number, not a theorem in the files. That the limit K -> infinity is the path-measure model is a short argument on paper, also not in the files.

## 1. Definitions

| Object | Check | Result |
|---|---|---|
| Units, L | hbar = 1, L = beta, w_k = 2 pi k/L | agrees |
| A(w) | (alpha/2pi)\|w\|/(1+kappa\|w\|) + M w^2, kappa = 1/w_c, kappa = 0 is w_c = infinity | agrees |
| alpha, M | From the circuit: friction (1/2)\|w\| hbar/(4e^2 R) = (1/2)\|w\| R_Q/(2 pi R), so alpha = R_Q/R. Capacitance: M = C/4e^2 = 1/(8E_C) with E_C = e^2/2C. PROBLEM.md uses E_C = (2e)^2/2C, so there M = 1/(2E_C). It is the same M | agrees; see remark (a) |
| Fourier | phi_w = int_0^L phi e^{-iwt}dt. PROBLEM.md has e^{+iwt} and a factor beta^{-1/2}; \|phi_n\|^2 there is \|phi_w\|^2/L here | agrees |
| Exponent | -(1/2L) * 2 * sum over w > 0. The factor 2 is the sum over both signs; phi is real, A is even, A(0) = 0. In the amplitudes: -(L/4) sum_k A(w_k)(a_k^2+b_k^2) (`weight_eq`) | agrees |
| Index | `freq L (i + 1)` is i+1 in the natural numbers; no wrap-around in `Fin K` (checked with coercions printed) | agrees |
| Reference measure | theta: Lebesgue on [0,2pi], not normalised, cancels in the ratio. Amplitudes: Lebesgue on R^{2K}. The change from Fourier coefficients to amplitudes has a constant Jacobian, which cancels | agrees |
| Phase | real valued, periodic in time, **no sum over windings**, mean reduced to one period because the weight is 2pi-periodic in it. This is the extended-phase model of the paper and of PROBLEM.md | agrees |
| P, r | P = <\|phi_w\|^2>/L, r = (alpha/2pi)\|w\|P | agrees |

**Free case by hand.** For g = 0 the weight of a_k, b_k is exp(-(LA/4)(a^2+b^2)), so <a^2+b^2> = 4/(LA), <|phi_w|^2> = (L^2/4)(4/(LA)) = L/A, P = 1/A and

    r = 1 / ( 1/(1+kappa w) + (2 pi M/alpha) w ),   2 pi M/alpha = RC.

This is Z/R for the resistor R with series inductance R/w_c, in parallel with C: the expected value. It is also proved in Lean from the literal `rK`, exactly, for all K >= k (`free_PK`, `free_rK`).

Remark (a), wording only: Model.lean writes M = 1/(8 E_C) without saying E_C = e^2/2C. A reader who comes from PROBLEM.md would be wrong by a factor 4 in E_C. The theorem holds for every M > 0, so nothing depends on it.

## 2. The limit K -> infinity, and junk values

**2.1 Is it the paper's model? Yes, by this argument.** The paper and PROBLEM.md define phi = theta + xi, with xi a centred Gaussian process whose modes are independent with <|xi_w|^2>/L = 1/A(w), weighted by e^V, V = g int cos phi. Realise all modes on one probability space. The K-mode integral is exactly the expectation with xi replaced by its partial sum xi^K. As sum_w 1/(M w^2) < infinity, xi^K -> xi in L^2(dP dt), so V_K -> V in L^1 and, along a subsequence of any subsequence, almost surely. Also |V_K| <= gL. The variable |phi_w|^2 with w = w_k does not depend on K >= k and is integrable. Dominated convergence gives convergence of numerator and denominator, and the denominator is >= e^{-gL}. []
The Lean files prove that the limit exists, and that finite time grids of the gas give the same limit. They do **not** define the path measure or prove the identity above. It is an elementary gap between text and formal statement, not a doubtful one. It could be closed in Lean, for instance starting from `PK_eq` and `cos_compare`.

**2.2 Junk values.**

| Case | Status |
|---|---|
| Integral not integrable, value 0 | excluded: `integrable_num`, for alpha, M, L > 0, g, kappa >= 0 and every mode 1 <= k <= K |
| Z = 0 | excluded: `Z_pos` for K >= 1. For K = 0 it is a positive integral over theta, irrelevant for the limit |
| k > K | the path has no such mode, so P_K = 0 (`high_mode_K0` for K = 0). Finitely many K, harmless for the limit |
| k = 0 | not asserted (k >= 1 everywhere) |
| L <= 0 | not asserted. r(L,k) is arbitrary there and at k = 0; parts 2-4 do not use these values |
| kappa = 0 | meaningful: denominator 1. kappa < 0 is excluded by hypothesis |
| 1 + kappa\|w\| = 0, A = 0 | impossible for kappa >= 0, w > 0 (`A_pos`) |

## 3. `MainStatement`

- *Quantifiers.* One function r; part 1 fixes it uniquely for L > 0, k >= 1. Then for all eps there is w_0, then for all L and k. This is the uniformity claimed in the paper, with k = 1 included. "sup -> 0" and "inf -> 1" are equivalent to parts 3 and 4 with part 2.
- *Not vacuous.* For every w_0 there are pairs (L,k) with w_k <= w_0. The hypotheses alpha > 1 and alpha < 1 are ordinary parameter ranges.
- *Not trivial.* At g = 0 and alpha > 1 the same statement is **false** (`fails_free`). So part 3 depends on the cosine and does not come from the normalisation or from junk values. In part 4 the lower bound 1 - eps excludes the value 0.
- *Missing, as in the paper:* alpha = 1; rates and the dependence of w_0 on the parameters; real frequency and dc limit; a compact phase (sum over windings, offset charge); <cos phi>.
- *Compared with PROBLEM.md.* (P) concerns kappa = 0, n = ceil(beta w/2pi), first beta -> infinity, then w -> 0. From `main_theorem` I derived in Lean (`task_P`): |mu_beta(w)| <= eps for alpha > 1, |mu_beta(w) - 1| <= eps for alpha < 1, for all small w and then all large beta. That is mu_+ = 0 and mu_- = 1, for every M and g, hence for every E_J/E_C. **With 2.1 this answers the Task (P) in full, in the affirmative.** Milestones 1 and 2 follow. Item (b) under "Beyond" (every finite cut-off w_c, w_c fixed first) is covered on both sides of alpha = 1. Item (a), the line alpha = 1, is not.

## 4. Proof chain

- `lake build Schmid`: success, 3996 jobs, from cache, about 10 s; the end of the output shows linter warnings only. No source file is newer than the compiled `Statement`. All 104 modules are imported by `Schmid.lean`.
- `Audit.lean`: 177 of 177 theorems, `Schmid.main_theorem` included, depend on propext, Classical.choice, Quot.sound only.
- Text search over all files: no `sorry`, `admit`, `axiom`, `native_decide`, `unsafe`, `opaque`, `implemented_by`, macro, notation, syntax, elaborator, or import of `Lean`. The options set are linter options and three `maxHeartbeats`, which do not weaken checking. The instances are ordinary (`NeZero`, `Fintype`, `DecidableEq`, `Decidable`, `SFinite`, probability measure); none enters the definitions of the statement except through standard Mathlib measures. Model.lean imports Mathlib only and MainDef.lean only Model.lean, so no project name can shadow `cos`, `exp`, the integral or `Tendsto`.
- `main_theorem` has the hypotheses alpha, g, M > 0, kappa >= 0 and no others. The conditional steps (`RingFreeze`, `EnergyDichotomy`) are discharged in `Statement.lean`.
- Mathlib is at the revision of the manifest (tag v4.34.0-rc1); the working trees of all packages are clean.
- Extra: `leanchecker` (kernel replay of the compiled files) passed for the 43 modules I ran: the alphabetical list from `Abel` to `GasTools`, and Model, MainDef, Statement, Sanity, Resistive, Superconducting, RingFreezeProof, MonotoneLimit, UVLimit, UVConv, Transfer. The other 61 were not replayed, because of run time; for them I rely on the normal build and the axiom audit. An attempt on all modules at once was stopped because of its memory use; it had reported no error.
- I did not re-derive the mathematics of the 104 files. That part rests on the Lean kernel and Mathlib.

## 5. GAPS.md and overstatements

The listed differences concern the route of the proof (other constants, finite families instead of densities, lattice instead of Widder, ultrafilter limits, no uniqueness of P_*). As `main_theorem` has no remaining hypothesis, none can weaken it. Only point 1 of GAPS.md touches the meaning of the statement; see 2.1.

**Sentences that say too much**

1. GAPS.md, "Charge gas of the junction": "This settles point 1 above." It settles that Riemann sums in time agree with the K -> infinity model. The other half of point 1, that this is the measure on continuous paths, is not formalised, although point 1 says "It must be proved in the formalisation". Suggested: "This settles the part on Riemann sums; the identification with the path measure is a paper argument (dominated convergence)."
2. BLUEPRINT.md, section 0, row "Gaussian model on the circle": "so the statement stays faithful". Suggested addition: "provided the K -> infinity limit is identified with the path measure, which is standard and not formalised".
3. Model.lean, header: "`P_K` below is that literal quantity, and the model is its limit K -> infinity". Correct as a definition. It should say that agreement with the paper's path measure is not proved in Lean.
4. GAPS.md, second bullet: "For these the paper's claims are correct as written". For several items the Lean statement is a variant and not the sentence of the paper: Lemma 9.1 (a) for piecewise linear paths, 9.1 (b) for finite families, Theorem 6.3 in transposed form for moments, Theorem 8.2 as a limit of ring averages, Lemma 1.1 without the digamma formula. The file mostly says so further down; the general sentence should say "in the form given in BLUEPRINT.md".
5. GAPS.md, last section: "Both are machine-checked" (Theorem 8.2 and Corollary 8.3). The paper's 8.2 says that the state P_* at d' is a constant path. Lean proves that the ring averages of |X(e_j)|^2 at d' tend to 0 (`mode_freeze`); point 23 there says this. Enough for 8.3, but not the literal sentence.

I found no sentence that claims alpha = 1, a rate, real frequency or dc transport. MainDef.lean excludes the first two and restricts to imaginary frequency. The Status paragraph of BLUEPRINT.md is accurate.

**Sentences that are out of date (they say too little or contradict the status)**

- BLUEPRINT.md, row J3: "`main_theorem` | **sorry**". It is proved.
- BLUEPRINT.md, section 0, row Ginibre: "Open: domination for cosine potentials (D3)". D3 is proved.
- GAPS.md, first section: the list "Not machine-checked" (marked as superseded) and point 5 "still to be proved formally". Better removed.
- PACKAGE8.md: "`main_theorem` itself is still open", "J7 ... is open", and the proposed row J5 "open".
- JunctionPins.lean header: "The only input not proved here is the energy estimate" - it is proved in PinEnergy.lean. Freeze.lean: "until package 7 proves it" - done.

## Recommendations (none is needed for the correctness of the theorem)

1. Add a Lean theorem that identifies r(L,k) with the expectation under the infinite-mode Gaussian measure weighted by exp(g int cos phi). This removes the only remark on the statement.
2. Add the free case and `task_P` to the project; both are short, and they let a reader test the normalisation and see the link to PROBLEM.md.
3. State E_C = e^2/2C in Model.lean, and correct the sentences above.
