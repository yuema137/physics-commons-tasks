> Report by an AI referee on an earlier internal version. File names, version numbers and codes (R1-R7, S1-S4) refer to working files that are not part of this folder. In reports on the second proof, E_C is four times larger than in the published text.

# R6: referee report on S4-solvable/theorem-full.md (25 December 2026)

Read: theorem-full.md and the "Rules" section of SPRINT.md, nothing else under sprint/. Not checked: attribution to Canli, novelty, the textbook facts F1-F5. No formal verification. "Correct" below means that I re-derived the step by hand.

## 1. Summary

**I found no error in the proof of the Main Theorem. No lemma in Sections 1-9 needs a new idea or a changed statement.** The never-refereed parts (Section 9, 0 < d < 1/2, T >= 0, estimate (3.3), charged tests) hold.
There are two defects in Section 10, outside the Main Theorem (S1, S2), and a list of unclear points (U1-U10).
**Recommendation: accept after minor revision,** subject to an attribution and novelty check that I did not make.

## 2. Errors and gaps

**Fatal: none. Major: none.**

### Moderate (Section 10 only)
- **S1, 10(d), incomplete list of exceptions.** The two bullets leave out potentials with J_1 = 0 whose harmonics have no common divisor > 1, e.g. -J_2 cos 2phi - J_3 cos 3phi. "Not covered" does not mention them. For alpha < 1, 9.5 applies unchanged. For alpha > 4, dropping J_3 gives r -> 0. For 1 < alpha <= 4 nothing is proved.
  *Repair:* add this case to "Not covered". Alternatively prove Lemma 9.2 for it: the unit coefficient f_1 of a cell is positive (charge 3-2), so only (H)_K is missing. I did not prove that.
