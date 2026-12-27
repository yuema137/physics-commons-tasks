# Gaps in the paper proof (theorem-full-v3.1.md)

**No gap found so far.** What this means, and does not mean:

- Sections 1-9 were read while the blueprint was made and no step failed. Lemmas 3.2 and 3.3 and Section 7 were recomputed by hand; the kernel estimates (3.1, 4.2, 9.1) were followed in outline only; Section 10 was not checked. This is one more informal reading, not a verification.
- Machine-checked: only the statements listed as PROVED in BLUEPRINT.md. For these the paper's claims are correct in the form given in BLUEPRINT.md. For several items that form is a variant and not the sentence of the paper, e.g. Lemma 1.1 without the digamma formula, Theorem 6.3 in transposed form for moments, Theorem 8.2 as a limit of ring averages, Lemma 9.1 (a) for piecewise linear paths and 9.1 (b) for finite families; the differences are listed below.

## Points the paper should state or could simplify (none is an error)

1. **Path measure and ultraviolet limit (Section 1).** The formal target defines the model by finitely many Fourier modes and K -> infinity. The paper uses the measure on continuous paths and Riemann sums in time. That these limits agree is standard but is not written in the paper. Both parts are now proved in Lean: Riemann sums in time in `Lat.Tests.gas_limit`, and the model with all modes (a Gaussian random Fourier series weighted by exp(g int cos phi)) in `Lat.rK_tendsto_rInf` (PathModel.lean). Continuity of the paths, and with it the reading of this model as a measure on the space of continuous paths, is not formalised.
2. **Lemma 3.3 (i).** The constant 3b_0^2 can be 2b_0^2 (cases 1 and 2 merge). A_* may stay as it is.
3. **Lemmas 2.1 and 2.2** are one algebraic statement (`gas_compare`). Gaussian integrals, duplicate Gaussian copies, the operator square root, the limit rho -> infinity and the detour of 2.1(b) through D + eps' + s^2 ee^T are not needed. Changing potentials and covariance in one step is allowed.
4. **(F1) Kac determinant** is not needed: an explicit identity replaces it (`key_identity`). The prefactor in B, the two Virasoro algebras (7.1), the inner product and rotation invariance are not needed for uniqueness either.
5. **(F2) and (F3), Bernstein functions and Widder,** can be avoided by a time lattice: `fourier_antitone` gives the monotonicity from reflection positivity by an exact sum of squares. Reflection positivity of a suitable lattice action is proved (`Lat.lattice_rp`).

## Detailed check of Lemmas 3.1, 4.2 and 9.1 (package 3)

**No gap and no wrong constant found.** Two levels of evidence:

- **Lean proof:** the estimates inside Lemma 3.1 for one level (lines 104-111) with (3.3) (lines 114-118), "Smooth kernels" (line 100), the Hilbert inequality (line 71), Lemma 4.2 (lines 151-154), and the smoothness of K_f with norm -> 0 for f = theta + s xi (lines 168-170; for other diffeomorphisms f this is not proved, and the paper does not use it except through |K_f| <= eps_0).
- **By hand only:** the row equalisation and the iteration in Lemma 3.1 (line 112 and the first sentence of the proof, line 104), and Lemma 9.1 (a), (b), (c) (lines 242-255). In 9.1 I recomputed 1/A and the bound on 1/A - 1/A_inf, the transform of V and its derivative bounds, V''+V = y^-2 and the expansion at 0, f_R' and its bounds, the geometry of W_N and S_0, the images, the delta term and the energy argument for E_L. All agree with the text.

This replaces, for these lemmas, the statement "followed in outline only" above.

Remarks, none is an error:

6. **Lemma 3.1.** Third derivatives of Lam~ (line 106) are not needed: a Lipschitz bound for the first derivative is enough. The universal constant kappa_1 can be 200; the numerically needed value is below 1.
7. **Lemma 4.2.** Neutrality is used only to drop the constant log(2 pi/M).
8. **Smooth kernels.** The universal constants can be 24 (hence eps_0 = 1/48) and 20 in (3.3).
9. **Lemma 9.1 (a)** is stated for L^2 densities, while the Lean estimate is for finite families of points. A limit argument, or a repetition of the proof with integrals, is needed there.

## Check of Lemma 9.3 (package 8)

- **Lemma 9.3 (lines 260-262)** is machine-checked for lim P_K by a time lattice; (F2) and (F3) are not used. No gap found. The step P_eps -> P needs that a broad Gaussian zero mode, wrapped on the circle, becomes uniform (`wrap`); the paper only names the periodicity.
- The existence of the limit in point 1 is `Lat.tendsto_PK`.

