> Report by an AI referee on an earlier internal version. File names, version numbers and codes (R1-R7, S1-S4) refer to working files that are not part of this folder. In reports on the second proof, E_C is four times larger than in the published text.

# Referee report R5 on `S1-conformal/theoremB-full.md` (Theorem B, transition at alpha = 1)

25 December 2026. Only the manuscript, the "Rules" section of SPRINT.md and the web rules were read; no other report or LEMMAS file. The spawning message contained a summary of an audit (N2) of a different file (`S2-threshold/reduction.md`); it played no role here.

## Summary
- **Recommendation: accept after minor revision.** I found no error that affects Theorem B or B'. I found one wrong displayed formula (g_1 in 2.3), one sign error (density before (11.2)), and one wrong reason (density step of Lemma 9). All three have short repairs and the results that use them survive. Several steps are correct but too short for a journal.
- The parts flagged as new hold: 1.3 (Gaussian domination), 7.5 (x <= 1), all smooth U for alpha < 1, the w_c condition, the continuation in Lemma 5, the density step in Lemma 9 (with the changed reason).
- The logical order is free of circles (Section C).
- Status words: "PROVED" below means that I followed every step and could fill in the omitted ones. It is not a formal verification.

## A. Errors, gaps, unclear points

### A1. Errors in the text (must be corrected; none changes a result)
1. **Section 2.3, formula for g_1. The displayed formula is wrong as written.** "T_t T_t' e^W with T_t = -(c/2)nabla_t^2 + beta U(phi_t) acting to the right" contains beta U(phi_t)(-(c/2)nabla_t'^2)e^W, in which nabla_t' does not act on U(phi_t). The second derivative of f contains -(c/2)nabla_t'^2 [beta U(phi_t)e^W]: varying the covariance acts on the whole integrand. Correct formula, with F = e^W, U = U(phi_t), U' = U(phi_t'):

   g_1 = z^{-1}E_0[ (c^2/4)nabla_t^2 nabla_t'^2 F - (c/2)beta nabla_t^2(U'F) - (c/2)beta nabla_t'^2(U F) + beta^2 U U' F + c^2 gamma nabla_t nabla_t' F ] - m_t m_t', where m_t = z^{-1}E_0[-(c/2)nabla_t^2 F + beta U F].

   This is what the Wick formula of 2.5 yields, so (2.4), Gam >= 0, Lemma 1 and everything later are unaffected, and still at most four derivatives of U occur.
   *Numerical proof that it matters* (`scripts/gradient.py`, `gradient2.py`; order J^2, U = -J cos phi; coefficient of J^2 in b_0 - b_1, extrapolated in the grid):

   | (beta, alpha, C) | -d s_rel/d ln beta | int(1-cos)g_1, corrected | as printed |
   |---|---|---|---|
   | (3, 0.5, 1) | 2.0819 | 2.0821 | 2.2157 |
   | (10, 1, 0.5) | 0.412 | 0.415 | 0.900 |

   The same table is an independent check of (2.2) and (2.3), hence of the absence of a contact term.
2. **Section 11.1, density before (11.2): wrong sign.** With weights e^{-E(rho)}, the density of (modified gas, marks) relative to (unchanged gas, marks) is (2/(sJ_1))^2 n_+n_- e^{**+**[E(rho')-E(rho)]}, n counted in rho'. The relative entropy is the mean logarithm, so the pair energy enters with a plus sign; that is what the next lines use. (11.2) is correct.
3. **Lemma 9, "a point has zero capacity".** That statement concerns H^{1/2} and is not what is needed. Repair: for smooth f supported in W remove a smooth cut-off of width delta around 0 and restore mean zero with a fixed bump times O(delta). The change is O(delta^{1/2}) in L^2, hence in H^{-1/2}, so the second moment of the change of phi(f) tends to 0. Replacing f by f_delta inside *polynomials* would also need higher moments; item A2.4 avoids this.

### A2. Gaps of exposition (true, but the proof must be added)
4. **Lemma 9, uniform moments of phi(f_delta).** The removed piece is not smooth at a fixed scale. Shortest repair: approximate bounded functions, not polynomials, first. Take cylinder functions F(phi(f_1),...), bounded and Lipschitz, dense in L^1(Q'); replace f_i by f_i,delta (only second moments, 1.2, are needed); then approximate the bounded function of the variables phi(f_i,delta) by polynomials in L^2(Q') using their exponential moments. This uses only 1.2 and (1.1) for smooth functions.
5. **1.3, Gaussian domination.** Say why it holds here: the "spin" is a function of y, unbounded, with a non-normalisable zero mode, whereas the textbook statement (e.g. Biskup, math-ph/0610025, Thm 5.6, opened) is set up for vector spins with an a-priori measure. One-line proof in one dimension: with nu the slice weight and G the Gaussian kernel, Z(k) = Tr prod_t (nu^{1/2}G^{1/2}V_{k_t}G^{1/2}nu^{1/2}), V_k unitary translation. By cyclicity and Hoelder's inequality for Schatten norms, |Z(k)| <= Tr (G^{1/2} nu G^{1/2})^N = Z(0). Discretise y, add delta||Phi||^2 per slice for the zero mode, and remove both at the end. State also that Jensen's inequality removes the independent Dirichlet part, and that d_yH -> 0 at infinity on the half cylinder (used in the integral for d_yH). 200 random chains: no violation (`misc.py`).
6. **Section 8, clustering.** "|T_A| <= C(y/r)^2 since A contains both signs" is not a proof: products of like charges at large distance grow. Repair: for equal heights and mutual distance >= r >> y, D_ij is comparable with |t_i-t_j|, so prod_{i<j in A}D_ij^{2e_ie_j} <= C |det(1/(t_i^+ - t_j^-))|^2 <= C(k!)^2 r^{-2k}, k = |A|/2 (Cauchy determinant). With prod D_ii = (2y)^{2k} this gives |T_A| <= C_n(y/r)^{|A|} uniformly in the size of the windows. The mixed factors D_ij/|z_i-z_j| lie between 1 and a constant. Tested on 20000 configurations.
7. **Lemma 5, open set.** Add: (a) I must have positive distance from both ends of the reflection axis; this is where |t-Rt'| >= const and hence 1-cos >= const come from; (b) the mean of X^Phi over Phi_D is a polynomial in phi(f) with smooth f, so (2.5) applies and Cov(X^Phi,Theta) = Cov(E[X^Phi|phi],Theta); (c) Y is *defined* on all polynomials by the left side of (6.3) in the limit. That is what makes it holomorphic in the z_i on the whole disc (power series convergent by (1.1)) and what justifies the continuation. The continuation is then the ordinary identity theorem in several variables.
8. **Lemma 5, linear change of the reference measure.** One sentence: q_0 o h - q_0 is a quadratic form with smooth kernel, small for small e, so the tilt is integrable by 1.3 and its derivative at e = 0 may be taken under E.
9. **7.2, realness.** b_l is real: complex conjugation exchanges x and -y, and the parity (-1)^l enters twice. Needed because Lam is used as a real functional.
10. **7.4.** Say that the convergence is for almost every set of angles, that polynomials in x are dense in L^2(m) (determinate moments), and that this identifies E[X|x_inf] with E_xX for a countable set of X at once. For Lam[p^2] >= 0, p has degree n and the averages are taken at the same rho.
11. **Lemma 13.** (a) "psi - phi is constant" is exact for the field on the line and holds up to O(y/distance) for the extension; (b) the error probabilities do not depend on j only for a law P_x that is scale invariant, which holds on the line; (c) the conclusion for fixed x is lim I_M/(M ln 2) = 1 after lam/l -> 0 and y/lam -> 0, by Fano's inequality; (d) the location is read from arg(S conj S'), or by comparison with (1-x_inf)/2, which is known.
12. **11.4.** The passage phi -> psi needs that the *law* of the smeared gas converges when that of phi does: moments of sigma are fixed by (1.2), uniformly bounded by E_gas cosh rho(Gf) <= e^{(1/2)<f,Gf>}. Say explicitly that Proposition 10 for phi gives M_line(1/alpha) for psi nu-almost surely.
13. **Lemma 4(a).** P_{N beta''} with beta'' = beta'/N gives the bound on a window of length beta''/2 >= beta/2; restrict to W before the limit. s(beta'') <= s(beta_0) gives uniformity.
14. **Lemma 11.** I(a,b;psi) >= I(a;psi)+I(b;psi) needs independence of a and b; the reflection step needs P_inf invariant under time reversal (true: K depends on |w|). Both should be said.
15. **1.2/11.5.** State that mu is a function: 1.2 excludes an atom of the spectral measure of phidot at w = 0 in the limit.

### A3. Statement and presentation
16. **What is proved.** A statement on the logarithmic average of the imaginary-time mobility and on V2 at zero temperature, for the non-compact model (no winding). The title should not suggest convergence of mu(w) or a real-time resistance.
17. **Free sharpening of (i).** If U has period 2pi/q, apply (i) to q phi (alpha' = alpha/q^2, C' = C/q^2): **(i) holds for alpha < q^2.** This also shows that J_1 > 0 in (ii) cannot be dropped, for all 1 < alpha < 4 and not only at alpha = 4 as 11.7 suggests.
18. **Signs in (ii).** Section 12 lists "alpha > 1 with coefficients of both signs" as merely not proved. HEURISTIC: it should be false on a surface of codimension one. For 1 < alpha < 4, deform a symmetric potential between a dimer centred at 0 and one centred at pi; between them the renormalised first harmonic vanishes, in general at nonzero bare J_1, and the flow does not end at phi = const. The sign hypothesis is thus probably not a technical one.
19. 2.6: "bounded by 1/x up to a constant factor" (x D_0 = 0.060, 0.145, 0.167 at x = 0.16, 1, 30; limit 1/6). The displayed "<= 1/x" is already true on these values; delete "up to a constant factor" or prove it.
20. Give references with theorem numbers for (S1)-(S4). Ginibre in the form "K increases" needs one line (add -eps^{-2}cos(eps phi(g)) terms). Kahane's inequality is stated for F of at most polynomial growth, which x^p satisfies (opened: Rhodes-Vargas, arXiv:1305.6221, Thm 2.1). von Bahr-Esseen: conditional form applied on alternate intervals (abstract and secondary quotations only). The family itself is known in physics: Gaberdiel-Recknagel, hep-th/0108238 (abstract opened), and must be cited; Friedan's earlier work is from memory. (S2): no source opened; I verified the decomposition numerically to level 9 instead.

## B. Verdict per item

| Item | Verdict | Remark |
|---|---|---|
| 1.1, 1.2 | PROVED | |
| **1.3** Gaussian domination, (1.1) | PROVED | constant depends on alpha only, not on C, U, beta; add A2.5 |
| 1.4 | PROVED | |
| 2.1, 2.2 | PROVED | derivatives and signs recomputed |
| **2.3** | formula wrong, repaired | A1.1; bound on g_1 true |
| **2.4** | PROVED | bounded Fourier coefficients exclude delta'; numerically confirmed |
| **2.5**, Lemma 1 | PROVED | consistent with the corrected g_1 |
| 3.1-3.3 | PROVED | first sum in (3.2) is indeed zero; lifts handled correctly |
| Lemma 2 | PROVED | sum over ln coth recomputed: pi N/(16A) |
| Lemma 3 | PROVED | |
| Lemma 4 | PROVED | A chosen after C_a, which concerns P_beta only |
| Lemma 5 | PROVED | add A2.7-8 |
| 7.1 | PROVED | independent test of (6.2) on 846 monomials: defect 3e-12 |
| 7.2-7.4 | PROVED | add A2.9-10 |
| **7.5** x <= 1 | PROVED | <F> computed: E\|S\|^2 = -0.020 at x = 1.05, -0.244 at x = 1.5 (rho = 0.995) |
| Lemma 6 and duality | PROVED | factor (-1)^m recomputed |
| Lemma 7 | PROVED | agrees with an independent Fock-space computation for 2, 4, 6 points to 2e-8; without phases errors of order 10 |
| Clustering, Lemma 8 | PROVED | after A2.6 |
| **Lemma 9** | PROVED | after A1.3/A2.4 |
| Proposition 10 | PROVED | |
| (11.1) / (11.2) | PROVED | sign in the density, A1.2 |
| Lemma 11, 12, 13 | PROVED | exponent -(p-1)(1-alpha p) recomputed |
| 11.3-11.6 | PROVED | |
| **Theorem B' (i), (ii)** | PROVED | maximum recomputed and checked at five alpha; strict inequality leaves room for alpha'' > 1, C'' > 0 |

## C. Circularity and constants
Order of use: 1.2, 1.3 -> Section 2 (D >= 0) -> choice of A from C_a(alpha) -> Lemma 2 (only relative entropy >= 0 and 1.2) -> Lemma 3 -> Lemma 4 -> Lemma 5, 6 -> 9 -> 10. Lemma 4 uses the upper bound of Lemma 3 at beta'' and its lower bound at N beta''; neither uses Lemma 4. C_a, A, C_1 depend on alpha only; C_2 on alpha and s(beta_0), i.e. on the junction; none on N, beta or the limit state. E_J enters only through s(beta_0), which is why every fixed E_J/E_C is allowed and no uniformity in E_J is claimed.

## D. Attempts to break the theorem
1. **alpha -> 1-.** Budget alpha ln 2 per digit against ln 2 for x < 1: the margin closes linearly and vanishes at 1, where the phase in Lemma 13 also becomes 1. Consistent with a marginal family at alpha = 1.
2. **alpha = 1/4.** exp(2 pi i sqrt(alpha)) = -1: best possible decoding. No resonance occurs for any 0 < alpha < 1. For alpha = 4, 9, ... the phase is 1, but there (ii) uses 1/sqrt(alpha). Consistent.
3. **Two minima per period, alpha < 1.** Hops of length delta < 2 pi have dimension alpha(delta/2 pi)^2 < 1, all relevant; every harmonic of U has dimension >= 1/alpha > 1. Consistent with (i). For 1 < alpha < 4 see A3.18: outside the hypotheses.
4. **J_1 = 0, U = -J cos 2 phi, 1 < alpha < 4.** Equivalent to alpha' = alpha/4 < 1: mobility 1, the opposite of (ii). So J_1 > 0 is needed; the proof uses it exactly in (11.2), whose constant 2 ln(1+2/(sJ_1)) diverges.
5. **E_J -> infinity at fixed alpha < 1.** The crossover scale diverges, s(beta_0) grows, and the logarithmic average reaches 1 only beyond that scale. Consistent, since limits are taken at fixed junction.
6. **U = 0.** alpha < 1: trivially true. alpha > 1: excluded by J_1 > 0; as J_1 -> 0 the bound (11.2) loses its constant, as it must.
7. **Cut-off, alpha -> infinity.** (sqrt(alpha)-sqrt(alpha-1))^2 ~ 1/(4 alpha): the condition becomes weak; at alpha -> 1 it tends to w_c > E_C/pi. Consistent.

## E. Theorem I am willing to sign (with A1 corrected and A2 written out)
Let alpha, C > 0, K(w) = (alpha/2pi)|w| + Cw^2, U real, 2pi-periodic, mean zero, sum k^4|U_k| < infinity; P_inf any weak limit, as beta -> infinity, of the winding-free circle measures, modulo constants; mu(w) = (alpha/2pi)|w|<|phi_w|^2>, V2(tau) = <(phi(tau)-phi(0))^2>.
- (i) If alpha < 1 (more generally alpha < q^2 when U has period 2pi/q): (1/ln R)int_{1/R}^1 mu dw/w -> 1 as R -> infinity, and V2(tau)/ln tau -> 4/alpha as tau -> infinity.
- (ii) If alpha > 1 and U = -sum J_k cos k phi, J_k >= 0, J_1 > 0, sum J_k < infinity: both limits are 0.
- Both are uniform over the limit states of a given junction.
- With K replaced by (alpha/2pi)|w|/(1+|w|/w_c) + Cw^2 and J_k >= 0: (i) for every w_c > 0; (ii) for w_c > (E_C/pi)(sqrt(alpha)-sqrt(alpha-1))^2, E_C = 1/(2C).

Not signed: pointwise convergence of mu, rates, alpha = 1, signed potentials for alpha > 1, small w_c for alpha > 1, any real-time statement.

## F. Limits of this review
Numerical tests: order J^2 only for Section 2; Fock space to level 9 for Sections 6-8; no simulation of the interacting measure. Kac-Raina, Frohlich-Simon-Spencer, Ginibre and the von Bahr-Esseen original were not opened. No search for prior proofs was made. Scripts: `scripts/{misc,fock,gradient,gradient2}.py`.
