# Blueprint: formal proof of the Main Theorem (Schmid transition)

Source: ../sprint/S4-solvable/theorem-full-v3.1.md (frozen; SHA-256 c39af60b...c44ab875). Lean v4.34.0-rc1, Mathlib v4.34.0-rc1.

**Status.** The Main Theorem is proved in Lean: `Schmid.main_theorem` (Statement.lean), assertion `Schmid.MainStatement` (MainDef.lean, text unchanged). No `sorry` in the project; every audited theorem uses only propext, Classical.choice, Quot.sound (`lake env lean Audit.lean`). What this certifies is the assertion as formalised in Model.lean and MainDef.lean; that these definitions describe the physical model is a matter of reading them.

Difficulty: S, M, L, XL. "Mathlib" lists what is there (+) and what is missing (-).

## 0. Answers to the main questions

| Question | Answer |
|---|---|
| Gaussian model on the circle | Not needed in the statement. The density of Section 0 is literal when only modes up to K are kept; the model is the limit K -> infinity (Model.lean). The charge gas is then an internal tool, so the statement stays faithful, provided the K -> infinity limit is identified with the Gaussian model with all modes; this is proved in PathModel.lean (`Lat.rK_tendsto_rInf`), except that continuity of the paths is not formalised. Definitions are proved non-vacuous (Sanity.lean) |
| Ginibre | Done, purely algebraic, any real test, any charge. Domination for cosine potentials is proved too (D3, `bes_dominates`) |
| Renormalisation step | Done (Sections 3 and 4). The kernel estimate (Lemma 3.1), the iteration over levels and Prop. 4.1 are proved |
| Limit state, Kolmogorov | Mathlib has no Kolmogorov extension theorem in this version, but it has Prokhorov and Levy. Done: `exists_limit`, weak limit of the ring measures along an ultrafilter (Prokhorov) |
| Vitali | Not used: moments of the limit measure, differentiation under the integral |
| Ward identities | The algebra is done. The analytic derivation is done as well, for all moments (`ward_poly`) |
| Irreducibility at c = 1 | Replaced by a proved elementary identity |
| Widder, complete Bernstein | Replaced by a proved lattice statement and M1 (proved) |

## 1. Statement layer

| Id | Formal statement | Status | Mathlib | Difficulty |
|---|---|---|---|---|
| J0 | `Model.lean`: `A, freq, Config, path, fourier, exponent, refMeasure, Z, PK, rK` | defined | + | - |
| J1 | `fourier_path`, `norm_fourier_path`: phi_w = (L/2)(a - ib) | PROVED | + | - |
| J2 | `integrable_num`, `Z_pos`: P_K is a genuine finite expectation | PROVED | + | - |
| J3 | `main_theorem` | PROVED | - | - |
| J8 | `Lat.xi`, `Lat.rInf` (PathModel.lean): the model with all modes, theta uniform, independent Gaussian amplitudes of variance 2/(L A(w_k)), path = almost surely convergent series, weight exp(g int cos phi). `Lat.rK_tendsto_rInf`: rK -> rInf; `main_theorem_path`, `task_P_path` | PROVED | - | - |
| J9 | `Free.free_PK`, `Free.free_rK`, `Free.fails_free` (FreeCase.lean): exact free case; `task_P` (TaskP.lean): the ordered limits of PROBLEM.md | PROVED | - | - |
| J4 | `charge_rep`, `Lat.Tests.gas_eq`, `Lat.Tests.gas2_eq`: exact charge representation, K modes and a finite grid of times (any cells, not only equidistant). The charge series in continuous time is not needed and was dropped | PROVED | - | - |
| J5a | `Lat.tendsto_PK`, `Lat.tendsto_rK`: the limit K -> infinity of `PK`, `rK` exists; r >= 0. Part 1 of the statement | PROVED | - | - |
| J5 | Limit = charge series in continuous time | dropped: not used by T1, T2, J7. `gas_lim`, `gas2_lim` remove the mode cut-off in the finite gas | - | - |
| J6 | `Lat.Tests.gas_limit`: for a neutral test v, gasV/gasN -> (1/L) sum_{w != 0} abs(v^(w))^2 P(w) as the mesh -> 0, uniformly in the grid; `gas` with covariance `Tests.form` = kernel of 1/A and site functions `bes`. Test spaces `ptTests`, `Tests.adjoin` (the index *); `gas_pull` changes the parametrisation | PROVED | - | - |
| J7 | `Lat.P_le` (P <= 1/A), `Lat.r_le`; `Lat.parts_one_two` = parts 1 and 2 of the statement. No comparison and no g -> 0: (1.2) gives it term by term | PROVED | - | - |