- **S2, 10(c) and Section 1, pinned site functions.** Section 1 requires sum (1+m^2)f_m < infinity, but lists f_m = 1 as an example. The absolute convergence in Lemma 2.2 uses sum f_m < infinity, so 2.2 cannot be applied to f_m = 1.
  *Repair:* call "pinned" a limit, allowed in Lemma 2.1 only. In 10(c) first raise the covariance by the site noise (2.1), then integrate it. The site function becomes h^{Q'} with Q' < 1, and 2.2 applies. The Main Theorem is not affected: F_m in 9.5 is summable.

### Minor and unclear (exact repairs)
- **U1, W_N (before 9.1).** It is defined by |s| <= 4N/pi. That is not a union of cells, and for R <= 8N/pi it is the whole circle; Lemma 4.2 needs a union of cells. Define W_N = {|x| <= 1/2-1/(4N)}. For n >= 1 this is a union of cells of length 1/M_*, since 4 | b. The bound |s| <= 4N/pi, hence (9.1), follows on it.
- **U2, Prop. 4.1 to its uses.** 4.1 gives Ring averages of r^{(n)}, while 5.1, 6.1 and 9.5 use v^{(N)}. Add one line: the difference is O_N(|w|/M), N is fixed, and finite-ring averages are continuous in the test. For variances use (a+b)^2 and (1.2).
- **U3, Lemma 9.1(a) in 9.5 step 1.** phi' is not in L^2 for typical paths. State the inequality for the energy forms on the Cameron-Martin space H^1 modulo constants, then invert to get covariances. Write K_a a, not K_aa. Neutrality is not needed in (a).
- **U4, 9.1(b), V_2.** Say that V_2'(0) = 0, since V = -log y - gamma + (pi/2)y + O(y^2 |log y|). Otherwise the kink of V_2(|t|) adds another delta function, which would be harmless.
- **U5, 9.1(b), finite L.** V_L is a sum over images. Say that the images other than the nearest give O((L/tau)^{-2}) and smooth terms, using dt/dy >= pi tau on the whole circle.
- **U6, 9.5.** State that L is large (L >= 2 pi l), so that N' >= 4 with a in [M,2M] exists. Say that c and C in step 5 need l >> a.
- **U7, 10(b).** The conditional statement uses 9.1(b) on the uniform circle, without f_R or W_N. That version is easier but is not stated. State it, and treat bounded L separately (V_L <= V_free <= C).
- **U8, 10(a).** For L >= 2t the partial-sum error is O(1/(w_0 t)), because sin(pi t/L) >= 2t/L. This is the only place where L >= 2t enters; say so.
- **U9, Lemma 9.3.** Say why |w|/(1+|w|/w_c) is complete Bernstein in w^2: 1/f is Stieltjes for f = lambda^{1/2}, adding 1/w_c keeps this, and the reciprocal is complete Bernstein.
- **U10, form.** Remove the dialogue with internal referees ("R4 is right", "my earlier report.md"). Update the status table. Give Section 1's Riemann-sum limit two sentences (Var continuous in the test, |weight| <= e^{gL}).

## 3. Verdict per statement

| Statement | Verdict | Point checked |
|---|---|---|
| (1.1), (1.2), Lemma 1.1, Hilbert | correct | constant 1-log(pi/2) re-derived; eigenvalues -i(N-2n) |
| 2.1 Ginibre, charged | correct | raising C lowers <cos Y> and raises <Y^2>. The order must hold on the orthogonal complement of the *extended* vector (1,...,1,v_0); this is necessary (test T2) |
| 2.2 comparison, charged | correct | T >= 0 by Cauchy-Schwarz; sign -1 for each odd factor; no neutrality used. f > h gives <cos Y>_f >= <cos Y>_h |
| 3.1, T >= 0 | correct | decrements 1, log 2, log 3/2, ..., 0 decrease, so T is a Fejer mixture; then Gamma >= Gamma_0 >= 0 |
| 3.1, r-terms | correct | q and r need not be neutral separately; only u is |
| (3.3) | correct | one step costs (C|K|/N_{j+1})(sum_i |q_i|_*)^2 over N_{j+1} cells. C is universal; the noise of level j pays for step j only |
| order of constants | not circular | kappa_1, c_4 (all |K| <= 1), then b, A_*, z_*, Q_0 from d, then K, N, n |
| 3.2, 3.3 | correct, all 0 < d < 1 | d < 1 used twice: b^{1-d} -> infinity and b^{2d-2} -> 0. d >= 1/2 is used nowhere |
| 3.4, (3.4) | correct | parameters stay admissible; z_* <= e^{-A_*/2}/6 |
| 4.1 | correct (U2) | covariance raised once, for sites and test jointly, before any h_{z,A} appears |
| 4.2, 4.3 | correct | includes diagonals log M + O(1) |
| 5.1, (5.1), P_* | correct | liminf over N' at fixed N, then limsup over N; independent of Q |
| (6.1), 6.1 | correct | both directions use the matched pair (f, K_f); in "<=" K_f cancels exactly |
| 6.2 | correct | bound uniform in N and v; needs N(v) <= N(0), true for integer v_0 |
| 6.3 Ward | correct | re-derived with signs; v_0 v_n term present; contact term has momentum n and vanishes; the derivative is taken after N -> infinity via the C^2 bound |
| 7.1, 7.2 | correct | cancellation leading to (7.1) re-derived; h = d/4 in (0,1/4) is not j^2/4 |
| 8.1, 8.2, 8.3 | correct | 8.2 needs d' < d < 1; the denominator is >= c uniformly in K |
| 9.1(a), 9.1(b) | correct (U1, U3-U5) | kappa depends on N, b, alpha, M, w_c, not on R or l |
| 9.2 | correct | K diverges as E_J -> 0, as it must |
| 9.3 | correct | Widder on an interval, then the reflection L-t |
| 9.4 | correct | mu and v lie in the same region, so (9.2) covers cross terms |
| 9.5 | correct (U1-U3, U6) | the mirror is right: increments/2pi are the charges of covariance 2 alpha C_{N'}; lowering w_c raises P; k = 1 is covered in step 5 |
| 10(a) V/log t, uniform in beta >= 2t | correct | slope (2pi/alpha)(2/pi) = 4/alpha |
| 10(b) | correct as conditional (U7) | the alpha < 1 item rests on S3-B4, which I did not see |
| 10(c) | duality correct; second item needs S2 | third item is rightly labelled "argued only" |
| 10(d) | incomplete list (S1) | |

## 4. Limiting cases

1. **alpha -> 1+.** 3.3 needs b^{1-d} >= 24 e^{d c_4}, so b(d) -> infinity and the scale l_0 diverges. No uniformity in alpha is claimed. Consistent.
2. **alpha = 1.** The first step that fails is **Lemma 3.3**. In (ii) the gain b^{1-d} becomes 1 and z does not grow. In (i), Case 3 the factor 4e^{2dc_4}b^{2d-2} no longer becomes small. Independently, 7.1 fails (h = 1/4, singular vector at level 2) and 8.2 has no room d' < d < 1. It must fail: the integer chain has r = 1/2 exactly, by r_alpha + r_{1/alpha} = 1 (re-derived).
3. **alpha = 2, solvable.** I used the known refermionised scaling form r = 1-(G/w)[psi(1/2+(G+w)/2piT)-psi(1/2+G/2piT)]. I re-derived only its order E_J^2 from the Coulomb gas. It gives r ~ w/2G uniformly in T, k = 1 included, so 9.4 is consistent (T5).
4. **Period pi (cos 2phi only).** Unit charge is absent, f_1 = 0 and 9.2 fails, so 9.4 is not claimed for 1 < alpha <= 4. In charge 2, h = d is degenerate at d = 1/4, so alpha = 4 is the transition. This agrees with 10(d) and the scaling phi -> 2phi.
5. **E_J -> 0.** K_0 ~ (2/(E_J a'))^2, so n_0 and l_0 diverge. At E_J = 0, r = 1. The limits do not commute, and the theorem claims nothing uniform in E_J.
6. **E_J -> infinity.** 9.4 stays valid. In 9.5 K = exp(4 E_J a + ...) diverges, so Q' -> 0 and l_0 -> infinity. At infinite E_J the path is pinned and r = 0. Consistent for each finite E_J.
7. **w_c -> 0.** c_0 in 9.1(b) diverges, hence so does l_0; at w_c = 0 there is no friction. The theorem excludes w_c = 0. The bound r <= 1+w/w_c is also useless there.

## 5. Numerical attempts to falsify (scripts/, NUMERICAL)

These test estimates, not the theorem.

| Test | Result |
|---|---|
| T1. 2.2 with charges 0, 1, 2; 4 sites, random C, h at the threshold; 400 cases | no violation; with h_l six times too large, 10 violations |
| T2. 2.1(b), charged; 400 cases | no violation; if the order holds only on neutral q, 205 of 277 charged cases violate it |
| T3. Counting inequality behind 3.3(i), 4 sites, 300 cases | holds; worst log ratio -1.07 |
| T4. 3.1 and (3.3), sharp constants as generalised eigenvalues, one trigonometric K | excess of C: 0.33-0.94, no growth with n. K part: largest at n = 1 (up to 5.7), decreasing with n |
| T5. alpha = 2 formula, k = 1..2000 | sup of r times 2G/w is 0.9995 at w/G = 0.001 |
| T6. Singular vectors at levels 1-8 | none for v_0 = 1, d = .05, .3, .5, .97. At levels 2 and 6 for v_0 = 1, d = 1 and for v_0 = 2, d = 1/4 |
| T7. (9.2) at finite w_c, N = 4, 6, n = 1, 2, R = 4 to 2000, six points per cell | smallest admissible kappa 155 to 248; saturates in R, slow growth in n |
| T8. Monte Carlo of Ring(N,d,Q = .25,0), N = 4 to 64 | see below |

T8, <|X_1|^2>/N^2 divided by its free value:

| d | N = 4 | 16 | 64 |
|---|---|---|---|
| 0.3 | 0.858 | 0.468 | 0.168 |
| 0.5 | 0.830 | 0.449 | 0.168 |
| 0.8 | 0.840 | 0.624 | 0.461 |
| 1.0 | 0.862 | 0.772 | 0.755 |

The first three rows fall, as 8.2 requires; d = 1 levels off. For d < 1 the charge-one averages of three different densities approach each other as N grows (d = 0.5: spread 0.029 at N = 4, 0.022 +- 0.010 at N = 64). That is compatible with 7.1 but is not a sharp test.
*Disclosure:* my first T8 run had a move without detailed balance and gave averages above 1. I discarded it, corrected the move, and compared N = 4 with exact enumeration: agreement within 2 standard errors. Q = 0.25 is far above the proof's Q_0(d), so T8 illustrates the claim outside the proved range of Q. The numpy matmul warnings in the .out files occur with finite results.

## 6. The theorem I would sign

**Theorem.** Let E_J > 0, E_C > 0, 0 < w_c <= infinity, alpha = R_Q/R, and let r(w) = Z(iw)/R be computed from the path measure of Section 0 on the circle of length beta, w in (2pi/beta)Z.
- If alpha > 1: for every delta > 0 there is w_0(delta, alpha, E_J, E_C, w_c) > 0 with r(w) <= delta for all beta and all Matsubara frequencies 0 < w <= w_0.
- If alpha < 1: likewise 1-delta <= r(w) <= 1+w/w_c.
- Consequently <(phi_t-phi_0)^2>/log t -> 0 (alpha > 1), respectively 4/alpha (alpha < 1), as t -> infinity, uniformly in beta >= 2t.

**Not included:** alpha = 1; any rate; uniformity in alpha, E_J, E_C or w_c; boundedness of the phase spread for alpha > 1; real-frequency or dc transport, which would need a separate continuation argument.

I sign this on the basis of a hand check by one referee, given F1-F5. A formal or human-expert check is still advisable, first for Section 3 and Lemma 9.1(b).
