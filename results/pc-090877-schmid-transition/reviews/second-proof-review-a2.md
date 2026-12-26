> Report by an AI referee on an earlier internal version. File names, version numbers and codes (R1-R7, S1-S4) refer to working files that are not part of this folder. In reports on the second proof, E_C is four times larger than in the published text.

# Referee report R5, second round, on `S1-conformal/theoremB-full-v2.md`

25 December 2026. **Independence:** I did not open the R1-R4 folders. However, v2 itself contains a table of R2's points (Section 13), and an automatic background note showed me a summary of R2's report. My verdicts rest on my own derivations, but this round is not blind with respect to R2.

## Summary
- **Recommendation: accept; only editorial repairs remain.** No error found in the mathematics of v2.
- **All 20 points of my first report are in and correct** (Section A).
- **Lemma 5A, Lemma 4(a'), Theorem C and 11.4 are PROVED**, with the small additions of Section C. In particular no integer ratio, subsequence or average over beta is needed.
- PROVED means: I followed each step and could supply what is omitted. It is not a formal verification.

## A. First-round repairs
| Point | In v2 | Verdict |
|---|---|---|
| g_1 | 2.3 | correct; agrees with my formula. I reran the authors' five-site ring test: corrected formula = finite differences, old one fails |
| Sign before (11.2) | 11.1 | correct |
| Lemma 9, density | three steps | correct; only second moments and bounded Lipschitz functions used |
| Gaussian domination | 1.3 | proof correct (Schatten-Hoelder with 2N factors) |
| Clustering | Section 8 | correct; one definition missing, C2 |
| Lemma 5 (arc, conditional mean, Y, tilt) | Section 6 | correct |
| b_l real; 7.4 details | 7.2, 7.4 | correct |
| Lemmas 11, 13; time reversal; Fano | 11.2 | correct |
| Dual passage | 11.4 | correct, see B |
| No atom at w = 0; scope; references | 1.2, title, 0.4 | in |
| D_0 <= 1/(6x) | 2.6 | proof correct: it reduces to p(p+1) <= p^2+p+1/3 |
| Period 2pi/q, alpha < q^2 | 0.2 | correct: mu' = mu, V2' = q^2 V2, C' = C/q^2 |

## B. New parts

**Lemma 4(a'), circle beta'' = beta'/floor(beta'/beta): PROVED.**
- beta' = N beta'' exactly, so (3.2) applies to P_beta' without approximation; beta <= beta'' < (1+1/N)beta.
- The window beta''/2 contains W. The constant is uniform because s(beta'') <= s(beta_0) and C_1, A depend on alpha only. N = 1 is allowed.
- For beta' -> infinity, beta'' -> beta, and (a) follows at every beta >= beta_0 by semicontinuity, for every limit state.

**Lemma 5A: PROVED.** Steps checked:
1. d/dln beta E_beta X = -d_1E_eta X, and 1 = zeta_I + v' is possible with smooth v on the circle, as both sides have the same integral.
2. The v' part is minus the left side of (6.3). It involves only smooth functionals and a smooth quadratic form, hence is bounded by 1.3 uniformly in beta. No smallness is needed.
3. The zeta_I part is at most C D^{1/2}: reflection Cauchy-Schwarz, Gam >= 0, and 1-cos >= const on the support. The induction on the degree is sound: distinct balls make the contractions of Phi_D smooth and independent of beta, and the average of dH over a ball is its value at the centre.
4. (6.5) uses only int D dln b < infinity. The modulus is C(h + h^{1/2}); D^{1/2} is controlled by Cauchy-Schwarz on an interval of length h, so spikes of D are harmless.
5. Montel: F_beta is locally bounded on the polydisc by (1.1), holomorphic in the z_i and antiholomorphic in the z_j. A limit of differences vanishes on an open set, hence everywhere. The argument also covers sequences beta_k that stay bounded. Repeated coefficients (a_m^2 etc.) are included, since Taylor coefficients in separate variables are taken.
6. Consequence: b_k in [beta_k, beta_k e^h] with D(b_k) -> 0 exists since the integral over the interval tends to 0; then h -> 0. No circle: only Lemma 3 and Section 6 are used.

**Proposition 10 for circle laws: PROVED.** N = floor(beta'/4l) >= 2 for l <= R and beta' >= 8R. The scales with N < K have weight O(ln K/ln R). Absolute continuity is between S_lP and P_beta'' on the same window, so no comparison between P_beta'' and P_beta is needed.

**11.4, dual field: PROVED.**
- psi = c_0 i alpha sgn(w)(1+|w|/Omega)sigma follows from rho = K sigma, psi^ = 2 pi rho^/(iw).
- Variance proxy: (1+|w|/(Omega l))^2 times 1/(1+|w|/(Omega l)) leaves one power, as stated. The difference from f~_inf is O(1/(Omega l)) in H^{-1/2}.
- f~_inf lies in H^{-1/2} because f has mean zero, and smooth compactly supported mean-zero functions are dense there.
- The approximation error must be measured through sigma (sub-Gaussian with the free form, 1.4), as the text does; (1.1) for phi alone would not give it.

**Theorem C (11.7): PROVED.** The contradiction argument gives the supremum over beta >= 8R. Budgets hold at 8r <= 8R <= beta'. The observed part Ll <= r stays away from b and from the far side of the circle. The discrete sums have at least one point per w-interval of length (pi/4)/R; the parts w_n < 1/R and w_n > 1 contribute O(1) before division by ln R. For V2, [tau/2, 2tau] lies in [0, beta'/4].

**Unchanged parts:** verdicts of report.md stand; 2.3 and Lemma 9 are now PROVED as written.

## C. Remaining repairs (all editorial)
1. **Section 10, state space.** 𝒦 is defined with the line bound 1.2 on the spectral density; a circle law continued periodically has a discrete spectrum and is not in 𝒦. Use the larger compact set defined by (1.1) alone (it holds for the periodic continuation at every y), with one fixed metric; limits then lie in 𝒦.
2. **Clustering.** "Mutual distances >= r >= y" must mean horizontal distances |t_i-t_j| >= r. With Euclidean distance and unequal heights the upper bound on D_ij fails when r is close to y. In all applications the heights are equal.
3. **Lemma 4, last sentence of "Non-integer ratios"** is out of date. Proposition 10 uses P_beta'' itself; Lemma 5A is needed only to remove the exceptional scales. Delete or rephrase.
4. **Lemma 5A.** Say that X is centred in the reflection bound, that the balls are fixed with closures in S, that beta -> E_beta X is C^1, and that h may have both signs with both temperatures >= beta_0.
5. **11.4 on circles.** For Theorem C the multiplier acts on the frequencies 2 pi n l/beta'. Add one line: for fixed smooth f with mean zero the circle H^{-1/2} norms are Riemann sums converging to the line norms, so the same compactly supported approximation works uniformly.
6. **11.7, V2.** For alpha < 1 apply the average with R = tau/q (then beta >= 8 tau >= 8R), for alpha > 1 with R = tau; say so. Say also that the restriction to a compact set of beta_0/beta' plays no role, as beta' >= 8R -> infinity.
7. **Section 15** says Lemma 5A has no numerical test; see Section D for tests of its ingredients.
8. Section 14 (attributions and quotations) was not checked by me.

## D. Numerical tests (scripts/)
- **Identity (6.3), the basis of the v' part of 5A** (`flux.py`, `flux2.py`), with capacitance and cosine potential. Order J^0: agreement to 1e-7. Order J^2: the defect halves with each doubling of the mode cut-off M, consistent with 0:

  | (alpha, x), X | M = 40 | 80 | 160 |
  |---|---|---|---|
  | (2, 1), a_1^2 | 9.3e-5 | 4.6e-5 | 2.3e-5 |
  | (2, 1), a_2 abar_1 | 2.3e-5 | 1.1e-5 | 5.7e-6 |
  | (0.5, 3), a_1^2 | 1.0e-4 | 4.5e-5 | 2.1e-5 |
  | (0.5, 3), a_2 abar_1 | 5.9e-5 | 2.6e-5 | 1.3e-5 |

  At (2, 1) the values themselves are 1.6e-3 and 3.4e-3. At (0.5, 3) they are only about 1e-5 to 2e-5, so there the defect at M = 160 is as large as the value and only the trend is evidence.
- **Duality behind 11.4** (`dual.py`): (1.2) followed by a^psi = -i alpha a^sigma turns E_x at alpha into E_{-x} at 1/alpha. 1254 monomials to level 6, alpha = 0.4 and 1.7: largest defect 3e-11 at values up to 1e4.
- **Not tested:** the bound C D^{1/2}, the Montel step and Theorem C themselves. They involve compactness or limits in ln R that small systems cannot falsify. No simulation of the interacting measure was made.

## E. Theorem I would sign
alpha, C > 0, K(w) = (alpha/2pi)|w| + Cw^2, U real, 2pi-periodic, mean zero, sum k^4|U_k| < infinity; P_beta the winding-free circle measure; mu_beta(w) = (alpha/2pi)|w|<|phi_w|^2>, V2_beta(tau) = <(phi(tau)-phi(0))^2>. Put
- m = 1 if alpha < 1 (or alpha < q^2 when U has period 2pi/q);
- m = 0 if alpha > 1 and U = -sum J_k cos k phi with J_k >= 0, J_1 > 0 (sum J_k < infinity suffices).

Then
1. sup_{beta >= 8R} |(1/ln R) sum_{1/R <= w_n <= 1}(2pi/beta) mu_beta(w_n)/w_n - m| -> 0 as R -> infinity;
2. sup_{beta >= 8tau} |V2_beta(tau)/ln tau - 4m/alpha| -> 0 as tau -> infinity;
3. the same for every weak limit beta -> infinity, with the integral in place of the sum, uniformly over the limit states;
4. for J_k >= 0 the same with K_c = (alpha/2pi)|w|/(1+|w|/w_c) + Cw^2: for alpha < 1 with every w_c > 0; for alpha > 1 with J_1 > 0 and w_c > (E_C/pi)(sqrt(alpha)-sqrt(alpha-1))^2, E_C = 1/(2C).

Convergence is for a fixed junction, without a rate and without uniformity in alpha, U or C. Not signed: mu at a single frequency, alpha = 1, signed potentials for alpha > 1, smaller w_c for alpha > 1, real-time resistance.