## 2. Charges and comparison (Sections 1-2)

| Id | Formal statement | Status | Difficulty |
|---|---|---|---|
| C1 | `PSD` calculus: Schur products, pull-backs, limits, exponentials, `tsum_diff` | PROVED | - |
| C2 | `gas_compare`: f >= h sitewise (`Dominates`) and B <= B' on neutral vectors imply N_{f,B}(v)N_{h,B'}(0) >= N_{f,B}(0)N_{h,B'}(v), every real test v. Contains the cosine parts of 2.1 (b) and 2.2 | PROVED | - |
| C3 | `gas_expansion`, `gas2_compare`: second moments for neutral tests | PROVED | - |
| D1 | `villain_dominates`: h^Q dominates h^{Q'} for Q' <= Q | PROVED | - |
| D2 | `dominates_of_order`: the paper's order implies domination | PROVED | - |
| D3 | `bes_dominates`: coefficients of e^{lambda cos} dominate those of e^{lambda' cos}, 0 <= lambda' <= lambda (rank one series) | PROVED | - |
| D4 | `pi_series`, `summable_pi_real` | PROVED | - |
| D5 | `Scale.cmp_eq`: noise in blocks, integrated out in the charge gas, gives the cell functions `cellF` (= `blockF` for equal sites) and the factor e^{-eps/2} | PROVED | - |
| L1 | Lemma 1.1: `hasSum_uu`, `ringC_hat_eq`, `ringC_hat_lower`, `ringC_hat_near` (constant 3), `half_lt_ringC_bound`. Digamma replaced by its series | PROVED | - |
| L2 | `Kernel.hilbert`, `hilbert_bilin`: norm <= pi, the paper's constant. No Fourier transform: cot A cot B + 1 = cot(A-B)(cot B - cot A) gives the Gram matrix; `sum_ct_sq`: sum cot^2 = (M-1)(M-2)/3 | PROVED | - |

## 3. Change of scale (Section 3)

| Id | Formal statement | Status | Difficulty |
|---|---|---|---|
| R1 | `tent_psd`, `tent_expansion`, `logT_lower`: T >= (1 - log 2) 1 for b >= 2 | PROVED | - |
| R2 | `Scale.Gam`, `Gam_nonneg`, `Gam_row`, `Gam_diag`: c_4 = 170000 | PROVED | - |
| R3 | `Kernel.abel_one`, `abel_two`, `diff_kernel`: the bounds which (3.1) gives, for Lipschitz functions, by induction on the points; no integrals | PROVED | - |
| R4 | `Kernel.far_bound` (constant 50), `Kernel.one_step_kernel` (Lemma 3.1 for one level, with K and r; universal constant 200) | PROVED | - |
| R5 | `Kernel.smooth_cell_bound` = (3.3), constant 20; `smooth_ring_bound`, constant 24; `ring_add_smooth_ge`: C_M + K_M >= C_M/2 for norm of K <= 1/48 | PROVED | - |
| R6 | `Scale.levels` = Lemma 3.1 over n levels, with K and r | PROVED | - |
| R7 | `dominates_hfam` (Lemma 3.2) | PROVED | - |
| R8 | `one_step` (Lemma 3.3 (i)), constant 2 b_0^2 e^gamma + b_0^-2 e^{A+gamma} | PROVED | - |
| R9 | `Scale.exists_block`, `Scale.level_step` = Lemma 3.3 for all 0 < d < 1 | PROVED | - |
| R10 | `Scale.rg_step`, `rg_iter` = Lemma 3.4, `fix_villain` = (3.4). The covariance is raised level by level, by `hfam_self` | PROVED | - |

## 4. Small ring, limit state (Sections 4-6)

| Id | Formal statement | Status | Difficulty |
|---|---|---|---|
| P1 | `Scale.prop_4_1` = Prop. 4.1, both inequalities. The hypothesis on dropped potentials is separate: `Scale.avg_drop` | PROVED | - |
| P2 | `Kernel.sites_to_cells` = Lemma 4.2 (neutrality is used only to drop the constant log(2 pi/M)) | PROVED | - |
| P3 | `Scale.cor_4_3` = Cor. 4.3; `Scale.chain_limit` = Cor. 4.3 with the cost bound and (4.1), error delta uniform in K, chain and test | PROVED | - |
| S1 | `Scale.limit_state` = Theorem 5.1 (a), (b), also the bound V <= Var_N + C W^2/N. (5.1): `avg_continuity`, `limit_continuity`, uniform in N, with the sup norm of w - w'; `avg_l2` with the L^2 norm (K = 0) | PROVED | - |
| S2 | P_* on the modes (e^{i phi_0}, phi_k): `exists_limit`, `state_exists`: existence as a limit of ring measures, reality, Psi(v) = E e^{i phi(v)} for trigonometric v, second moment <= d/abs(k), all moments. Uniqueness, and phi(v) for general bounded densities as an L^2 limit, are not proved; E1 needed only the densities g_* e_m, treated in EnergyLaw.lean | PROVED for trigonometric tests | general tests: S |
| G1 | `reparam_identity` = (6.1) with the diagonal term | PROVED | - |
| G2 | `moebius_chord`, `moebius_log`: K_f = 0 | PROVED | - |
| G3 | `Kernel.reparam_series`, `series_norm_le`: K_s of theta + s xi is a power series in s with finite total norm, norm of K_s <= C\|s\| | PROVED | - |
| G4 | `Scale.smooth_maps` = Theorem 6.1 for C^1 lifts with norm of K_f <= 1/48, also for variances; `smooth_maps_trig` for f = x + s xi with all hypotheses discharged; `isKf_moebius`: K_f = 0; `moebius_lift`: explicit lift; `moebius_invariance`: Psi and the variances are invariant, all bounded densities | PROVED | - |
| W1 | `lemma_6_2` = Lemma 6.2 with the weights of the paper, eps_1 depending on d only; `exp_form` for non-diagonal forms | PROVED | - |
| W2 | `ward_poly` = Theorem 6.3, transposed: the moment functional of P_* in charge v_0 >= 0 is killed by `wardR`, `wardL`, every n >= 1. Not proved: Psi entire (not used), the rotation identity (not used) | PROVED | - |
| W3 | `sR_mode`, `sL_mode`: the operators used below are the transposed (6.3); `ward_constant`: the constant path satisfies them | PROVED | - |

## 5. Constancy (Sections 7-8)

| Id | Formal statement | Status | Difficulty |
|---|---|---|---|
| U1 | `cubic_zero`, `key_identity`, `Cyc.cyclic_top`: the L_{-m} generate the Fock space from the vacuum unless 4h = j^2. Replaces (F1) | PROVED | - |
| U2 | `ward_unique`, `ward_unique_charge_one`, `ward_solution`: if d v_0^2 is not a square, a solution M of the Ward identities is M(1) times the constant-path functional | PROVED | - |
| U3 | `prop71` = Prop. 7.1, every bounded density of charge one, constant depending on d only; `charge_one`: all mixed moments; `cor72`, `constant_prob` = Cor. 7.2 | PROVED | - |
| E1 | `energy_dichotomy` = Lemma 8.1, as `EnergyDichotomy d`. `law_inv`: joint laws of finitely many modes are Moebius invariant; `bc_orth`: the matrix of a Moebius map has orthonormal rows for the Dirichlet form; `energy_contract`, `Xm_tendsto`. Neither the harmonic extension nor the sets O_C are used | PROVED | - |
| E2 | Theorem 8.2: `tilt_compare` (comparison at fixed N, any path measure), `mode_freeze` (abs(X(e_j))^2 averages at d' tend to 0, from `EnergyDichotomy d`, d' < d < 1). `exists_limit_along`: a limit state along any ultrafilter | PROVED | - |
| E3 | Cor. 8.3: `ring_freeze_of_dichotomy` (`RingFreeze d`); `main_of_dichotomy`, `main_theorem` | PROVED | - |

U1 in one line: sum_{m+n=l} (2l-3m) L_{-m} a_{-n}|0> has no cubic part, because sum over i+j+n=l of (3n-l) x_i x_j x_n is 0 for symmetric sums.

## 6. The junction (Section 9)

| Id | Formal statement | Status | Difficulty |
|---|---|---|---|
| M1 | `Lat.lattice_rp`: reflection positivity about a bond, symbol A(w^)+eps. Friction by `Lat.friction_mixture`; action to covariance by `Lat.crossM_inv_psd`; `gaussian_rp` | PROVED | - |
| M2 | `fourier_antitone`: G(i+j+1) >= 0 on a 2n-point lattice implies Fourier coefficients nonincreasing on 0..n | PROVED | - |
| M3 | `Lat.lemma_9_3`: lim P_K(w_k) nonincreasing in k >= 1 | PROVED | - |
| B1 | `Lat.energy_bound`: Lemma 9.1 (a) for piecewise linear paths, the only case used in 9.5: `EnergyBound` with Q = 2 alpha C_n, c_0 = 6Mn/L + alpha, every n >= 1. Mode by mode from the explicit Fourier coefficients and `ringC_hat_eq`; no L^2 densities, no near pairs, `far_bound` not used | PROVED | - |
| B2 | `Disc.cov_upper`: Lemma 9.1 (b) for finite families, constant uniform in L >= 4l. Route: 1/A <= (2 pi/alpha) e^{-eps w}/w + D/(1+w^2); the first kernel is -log abs(1 - z z'^*) inside the disc, Moebius covariant (`log_form_inv`), compared with the ring mode by mode (`disc_ring`, `damped_form`); second kernel `h1_form` (= E_L). V_L and the near pairs disappear. Coordinate: the paper's x shifted by 1/2 (`tm`, far point x = 0); W_N enters as sin^2(pi x) >= c_1 on the occupied cells | PROVED | - |
| B3 | Lemma 9.2, cell function: `cell_ratio`, `cell_zero`, for finitely many points in the cell (the Riemann sums of the paper), constant independent of their number | PROVED | - |
| T1 | Theorem 9.4: `Disc.superconducting`, with Cor. 8.3 as the explicit hypothesis `RingFreeze (1/alpha)` | PROVED (hypothesis discharged by E1-E3) | - |
| T2 | Theorem 9.5 step 1: `Lat.junction_lower'` (on a grid), `Lat.var_lower'` (limit), from `poisson_gauss`, `PinSys.pins_lower`, `Wind.winding_lower`, B1. No Brownian bridges: linear interpolation between the pins, on the time lattice. `var_lower'` keeps as assumption a bound b on the dual average, to be supplied by T3 | PROVED | - |
| T3 | Theorem 9.5: `Lat.resistive`, with Cor. 8.3 as the explicit hypothesis `RingFreeze alpha`. Step 3 `Lat.free_side`, step 4 `Disc.dual_small` and `Lat.dual_bound` (this gives the bound b of `var_lower'`), step 5 in `Lat.resistive` | PROVED (hypothesis discharged by E1-E3) | - |

Lemma 9.1 (c) is used only for Section 10 and is not in the target.

## 7. Dependencies

    J4 -> J5 -> J6 -> J7 -------------------------------+      (J4, J6, J7 done)
    D3, D4, D5, C2, C3 ------------> P1 --------------+ |
    L2, R3 -> R4, R5 -> R6 --------> P1               | |
    R2 -> R6;  R7, R8 -> R9 -> R10 -> P1              | |
    P1, P2 -> P3 -> S1 -> S2;  P3, G1, G3 -> G4       | |
    S1, G4, W1 -> W2;  W2, W3, U2 -> U3               | |
    G2, G4, S2 -> E1;  U3, E1, C3 -> E2 -> E3 --------+-+-> T1, T3
    M1 -> M3 (with M2) -> T1, T3;  B1, B2, B3 -> T1;  B1, T2 -> T3      (M1, M3 done; J5a done)
    T1, T3, J5, J7 -> main_theorem

## 8. Independent work packages

Each needs only the statements of the others.

1. **Junction to charges:** J4, J6, J7, D4. DONE, no `sorry`. Interface: header of Schmid/FiniteGas.lean.
2. **Cosine and noise:** D3, D5, B3.
3. **Kernel lemma:** L2, R3, R4, R5, P2, G3. DONE, no `sorry`. Statements for the other packages: Schmid/KernelInterface.lean.
4. **Scale iteration:** R2, R6, R9, R10, P1, P3, D5. DONE, no `sorry`. Statements: Schmid/ScaleInterface.lean.
5. **Limit state:** S1, S2, G4 DONE, no `sorry`.
6. **Ward analysis:** W1, W2, U3. DONE, no `sorry`. Statements: Schmid/StateInterface.lean.
7. **No fluctuation:** E1-E3. DONE, no `sorry`.
8. **Monotonicity:** M1, M3. DONE, no `sorry`; also J5a. See PACKAGE8.md.
9. **Junction, alpha > 1:** B2, B3 (DONE), T1 (DONE from `RingFreeze (1/alpha)`).
10. **Junction, alpha < 1:** B1, T2 (DONE), T3 (DONE from `RingFreeze alpha`). `main_of_freeze`: `MainStatement` follows from `RingFreeze d` for all 0 < d < 1.

### Table of all packages

Lines are lines of Lean in the files of the package. For open items the size is a guess from finished items of the same kind, not a measurement.

| Package | Content | Proved | Open | Size |
|---|---|---|---|---|
| - | Algebra: Ginibre comparison (Section 2), one-step estimates, Ward operators, uniqueness | all | - | 2800 lines |
| 1 | Junction to charge gas | all | - | 1600 lines |
| 2 | Cosine and noise potentials, cell function | D3, D5, B3 | - | in packages 4 and 9 |
| 3 | Kernel lemma | all | - | 3400 lines |
| 4 | Scale iteration, Prop. 4.1, Cor. 4.3 | all | - | 2300 lines |
| 5 | Limit state, Theorems 5.1 and 6.1, (5.1) | all | - | 2000 lines |
| 6 | P_*, Lemma 6.2, Theorem 6.3, Prop. 7.1, Cor. 7.2, Moebius lifts | all that Sections 7 and 8 use, except phi(v) for general bounded v (S2) | see S2, W2 | 4500 lines |
| 7 | Lemma 8.1, Theorem 8.2, Cor. 8.3 (`RingFreeze`) | all | - | 1750 lines |
| 8 | Reflection positivity, Lemma 9.3, ultraviolet limit | all | - | 3100 lines |
| 9 | Lemmas 9.1 (b), 9.2, Theorem 9.4 | all | - | 3200 lines |
| 10 | Lemma 9.1 (a), Theorem 9.5 | all | - | 3400 lines |
| - | Statement and definitions | definitions, sanity checks, `main_theorem` | - | 330 lines |

**What is left.** Nothing for `main_theorem`. Statements of the paper which the Lean proof does not need are marked in the tables and in GAPS.md.

## 9. Interface of package 3: how each use follows

Checked on paper, not in Lean. All statements are in `Schmid.Kernel`, file KernelInterface.lean. Positions are cell + offset, offsets in [0,1]; for sites the offset is y/b (the paper has (y+1/2)/b; only differences and the bound 1 matter).

| Use | From | Remark |
|---|---|---|
| R6 (package 4) | `one_step_kernel`, `exists_siteEquiv` | Gamma_0 = T + 200(1+min(s,s')); T >= 0 is `logT_lower`. q, r at the next level are the cell sums of q, r at sites with inner, not inner, parents |
| Prop. 4.1 (package 4) | R6, `ring_add_smooth_ge` | |
| Theorem 5.1 (package 5) | `sites_to_cells`, points kM/N', c_1 = 1/b | diagonal 1 + log(N'/M), between 1 and 1 + log b |
| Theorem 6.1 (package 5) | `sites_to_cells`, `reparam_identity`, `reparam_series`, `series_norm_le` | one direction with K = K_f, the other with K = 0 |
| Theorem 6.3 (package 6) | `reparam_series` | s-derivatives term by term |
| Lemma 9.1 (b) (package 9) | not used | proved another way, see B2 |
| Lemma 9.1 (a) (package 10) | not used | proved another way, see B1 |
| Theorem 9.5, step 4 (package 10) | `sites_to_cells` with K = 0 | only sites in W_N enter |

## 10. Interface of packages 4 and 5

- Villain function: `villain a m = exp(-a m^2)`, Q = e^{-a}; "Q <= Q_0(d)" is "a >= a_0". Each theorem gives its own a_0; take the maximum.
- A test v = w dx, abs(w) <= W, of charge v_0 is given by its cumulative function F: `IsTest F W v_0` (F is W-Lipschitz, F(x+1) = F(x) + v_0). `isTest_cumul` gets it from w. `mass N F` are the cell masses; f_* v has the function F o f^{-1}.
- c_N(v) = `ringAvg N d K a (mass N F)`, Var_N(v) = `ringVar ...`. The limits run over N = n + 1.
- For package 7 and T3: `limit_state`, `smooth_maps`. For W2: `smooth_maps_trig`, `limit_continuity`. For T1: `prop_4_1` with general blocks B. For T3, step 4: `chain_limit` or `cor_4_3` with K = 0; `chain_limit` needs a chain which is quasi-uniform on the whole circle.

## 10a. Interface of package 6

Schmid/StateInterface.lean; checked against lines 163-217 of the paper.

- omega 0 = e^{i phi(1)}, omega k = phi(e_k). The coefficient c_k of e_k is the paper's v_{-k}. `th omega` sends the dual variable of v_g to i phi(e_{-g}).
- `IsLim d a mu l Q`: Q is a limit of the laws on the rings with n + 4 sites along l. For E2 the same l must be used for d and d' (take an ultrafilter; `exists_limit` gives one l per call).
- For E1: `moebius_invariance` is invariance of Psi and Var. Invariance of the joint law of finitely many modes is `law_inv`.
- For E2: `constant_prob`, `state_second`, `lim_tendsto` (convergence of all functions of moderate growth of finitely many modes).

## 10b. Interface inside package 7

E1 is `Scale.EnergyDichotomy d` (Schmid/EnergyDef.lean, definition only): there is a_0 > 0 such that for all a >= a_0 and every `IsLim d a mu l Q`, for Q-almost every omega, omega k = 0 for all k != 0, or sum k abs(omega k)^2 over k in N diverges. E2 and E3 take it as a hypothesis for 0 < d < 1; `energy_dichotomy` discharges it in Statement.lean. The definition is frozen; a change needs a note here.

## 11. Interface of packages 6 and 7 with T1 and T3

T1 and T3 use Sections 5-8 only through Cor. 8.3, in the form `Scale.RingFreeze d` (Schmid/Freeze.lean, definitions only):

    exists a_1, forall a >= a_1, forall eps > 0, exists N_0, forall N >= N_0, forall r : ZMod N -> R,
      sum r = 0 -> (forall i, |r i| <= 1/N) -> ringVar N d 0 a r <= eps

- **Done** (`ring_freeze_of_dichotomy` with `energy_dichotomy`). The request was: prove `theorem ring_freeze (d) (0 < d) (d < 1) : Scale.RingFreeze d`. Please do not change the definition without a note here. r is the vector of cell masses of an arbitrary w with abs(w) <= 1; the proof of Cor. 8.3 uses only abs(v^_j) <= 1 and Parseval, so this form costs nothing extra. N_0 may depend on a.
- If a proof in terms of `IsTest F 1 0` and `mass N F` is more convenient: given r, take F piecewise linear with increments r_i; then `mass N F = r`.