## Charge gas of the junction (package 1)

- **Section 1, "Continuous time" (line 64)** is machine-checked in the form `Lat.Tests.gas_limit`: finite grids of times converge to the model of Model.lean, uniformly in the grid. This settles the part of point 1 on Riemann sums; the identification with the model with all modes is `Lat.rK_tendsto_rInf` (PathModel.lean, dominated convergence). No gap: the paper's reasons (continuous paths, bounded weights, Gaussian moments) suffice. The mean is uniform on a period, so the limit rho -> infinity in (1.1) is not needed.
- **Upper side of Theorem 9.5 (line 271), P <= 1/A:** correct; it follows from (1.2) alone, without Lemma 2.1 and g -> 0.

## Sections 3 to 6 (packages 4 and 5)

**No gap found.** Machine-checked: Lemma 3.1 over all levels, Lemmas 3.3 and 3.4, (3.4), Prop. 4.1, Cor. 4.3, (4.1), Theorem 5.1, Theorem 6.1 (lines 102-175). The measure P_*, Lemma 6.2 and Theorem 6.3 are treated in the section on package 6.

Remarks, none is an error:

10. **"Raised once" (Prop. 4.1, line 144 ff.)** is not essential. h_{z,A} dominates itself if z <= e^{-A/2} (`hfam_self`), so the covariance may be raised level by level. The condition is needed: numerically it fails for z e^{A/2} = 1.48.
11. **c_4** can be 170000 (numerically about 5 is enough); any universal value suffices.
12. **(5.1), line 163.** Proved in Lean with the sup norm of w - w'. The L^2 norm is used in Prop. 7.1 (density of trigonometric polynomials in the bounded densities); the L^2 form is now proved too (`avg_l2`, K = 0).
13. **Theorem 6.1** holds for two arbitrary corresponding kernels K, K' (`transport`); Theorem 5.1 is the case f = identity. Lean covers C^1 lifts with norm of K_f <= 1/48. For Moebius maps K_f = 0 is proved, and the lift is explicit (`moebius_lift`).

## Lemma 9.1 and Theorem 9.5, step 1 (items B1, B2, T2)

**No gap found.** Machine-checked, each by a route different from the paper's, so the statements are confirmed but not every intermediate estimate in the text:

- **Lemma 9.1 (a) (line 242)** for piecewise linear paths (`Lat.energy_bound`), the case used in Theorem 9.5. The general statement for u in L^2 is not proved in Lean and is not needed (settles point 9 above for this use).
- **Lemma 9.1 (b), (9.2)** for finite families of charges (`Disc.cov_upper`), which suffice in Theorem 9.4 with Riemann sums. The expansion of V at 0, the images and the delta term (lines 249-252) are not used. Lemma 9.1 (c) is not covered.
- **Theorem 9.5, step 1** (`Lat.junction_lower'`, `Lat.var_lower'`). The bridges, the limit lambda -> infinity and the reduction to w_c = infinity are not needed for this step.

## Lemma 9.2 and Theorems 9.4, 9.5 (items B3, T1, T3)

**No gap found.** Lemma 9.2 is machine-checked for finitely many points in the cell. Theorems 9.4 and 9.5 are machine-checked with Corollary 8.3 as a hypothesis (`Scale.RingFreeze d`, d = 1/alpha and d = alpha), which is now proved in Lean as well (last section). Differences from the text, none is an error in it:

