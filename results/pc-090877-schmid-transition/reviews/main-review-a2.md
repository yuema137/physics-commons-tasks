> Report by an AI referee on an earlier internal version. File names, version numbers and codes (R1-R7, S1-S4) refer to working files that are not part of this folder. In reports on the second proof, E_C is four times larger than in the published text.

# R6, second round: theorem-full-v2.md against theorem-full.md (25 December 2026)

Files compared (SHA-256): version 1 bc03bbf3...868e6, as stated in Section 13; version 2 aca10cb1...c0713a, as in theorem-full-v2.sha256. Every hunk of the diff was read and checked by hand. Not checked: "Related work", the credits, and the literature entries.

## Summary

**All repairs from R6 (S1, S2, U1-U10) are made and correct. The Main Theorem still follows. Nothing in Sections 1-9 changed for the worse. Recommendation: accept.** Three small wording repairs remain (Section 3); none affects a proof of the Main Theorem.

## 1. The five points to look at hardest

- **9.1(c), new: correct.** Three things differ from (b), and all hold.
  - Full cells: in one cell |h| < 1 and in neighbours |h| < 2, where Lam~(h)+log|h| is smooth for M_* >= 4.
  - The other images are at time distance >= (M_*-2)tau >= 2tau for rho <= 1. The text says >= tau, which suffices.
  - Cell lengths >= tau give the trace bound for the c_0E_L term.
  - NUMERICAL (scripts/unif91c.py, alpha = 1.5, M = 0.3): the smallest admissible kappa does not grow with M_* = 4, 5, 8, 16, 64. It is about 4.1 (cell = tau) and 8.0 (cell = 2tau) at w_c = infinity, close to the expected 2 pi d (cell/tau) = 4.19 and 8.38 from the delta term. At w_c = 2 it is about 4.6 and 8.4.
- **10(b), one-ring criterion: correct, and correctly labelled as an implication with an open hypothesis.**
  - Order of constants: kappa, then K_0, then n = n_0(K_0,d), then N. kappa does not depend on b or n, so this is not circular.
  - N = [L/(b^n tau)] >= 4 gives cells in [tau,2tau].
  - Test noise: sum |v_i|_*^2 <= 4 also when both atoms share a cell, so eps <= 8kappa; the levels give 2dK_b * 2n = 4dK_bn.
  - For L < 4b^n tau, V_free <= L/(3M).
- **10(c), order of the averages: correct.** Raising the covariance while the potentials are finite cosines, then lambda -> infinity, then integrating Y_i (variance 2kappa) gives Q' = e^{-kappa}. The first use of 2.2 comes after that, on a summable function. The duality consequence for alpha < 1 has the right weight 1/|2sin(k/2)|. Withdrawing the pointwise statement is right.
- **9.5 step 1, pinning limit: correct.** The variational formula gives the order of covariances on neutral measures, which is what 2.1(b) needs at v_0 = 0. Each finite lambda lowers variances. The limit exists because the y_i have a continuous density with Gaussian decay in the increments, and the new energy decouples the cells given y. K is uniform for a in [M,2M].
- **10(d), restated: correct and, for J_p >= 0, exhaustive.** r -> 1 for alpha < p_0^2 (p_0 the greatest common divisor) needs only 9.5 after rescaling, not J_{p_0} > 0. r -> 0 for alpha > p^2 follows by dropping terms. The window in the example, 1 < alpha <= 4, is right.

## 2. Other changes

| Place | Verdict |
|---|---|
| 1, 2.1: pinning as a limit; Villain as limit with coefficients I_m Q^{m^2}/I_0 <= Q^{m^2} | correct |
| 1, 9.2: Riemann sums, K the same for every p | correct; n_0 does not depend on p |
| 2.2: b = -a; f(X) >= 0 not needed | correct |
| 3.1: T >= (1-log 2)1 by Gram matrices | correct; c_1 = 1-log 2, and the n = 1 matrix is the identity |
| 3.1, (3.3): base points 1/4 and 1/(2b) | correct |
| 3.4: linear functional of integer charge | correct |
| (4.1) and its use in 5.1, 9.5 | correct; N is fixed when M -> infinity |
| 6.2: m = 0 mod N, pairing n and -n | correct |
| 6.3: independent complex modes, cut-off J and J+n | correct; real densities are a set of uniqueness |
| 6, diagonal term; 7.1; 8.3 factor 2 | correct |
| W_N in x; 3/(4pi) < 7/16; complement of b^n/2 cells | correct |
| 9.1(b): V_2'(0) = 0, other images, derivatives of 1/f_R' | correct |
| 9.3: Stieltjes argument | correct |
| 9.5 steps 4, 5: error C_N a/l, support of v', error of v'^ | correct |
| 10(a): Abel summation, use of L >= 2t | correct |
| Dropped: last item of 10(b), pointwise item of 10(c) | right to drop |

## 3. Remaining repairs (wording only)

1. **Prop. 4.1.** "Potentials of Lemma 2.1" now includes pinned limits, for which (H)_{K_0} with K_0 = 1 can hold without summability. Add: "the cell functions F_x are site functions in the sense of Section 1 (summable)". All uses in the text satisfy this.
2. **Section 13.** "No statement of Sections 1-9 has changed, except 9.1(b) and 9.1(c)" is not exact. The wording of Lemmas 2.1 and 3.4 changed, (4.1) is a new estimate, and 9.2 gained the Riemann-sum clause. List them.
3. **Section 0, status table.** The row "changes made in version 2: the author only" can be updated. It should say that R6's check of version 2 was by hand, by a non-human referee, and that R6 did not check attribution or related work.

## 4. Theorem I sign

Unchanged from report.md, Section 6, given the textbook facts F1-F4 (F5 is no longer used). alpha = 1, rates, uniformity in the parameters, bounded phase spread for alpha > 1 and dc transport remain outside it.