- **Tests.** Finite sums of point charges replace l^{-1} rho(t/l) dt in both theorems. In 9.4 the test has mass +-1/M_* in the cells of 1/4 <= x < 3/4, in 9.5 mass +-1/J at 2J pins. So (4.1) is not needed at the end of 9.4.
- **Theorem 9.5, reduction to w_c = infinity** is not used: finite w_c costs C|v'|^2 in step 3.
- **Step 4.** The identity between C_{N'} and the chain in the coordinate f_R is exact, with diagonal 1 + log(f_R-ratio) between 1 and 1 + log(16 pi c N^2) in W_N (`chain_form`, `Dk_abs`).
- **Step 5.** The pin times are centred at the middle of the period and the far point is the pin 0.

## Sections 5 to 7, lines 165-217 (package 6)

**No gap found.** Machine-checked: existence of P_*, Lemma 6.2, Theorem 6.3 (form below), invariance under Moebius maps, Prop. 7.1, Cor. 7.2.

Remarks, none is an error:

14. **P_* (line 165).** Lean takes a weak limit of the ring measures along an ultrafilter; it exists by tightness. Uniqueness (Levy) is not proved and not needed for Section 7. phi(v) is defined for trigonometric densities only; for bounded densities Psi(v) is the limit of c_N(v). Section 8 needs phi(w) only for the images of the modes under Moebius maps; see the section on Lemma 8.1.
15. **Lemma 6.2 (lines 179-181).** Different proof: convexity of exp reduces the sum over modes to one mode, so no product over modes, no aliasing and no complex Gaussian is needed. The statement holds with the weights (1+|m|)^-3, eps_1 depending on d only.
16. **Theorem 6.3 (lines 183-200).** Vitali, entire functions, Arzela-Ascoli and second s-derivatives are not used. Lean has a uniform second-order expansion of c_N in s, passes to the limit, and then differentiates E[e^{i phi(v)}] in v under the integral. The result is (6.3) in transposed form, for all moments, i.e. for all Taylor coefficients at zero modes; this is what Prop. 7.1 uses. It is stated for v_0 >= 0; negative charges follow by complex conjugation. Not proved in Lean: Psi is entire on C^{2J}, and the rotation identity sum k v_k dPsi/dv_k = 0. Neither is used.
17. **Prop. 7.1 (lines 203-214).** Changed argument: the functional p -> E[e^{i phi_0} p] is a multiple of the constant-path functional by `ward_solution`; the power series of e^{i phi(v)} then gives E = C. The density step uses the L^2 form of (5.1), from a Schur test, and Parseval. The constant C is the same for all Q <= Q_0 (it is the limit of 5.1).
18. **Cor. 7.2 (lines 216-217).** The average over [-S,S]^m is replaced by discrete averages in one direction after another. Same idea.

## Lemma 8.1 (lines 220-221, item E1)

**No gap found.** The lemma is machine-checked (`energy_dichotomy`), for every limit state and all Q <= Q_0(d), by a shorter argument than the paper's. The paper's proof was read again and is correct as far as I can see, but its steps (harmonic extension, tiling of the disc, stationarity of e_j) are not machine-checked.

19. **Argument used.** Let T_r be the action on the modes of the Moebius map z -> (z+r)/(1+rz), E the energy, h = e^-E (0 if E is infinite), u = min(abs(phi_m), 1). (i) The joint laws are invariant under T_r. (ii) E(T_r phi) <= E(phi), Bessel's inequality. (iii) If E(phi) is finite, (T_r phi)_m -> 0 as r -> 1. So <u h> = <(u o T_r)(h o T_r)> <= <(u o T_r) h> + <h o T_r - h>; the last term is 0 by (i), the first tends to 0 by (iii). Hence u = 0 where E is finite.
20. **The substitute with the sets O_C** proposed in BLUEPRINT.md is not needed: E itself serves, no countable stable family of tests and no powers g^j are required.

## Theorem 8.2 and Corollary 8.3 (lines 223-232, items E2, E3)

**No gap found.** Corollary 8.3 is machine-checked. Theorem 8.2 is machine-checked in the form which 8.3 needs: the ring averages of abs(X(e_j))^2 at d' tend to 0 (`mode_freeze`). The literal sentence of the paper, that the state P_* at d' is a constant path, is not stated in Lean. With these the Main Theorem is proved. Differences from the text, none is an error in it:

21. **Theorem 8.2, "the new model is Ring(N,d,Q) with the additional density".** Lean starts from the ring at d, multiplies by the density, and shows by Gaussian linearisation that the result is a charge gas with the covariance lowered by rank-one terms (`tilt_step`, `tilt_all`). A weighted Bessel inequality gives that this covariance is still >= the one at d', so Lemma 2.1 applies. The exact value 2d'C_N(k) in the low modes is not needed.
22. **Factor 1/2.** The exponent used is half of the paper's, exp(-(delta/2) E_K). Then the comparison holds for all large N with one density which does not depend on N, and no convergence of the densities is needed. The limit K -> infinity is the same.
23. **Limit.** Lean proves the ring averages of abs(X(e_j))^2 at d' tend to 0 for N -> infinity; a limit state is needed at d only. If they did not tend to 0, take an ultrafilter on the rings where they are >= eps and a limit state at d along it.
24. **Corollary 8.3.** As in the paper, with r an arbitrary neutral vector with abs(r_i) <= 1/N; high modes <= 4d/J (`tail_bound`), low modes by Theorem 8.2 (`low_var`), uniform in r.
