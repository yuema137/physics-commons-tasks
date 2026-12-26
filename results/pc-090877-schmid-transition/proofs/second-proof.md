# No intermediate phase in the winding-free junction model: the scale-averaged mobility jumps at R = R_Q (Theorem B)

The proofs were written by AI systems and refereed by other AI systems only (see ../README.md). No human expert has checked them. Not proved: Section 12. Earlier work and credits: Section 13.
**What the title means.** The results concern the logarithmic average of the imaginary-time mobility, and V2, in the model without winding. Convergence of mu(w) at each frequency and the real-time resistance are not treated.

## 0. Setting and results

**0.1 Model.** alpha = R_Q/R, g = alpha/2pi, C = 1/(8E_C) > 0, Omega = g/C = 4 alpha E_C/pi (hbar = 1). On the circle of length beta the action is

(1/2) sum_n K(w_n)|phi_n|^2 + int U(phi) dt, K(w) = g|w| + C w^2, U real, 2pi-periodic, mean zero, Fourier coefficients with sum k^4|U_k| < inf.

**Normalisation.** E_C = e^2/2C_phys, C_phys the capacitance; C is the coefficient C_phys/4e^2 of w^2, called M in the companion text (main-theorem.md). Physics Commons #7988 uses E_C = (2e)^2/2C_phys, four times larger.

phi = c + xi, c uniform mod 2pi, xi Gaussian with covariance 1/K on n != 0; no winding. P_beta is the law, E_0 the Gaussian mean, z(beta) = E_0 e^{-int U}. Laws are laws of phi modulo a constant; test functions have mean zero. Order of proof: 1.2, 1.3 -> Section 2 -> choice of A from C_a(alpha) -> Lemmas 2, 3, 4 -> 5, 5A, 6 -> 7-9 -> Prop. 10 -> 11. C_a, A, C_1 depend on alpha only, C_2 on alpha and s(beta_0). P_inf is any weak limit of P_beta', beta' -> inf. mu(w) = g|w| <|phi_w|^2>, V2(tau) = <(phi(tau)-phi(0))^2>.

**0.2 Theorem B.** Let P_inf be any limit state.
 (i) **alpha < 1, every U as above** (no sign, no symmetry, any number of minima): (1/ln R) int_{1/R}^1 mu dw/w -> 1 and V2(tau)/ln tau -> 4/alpha.
 (ii) **alpha > 1, U = -sum J_k cos k phi, J_k >= 0, J_1 > 0** (up to a shift of phi; here sum J_k < inf suffices): the average -> 0 and V2(tau)/ln tau -> 0.
The limits of V2 hold along every sequence tau -> inf. All limits are uniform over the limit states P_inf of a given junction.
**Period 2pi/q.** If U has period 2pi/q, apply (i) to phi' = q phi: K|phi|^2 = q^{-2}K|phi'|^2, so alpha' = alpha/q^2, C' = C/q^2, the potential U(phi'/q) has period 2pi, mu' = mu and V2' = q^2V2. **So (i) holds for alpha < q^2.** Consequence: J_1 > 0 in (ii) cannot be dropped. For 1 < alpha < 4 and U = -J cos 2 phi the average of mu tends to 1, not to 0. The first harmonic is what decides at R_Q.
**Theorem C (finite temperature, every beta).** Under the hypotheses of (i), respectively (ii),
 sup over beta >= 8R of | (1/ln R) sum_{1/R <= w_n <= 1}(2 pi/beta)mu_beta(w_n)/w_n - m | -> 0 as R -> inf, m = 1, respectively 0,
and V2_beta(tau)/ln tau -> 4/alpha, respectively 0, as tau -> inf, uniformly in beta >= 8 tau. No restriction on beta: no integer ratio, no subsequence, no average over beta.
**Theorem B' (bath cut-off, K_c = g|w|/(1+|w|/w_c) + C w^2, J_k >= 0).** (i) holds for every w_c > 0; (ii) holds for **w_c > (4E_C/pi)(sqrt(alpha) - sqrt(alpha-1))^2**, that is w_c > (1/(2 pi C))(sqrt(alpha) - sqrt(alpha-1))^2. The same for Theorem C. **The comparison of kernels and this condition were published before** in Physics Commons #7988 (H. Sun, 25 December 2026), Theorem 3, conditional on the case w_c = infinity; see Sections 12 and 14.

**0.3 Notation.** S_l P is the law of phi(l .). H is the harmonic extension of phi to the half plane (y > 0) or, on the circle, to the unit disc.

**0.4 Standard facts used.**
 (S1) For J_k >= 0: E_0 e^{-int U} is a sum over neutral charge configurations q with positive weights times e^{-(1/2)q.Gq}. Ginibre's inequality: <|phi(f)|^2> does not increase when a J_k grows, nor when the kernel K grows (to raise K, add terms -eps^{-2}J cos(eps phi(g)), J >= 0, and let eps -> 0). Hypotheses: Gaussian reference measure, all cosine weights >= 0, tests that are real linear forms. [J. Ginibre, Commun. Math. Phys. 16, 310 (1970), not opened. Proved in the companion text, Lemma 2.1; the monotonicity in K is also #7988, Theorem 2.]
 (S2) c = 1: the vacuum Fock module F of one boson is the direct sum of the irreducible Virasoro modules L(1,l^2), l = 0,1,..., each once. In the su(2)_1 vacuum module the charge-zero part is sum_l L(1,l^2) x (weight-zero line of spin l), SU(2) commuting with Virasoro. This holds for the vacuum (neutral) module at c = 1, not for charged ones in general. [V. G. Kac, A. K. Raina, Bombay Lectures; I. B. Frenkel, V. G. Kac, Invent. Math. 62, 23 (1980); neither opened. The vacuum decomposition is also stated in Janik, hep-th/0109021, and in Friedan's note, Section 13. A second AI referee confirmed it numerically to level 9.] Schur's lemma is used for these modules: irreducible, pairwise inequivalent, with finite-dimensional weight spaces.
 (S3) *Gaussian domination:* proved in 1.3 for the present set-up (J. Frohlich, B. Simon, T. Spencer, Commun. Math. Phys. 50, 79 (1976), not opened; textbook form for R^nu-valued spins on a torus with reflection-positive interactions: Biskup, math-ph/0610025, Thm 5.6).
 *Kahane's inequality:* A, B centred Gaussian vectors with E[A_iA_j] <= E[B_iB_j] for **all** i, j; weights p_i >= 0; F convex on [0,inf) with at most polynomial growth. Then E F(sum p_i e^{A_i-E A_i^2/2}) <= E F(sum p_i e^{B_i-E B_i^2/2}) (Rhodes-Vargas, arXiv:1305.6221, Probab. Surveys 11, 315 (2014), Thm 2.1; due to Kahane 1985).
 *von Bahr-Esseen:* X_i independent, centred, 1 <= p <= 2: E|sum X_i|^p <= 2 sum E|X_i|^p (Ann. Math. Statist. 36, 299 (1965), not opened). Used conditionally.
 *Carleman, Stieltjes case:* moments m_n on a half line with sum m_n^{-1/(2n)} = inf determine the measure; satisfied if m_n <= C^n n!.
 *Feynman-Kac and Mehler:* U bounded and continuous; oscillators of positive frequency, 0 < rho_k < 1. *Montel:* families of holomorphic functions, bounded on compact subsets of a polydisc. *Fano:* for a binary digit, uniform given the earlier ones.
 (S4) Relative entropy and mutual information are weakly lower semicontinuous and decrease under measurable maps (probability laws on Polish spaces, weak convergence of both arguments; for mutual information, of the joint law and hence of the marginals).

## 1. Reflection positivity and moments (any U)

**1.1** Let Phi be the bulk field with form g int|grad Phi|^2 + C int phidot^2 (times 1/2), phi its boundary value; Phi = H + Phi_D, Phi_D the Dirichlet field, independent of phi. The form and int U(phi) are local and symmetric under a time reflection. Given Phi on the reflection axis the two halves are independent mirror copies. So E[F RF] = E|E(F|axis)|^2 >= 0 for F depending on one half, RF its mirror image. (No winding, laws modulo a constant: add eps|Phi|^2 slice by slice and let eps -> 0.)

**1.2 Second moments: <|phi_n|^2> <= 1/K(w_n).** Integration by parts: <|phi_n|^2> = 1/K - S_n/K^2, S_n = int E[U'(phi(0))U'(phi(t))](1-cos w_n t)dt (the zero mode gives <int U''> = int E[U'U']). The correlation is >= 0 by 1.1. The proof holds for any bath of oscillators, also for a finite string. So the spectral measure of phidot has density at most |w|/g near 0 and no atom at w = 0 in the limit: mu is a function on w > 0. []

**1.3 All moments.** Cut time into slices. The slices interact through (1/2)||Phi_{t+1} - Phi_t||^2/eps with ||Phi||^2 = C phi^2 + g int Phi^2 dy, and U and the y-gradient act inside a slice. Gaussian domination holds for any one-slice measure nu:
 E exp(int <k,d_tPhi>dt) <= exp((1/2) int ||k||^2 dt).
 *Proof.* Discretise y and add delta||Phi||^2 per slice, so that all is finite. The bond factor exp(-||Phi'-Phi||^2/2eps + <k,Phi'-Phi>) is e^{eps||k||^2/2} times the Gaussian kernel G shifted by eps k, that is GV_k with V_k a unitary translation commuting with G. So the left side is e^{(eps/2)sum||k_t||^2}|Z(k)|/Z(0), Z(k) = Tr prod_t(nu^{1/2}G^{1/2}V_{k_t}G^{1/2}nu^{1/2}). By Hoelder for Schatten norms |Z(k)| <= prod||G^{1/2}nu^{1/2}||_{2N}^2 = Tr(nu^{1/2}G nu^{1/2})^N = Z(0). Remove delta (the bound does not depend on it) and the discretisation. []
 Take <k,.> = lam int rho_z(.), rho_z a radial bump of radius y/2 around z = t+iy: E exp(lam int rho_z d_tPhi) <= exp(C lam^2/(g y^2)). By the mean value property int rho_z d_tPhi = d_tH(z) + (independent centred Gaussian), which Jensen's inequality removes. So E e^{lam d_tH(z)} <= e^{C lam^2/(g y^2)}. d_yH -> 0 at infinity, so d_yH(z) = int_y^inf d_t^2 H dy' and the triangle inequality for the sub-Gaussian norm give the same for d_yH. (Circle: the same, H is regular at the centre.) Hence, with |.|_2 the sub-Gaussian norm,
 **|dH(z)|_2 <= C_a/y, for every U, at every scale; C_a depends on alpha only.** (1.1)
 For smooth f with mean zero on a unit scale, phi(f) = Re int int (dbar of an almost analytic extension) dH, so |phi(f)|_2 <= C_f. On the unit circle the coefficients in H = const + sum(a_m z^m + abar_m zbar^m) satisfy |a_m|_2 <= C_a (Cauchy's formula at radius 1-1/m).
 𝒦 = set of laws on the line obeying (1.1) and 1.2 with g|w|. It is compact, polynomial moments are continuous on it, and moments determine the law. All rescaled laws below stay in it.

**1.4 The gas (J_k >= 0 only).** E e^{i<f,phi>} = e^{-(1/2)<f,Gf>}E_gas cosh rho(Gf), so E_gas cosh rho(Gf) <= e^{(1/2)<f,Gf>}. In polynomial expectations phi = xi - i sigma, xi free, sigma = G rho independent. (1.2)

## 2. Gradient formula with capacitance

Unit circle, c = C/beta, W = -int beta U(phi). For smooth eta(t): f[eta] = ln E_{0,eta} exp(-int beta e^{-eta}U(phi)), E_{0,eta} Gaussian with form (g/2)||phi||^2 + (1/2)int c e^{eta} phidot^2. ln z(beta) = f[0]; beta -> beta e^h is eta = -h (c -> c e^{-h}, beta -> beta e^h). **Sign convention:** eta multiplies the kinetic term by e^{eta} and the potential by e^{-eta}, so f'[1] = -d ln z/d ln beta. No bath cut-off is used: C > 0 makes everything finite, and f contains only the normalised Gaussian mean, so no w_c -> inf limit and no divergent <theta> occurs.

**2.1 f is smooth.** Expand in Fourier modes of U (absolutely convergent, z >= e^{-beta||U||}). G_eta the covariance, sigma a neutral charge configuration, e = d_t(G_eta sigma):
 d_zeta(sigma.G_eta sigma) = -c int zeta e^{eta}e^2; d_zeta d_zeta'(sigma.G_eta sigma) = 2<zeta b, A zeta' b> - c int zeta zeta' e^{eta}e^2,
 b = (c e^eta)^{1/2}e, A = (c e^eta)^{1/2} d G_eta d^* (c e^eta)^{1/2}, 0 <= A <= 1, int b^2 <= sigma.G_eta sigma. So term by term
 **|D^2f[zeta,zeta']| <= M||zeta||_inf||zeta'||_inf**, M = M(beta). (2.1)

**2.2 Moebius identity.** ||phi||^2 is Moebius invariant. phi = chi o h turns (c, beta U) into (c h'(h^{-1}), beta U/h'(h^{-1})). So f[-ln k'] = f[0] for every Moebius k. With k' = (1-r^2)/|1-re^{2 pi i t}|^2,
 -ln k' = r^2 - 2r cos 2 pi t - r^2 cos 4 pi t + O(r^3).
 Order r^2, and f'[cos 4 pi t] = 0: f'[1] = -2D^2f[cos,cos] = -b_1, where D^2f[zeta,zeta'] = sum b_n zeta_n zeta'_{-n}. For s_rel = (1-beta d_beta)ln z: d s_rel/d ln beta = -f'[1] - D^2f[1,1], so
 **-d s_rel/d ln beta = b_0 - b_1.** (2.2)
 (Only ln z is used. The determinant of the free circuit, which has an anomaly, never appears.)

**2.3 Off the diagonal.** gamma(u) = E_0[phidot(0)phidot(u)], u != 0: c gamma has Fourier coefficients -x/(x+|n|), x = beta Omega/2pi, so it is continuous off 0 with a logarithmic singularity. nabla_t = int ds d_tG(t-s) delta/delta phi(s), a bounded kernel. For disjoint supports 2.1 gives D^2f[zeta,zeta'] = int int zeta zeta' g_1(t-t'), with
 g_1 = z^{-1}E_0[(c^2/4)nabla_t^2 nabla_t'^2 F - (c/2)beta nabla_t^2(U'F) - (c/2)beta nabla_t'^2(U F) + beta^2 U U'F + c^2 gamma nabla_t nabla_t' F] - m_t m_t',
 F = e^W, U = U(phi_t), U' = U(phi_t'), gamma = gamma(t-t'), m_t = z^{-1}E_0[-(c/2)nabla_t^2 F + beta U F].
 (A variation of the covariance acts on the whole integrand, so nabla_t' also differentiates U(phi_t). The term c^2 gamma comes from the variation of nabla_t itself: d_zeta(d_tG) = -c d_tG d^*zeta dG. Checked exactly on a five-site ring, all orders in J, against finite differences of ln z: scripts/v2_checks.py.)
 At most four derivatives of U occur: |g_1(u)| <= M(1+|ln|u||).

**2.4 No unknown contact term.** Let T be the distribution with coefficients b_n; they are bounded by (2.1). T = g_1 off 0 and g_1 is in L^1. T - g_1 is supported at 0 with bounded Fourier coefficients, so it is a multiple of delta. 1 - cos vanishes at 0:
 **b_0 - b_1 = int(1-cos 2 pi u)g_1(u)du.** (2.3)

**2.5 Reflection-positive form.** phi^d = phi mollified at width d; Theta^d(zeta) = int zeta[beta U(phi) - (c/2)(phidot^d)^2]. For A = phidot^d(t), B = phidot^d(t'), Wick's formula gives
 E_0[:A^2::B^2:e^W] = E_0[(2E_0(AB)^2 + 4E_0(AB)nabla_A nabla_B + nabla_A^2 nabla_B^2)e^W].
 For disjoint supports all kernels converge boundedly as d -> 0:
 Cov(Theta^d(zeta),Theta^d(zeta')) -> int int zeta zeta' Gam(t-t'), **Gam = g_1 + (1/2)c^2gamma^2**, continuous off 0. (2.4)
 By 1.1 (Theta is even under reflection) **Gam >= 0.** In the same way, for polynomials X in phi(f_i), any f_i:
 d_zeta E_eta[X] = lim_d Cov(X,Theta^d(zeta)). (2.5)

**2.6 Lemma 1.** D_0(beta) := int(1-cos)(1/2)c^2gamma^2 = (1/2)sum_{n>=1} x^2/((x+n)^2(x+n-1)^2) <= **1/(6x)** for every x > 0, because 1/(p^2(p+1)^2) <= (1/3)(p^{-3}-(p+1)^{-3}) with p = x+n-1 (sum it). Put s_0(beta) = int_beta^inf D_0 dln b, bounded for beta >= 1/Omega, and s = s_rel + s_0. Then
 **-ds/dln beta = D(beta) := int_0^1(1-cos 2 pi u)Gam(u)du >= 0.** []

## 3. The string and the window identity

**3.1 String.** Length l = A beta, A >= 1 a constant depending on alpha only (fixed in Lemma 4), mass C at one end, free far end: kernel K_N = g w tanh(wl) + C w^2 <= K, K/K_N <= coth(wl). Coordinates: centre of mass X in R, mass M = C + gl; oscillators omega_k = x_k/l, tan x = -x/(Omega l), x_k in ((k-1/2)pi, k pi). For beta >= 1/Omega, M/beta is between gA and g(A+1). H = Hamiltonian; it commutes with X -> X+2pi (all coordinates shift). k(x,y) = kernel of e^{-beta H/2}, x, y string configurations with X real: symmetric, equal to (heat kernel in X) x prod Mehler(rho_k = e^{-beta omega_k/2}) x a factor in [e^{-beta||U||/2}, e^{beta||U||/2}].
 M_t (t = N beta) = law of periodic string paths without winding, modulo a common shift by 2pi. Its phi-marginal has kernel K_N and potential U. Total mass
 Z_t = z^N(t) 2pi(M/2 pi t)^{1/2} prod(1-e^{-t omega_k})^{-1}. (3.1)
 For t = beta the last two factors are bounded above and below; for t = N beta they are between c N^{-1/2} and C.

**3.2 Laws on strings.** Let P^ be M_{N beta} itself, or P_{N beta} extended to strings by the conditional law of M_{N beta} given phi. It is translation invariant. By 1.2 and K_N <= K, second moments of linear functionals are at most those of the free string. So E(X_t - X_0)^2 <= t/M, E q_k^2 <= coth(N beta omega_k/2) <= C for normalised q_k, and
 ln Mehler = -(1/2)ln(1-rho^2) - [rho^2(q^2+q'^2) - 2 rho q q']/(2(1-rho^2)), sum rho_k < inf:
 **ln k at two times beta/2 apart is P^-integrable.**

**3.3 Window identity.** W_i = [i beta, i beta + beta/2], i = 1..N; x_i, y_i the strings at its ends; w(d omega) the path measure of a window, of mass k(x,y). With real, consistent lifts (no winding), M_{N beta} on the union of the windows is Z_{N beta}^{-1} prod w(d omega_i)k(y_i,x_{i+1}). Let nu = M_beta on one window = Z_beta^{-1} w(d omega)k(y,x), modulo 2pi.
 Reference R: the classes of omega_i modulo 2pi independent with law nu. The lift of omega_{i+1} relative to omega_i (i < N) is then chosen with probability q_i proportional to exp(-(X(x_{i+1})-X(y_i))^2/2). The normalising sum over lifts is at most 2, so E ln(1/q_i) <= ln 2 + beta/(4M) <= C.
 **The lifts stay variables until the relative entropy has been computed.** On the windows
 D(P^||R) = D(P^||M_{N beta}) + sum E[ln k(y_i,x_{i+1}) - ln k(y_i,x_i)] + N ln Z_beta - ln Z_{N beta} + sum E ln(1/q_i). (3.2)
 (The first term is restricted to the windows, so it is at most the full one.) **The first sum is zero, term by term:** both pairs are the string at two times beta/2 apart, so they have the same law, and k is symmetric.

## 4. Lower bound on the entropy

**Lemma 2.** ln z(N beta) <= N(ln z(beta) + C_1), N >= 1, beta >= 1/Omega, C_1 = C_1(alpha), for every U.
Proof. 
 1. P^ = M_{N beta} in (3.2), D >= 0: ln Z_{N beta} <= N ln Z_beta + CN. By (3.1): ln z^N(N beta) <= N ln z^N(beta) + CN.
 2. 0 <= D(P_{N beta}||M_{N beta}) = ln(z^N/z) - sum_{n>=1}(K-K_N)E|phi_n|^2 + sum_{n>=1}ln(K/K_N). So ln z(N beta) <= ln z^N(N beta) + sum_{n>=1} ln coth(2 pi nA/N), and the sum is at most (N/2 pi A)int_0^inf ln coth v dv = pi N/(16A).
 3. 0 <= D(M_beta||P_beta) = ln(z/z^N) + sum(K-K_N)E_M|phi_n|^2 - sum ln(K/K_N), and E_M|phi_n|^2 <= 1/K_N. So ln z^N(beta) <= ln z(beta) + sum_{n>=1}(coth(2 pi nA) - 1). []

**Lemma 3.** e_0 = -lim ln z/beta exists. For beta >= beta_0 = 1/Omega: -C_1 <= ln z(beta) + beta e_0 <= s(beta) <= s(beta_0), and **int_{beta_0}^inf D dln beta <= s(beta_0) + C_1.**
Proof. |ln z| <= beta||U||. (ln z/beta)' = -s_rel/beta^2; s is nonincreasing, s_0 bounded, so ln z/beta is a monotone function (for large beta) plus a convergent one, and the limit exists. Lemma 2 with N -> inf: lower bound. ln z + beta e_0 = beta int_beta^inf s_rel/b^2 db <= beta int_beta^inf s/b^2 db <= s(beta), as s_0 >= 0. []

## 5. From temperature to scale

**Lemma 4.** beta >= beta_0, W an arc of length beta/2. There is a law nu_beta on W, weakly continuous in beta, with (a) D(P_inf|_W || nu_beta) <= C_2 for every limit state; (a') **D(P_beta'|_W || nu_beta'') <= C_2 for every beta' >= beta, with beta'' = beta'/N, N = floor(beta'/beta)**, so beta <= beta'' < (1+1/N)beta; (b) nu_beta has a density in L^2(P_beta|_W) with norm <= C_2. C_2 depends on alpha and s(beta_0) only.
Proof. (a) P^ = extension of P_{N beta} in (3.2).
 - D(P^||M_{N beta}) = D(P_{N beta}||M_{N beta}) <= ln(z^N(N beta)/z(N beta)) + pi N/(16A) (Step 2 above).
 - z^N(N beta) <= e^{CN}z^N(beta)^N <= e^{CN}z(beta)^N (Steps 1, 3), and z(beta)^N <= e^{-N beta e_0 + N s(beta_0)} <= e^{CN}z(N beta) (Lemma 3, both sides). So D(P^||M) <= CN. **This is the bound for the string partition function that the first version lacked.**
 - Likewise ln Z_{N beta} >= ln z^N(N beta) - C - (1/2)ln N >= ln z(N beta) - CN >= -N beta e_0 - CN and N ln Z_beta <= N ln z(beta) + CN <= -N beta e_0 + CN.
 So D(P^||R) <= CN. Now forget the lifts: R becomes the product of the nu's. Relative entropy to a product is superadditive and the N marginals agree: D(P_{N beta}|_W||nu_beta) <= C_2.  This is for beta'' in place of beta when the circle has length N beta''.
 - **Non-integer ratios.** Let beta' >= beta be arbitrary, N = floor(beta'/beta), beta'' = beta'/N. Apply the above to P_{N beta''} = P_beta'. The window has length beta''/2 >= beta/2; restrict to W (relative entropy decreases). The constant is uniform since s(beta'') <= s(beta_0). This is (a'). For beta' -> inf along any sequence beta'' -> beta; nu is weakly continuous in beta (explicit kernels), and (S4) gives (a) **at every beta >= beta_0, for every limit state**. The circle beta'' is adapted to beta'; nothing is claimed for the integer multiples of a fixed beta only. For fixed beta', Proposition 10 uses P_beta'' itself; P_beta'' and P_beta are never compared. Lemma 5A serves only to remove the exceptional scales.
 (b) On the circle beta, dM_beta/dP_beta = (z/z^N) prod(K_N/K) exp(sum_{n>=1}(K-K_N)|phi_n|^2). The prefactor is at most a constant: Step 2 with N = 1 (it gives ln(z/z^N) <= sum ln coth(2 pi nA)). K - K_N <= 2g w_n e^{-4 pi nA}, without a capacitance term. In the coefficients of 1.3 the exponent is at most C alpha sum n e^{-4 pi nA}|a_n|^2, and |a_n|_2 <= C_a. For A large (depending on alpha) its double has a finite exponential mean: for q = sum c_n|a_n|^2 the sub-exponential norm is at most sum c_n|a_n|_2^2, by the triangle inequality. []

## 6. No energy flow in the limit

Unit circle, angle theta. Free form q_0 = alpha sum m a_m abar_m, E_free a_m abar_m = 1/(alpha m). D_vX = derivative along delta phi = v phi'. For v = e^{in theta}, n >= 1:
 delta a_p = i(p-n)a_{p-n} (p>n), -i(n-p)abar_{n-p} (p<n), 0 (p=n); delta abar_p = -i(p+n)abar_{p+n};
 **D_n q_0 = -i alpha sum_{p=1}^{n-1} p(n-p)abar_p abar_{n-p}** (the infinite sums cancel). (6.1)

**Lemma 5.** beta_k -> inf, D(beta_k) -> 0, P_{beta_k} rescaled to the unit circle -> Q'. Then for all n != 0 and polynomials X in a, abar: E_Q'[D_nX] - E_Q'[X D_nq_0] = 0. (6.2)
Proof. *Exact flux identity.* h_e the flow of a real field v. The law of phi o h_e^{-1} is P^eta, eta = ln h_e'(h_e^{-1}), tilted by exp(-(q_0(phi o h_e)-q_0(phi))). This difference is int int(phi-phi')^2 x (smooth kernel), as h'h'/sin^2((h-h')/2) - 1/sin^2((t-t')/2) is smooth. It is a quadratic form with smooth kernel, small for small e, so by 1.3 the tilt is integrable and may be differentiated at e = 0 under E. This gives
 E[D_vX] - Cov(X,D_vq_0) = -d_{v'}E_eta[X] =: -Y_k(v;X). (6.3)
 The left side converges by 1.3, for every polynomial X. **Y(v;X) is defined as this limit, for all X.** By linearity (partition of unity, v = sum chi_i v) it suffices that Y(v;X) = 0 for v supported in an arc I inside an open half circle, at positive distance from the two ends of the reflection axis.
 *Open set.* X^Phi a product of smeared derivatives of Phi in the opposite open half-disc. E[X^Phi|phi] is a polynomial in phi(f), f smooth, so (2.5) applies and Cov(X^Phi,Theta^d) = Cov(E[X^Phi|phi],Theta^d). By 1.1 and Cauchy-Schwarz |Cov(X^Phi,Theta^d(v'))|^2 <= E[X^Phi R X^Phi] int int v'(t)v'(t')Gam(t-Rt') as d -> 0 (X^Phi centred). |t - Rt'| is bounded below on the support (distance from the ends of the axis), hence so is 1-cos, so the last factor is <= C_v D(beta_k) -> 0. The moments of X^Phi are bounded.
 *All positions.* The mean of X^Phi over Phi_D is prod dH(z_i)prod dbarH(w_j) plus terms of lower degree with explicit coefficients. By induction on the degree Y(v; prod dH(z_i)prod dbarH(w_j)) = 0 for points in the half-disc. It is holomorphic in z_i and antiholomorphic in w_j on the whole polydisc (the power series converge by (1.1)), so it vanishes there by the identity theorem in several variables, with all its Taylor coefficients at 0.
 *Constant.* E D_nq_0 = 0 by rotation invariance, so Cov(X,D_nq_0) = E[X D_nq_0]. Complex v by linearity. []

**Lemma 5A (continuity in ln beta; removes the exceptional scales).** Let P_beta be rescaled to the unit circle. For every polynomial X in a, abar
 sup_{beta >= beta_0}|E_{beta e^h}X - E_beta X| -> 0 as h -> 0. (6.4)
Here h may have either sign, with both temperatures beta, beta e^h >= beta_0.
Consequently, for **every** sequence beta_k -> inf, not only for those with D(beta_k) -> 0, all limit points of P_{beta_k} satisfy (6.2).
Proof. *Derivative.* beta -> E_beta[X] is C^1 (2.1), and d/dln beta E_beta[X] = -d_1E_eta[X] (eta constant, 2.1). Fix I and the opposite open half-disc S as above, and small disjoint balls B_1,..,B_n with closures in S; I and the balls stay fixed. Take X = product of dH(z_i) and dbarH(z_j), one factor for each ball. Write 1 = zeta_I + v', zeta_I >= 0 smooth with support in I and integral that of 1, v smooth.
 - The v' part is, by (6.3), -E[D_vX] + Cov(X,D_vq_0). These are moments of functionals phi(f) with smooth f and of a quadratic form with smooth kernel, so by 1.3 it is at most C, uniformly in beta.
 - The zeta_I part is lim_d Cov(X,Theta^d(zeta_I)). By the reflection bound of Lemma 5 (applied to the centred variable, which leaves the covariance unchanged), and the same induction on the degree (the lower terms come from Phi_D and do not depend on beta), it is at most C D(beta)^{1/2}.
 *Integrate.* By Cauchy-Schwarz and Lemma 3
 |E_{beta e^h}X - E_beta X| <= C h + C int_{ln beta}^{ln beta+h}D^{1/2}dln b <= C h + C h^{1/2}(int D dln b)^{1/2}. (6.5)
 No regularity of D is used, only its integral.
 *All positions.* Let F_beta(z) = E_beta[X] as a function of all n points. It is holomorphic in the z_i, antiholomorphic in the z_j, and bounded on compact sets of the polydisc uniformly in beta (1.1). If (6.4) failed for a Taylor coefficient at 0, there would be beta_k and h_k -> 0 such that F_{beta_k e^{h_k}} - F_{beta_k} has, along a subsequence (Montel), a nonzero limit. By (6.5) this limit vanishes on B_1 x .. x B_n, so it is zero: contradiction.
 *Consequence.* Let P_{beta_k} -> Q'. For fixed h > 0, int_{ln beta_k}^{ln beta_k+h}D -> 0 by Lemma 3, so there is b_k in [beta_k, beta_k e^h] with D(b_k) -> 0. Limit points of P_{b_k} satisfy (6.2), and by (6.4) their moments differ from those of Q' by at most omega_X(h). Let h -> 0. []

## 7. Classification (any U)

**7.1 Virasoro form.** x_m = s m a_m, y_m = s m abar_m, s^2 = -2 alpha. On polynomials in x: alpha_{-m} = x_m, alpha_m = m d_{x_m}, for n >= 1
 L_n = sum_k x_k(n+k)d_{n+k} + (1/2)sum_{p<n}p(n-p)d_pd_{n-p}, L_{-n} = sum_k x_{n+k}k d_k + (1/2)sum_{p<n}x_px_{n-p};
 Lbar in y. Delta = (1/alpha)sum(1/m)d_{a_m}d_{abar_m}, **B(X) = E_Q'[e^{-Delta/2}X].** Then -i times (6.2) reads E_Q'[O X] = 0,
 O = sum x_k(n+k)d_{x_{n+k}} - sum y_{n+k}k d_{y_k} - sum_{p<n}p y_{n-p}d_{x_p} - (1/2)sum_{p<n}y_py_{n-p}.
 As e^{Delta/2}y_pe^{-Delta/2} = y_p - p d_{x_p} (and the same for x), the cross terms cancel and
 **e^{Delta/2}O e^{-Delta/2} = L_n - Lbar_{-n}** (also checked by computer, scripts/ward.py). So B((L_n-Lbar_{-n})X) = 0; n < 0 by conjugation, n = 0 by rotation.

**Hypothesis of this section.** Q' is a limit of rescaled P_beta: it satisfies (6.2), is rotation invariant and obeys the sub-Gaussian bound (1.1). The bound is a hypothesis of Lemma 6, and is used for convergence, determinacy and x <= 1.

**7.2** By (S2) and Schur's lemma B = sum_l b_l<.,.>_l, b_0 = 1: one number per l. b_l is real: complex conjugation exchanges x and -y, and the parity (-1)^l of the l-th summand enters twice.

**7.3 The family.** For R in SU(2) with R_33 = x let B_x(f,g) = <g,Rf> in the su(2)_1 vacuum module: b_l = P_l(x). E_x is the functional with B_x = E_x e^{-Delta/2}; x = 1 is the free field, x = -1 is phi = const. R is unitary: |B_x(f,g)| <= ||f|| ||g|| for x in [-1,1]. (7.1)
 n oscillators on the vacuum lie in spins <= n, so E_xX is a polynomial in x of degree at most the number of abar's, and B on such X involves only b_0..b_n. With Lam linear on polynomials, Lam[P_l] = b_l: **E_Q'X = Lam[E_xX].**

**7.4 A random variable that measures x.** Y(z) = 2 alpha(1-|z|^2)^2|dH(z)|^2 >= 0, a function of phi (J Jbar is not used). For |z_i| = rho and x in [-1,1], |E_x prod_{i<=n}Y(z_i)| <= C_n uniformly, by (7.1): the norms are permanents of (1-z_i zbar_j)^{-2}, at most n!(1-rho^2)^{-2n}, and the contractions of e^{Delta/2} have the same bound. For distinct angles and rho -> 1, E_x prod Y(z_i) -> (1+x)^n (so for almost every set of angles, which is what the average needs): up to contractions this is a correlator of currents J^3 at z_i and xJ^3+(1-x^2)^{1/2}J^1 at the images 1/zbar_i, a rational function with poles only at coinciding points, of order <= 2; times prod(1-|z_i|^2)^2 it is continuous when each z_i meets its own image, with value prod x; the contraction adds 1 to each factor.
 Average Y over the circle |z| = rho: E_Q' Ybar^n -> Lam[(1+x)^n] (dominated convergence; a polynomial of degree n that is bounded on [-1,1] has bounded coefficients). So Lam[p^2] >= 0 and Lam[(1+x)p^2] >= 0 (p of degree n in 1+x, all averages at the same rho). By (1.1) Lam[(1+x)^n] <= C^n n!. Carleman (Stieltjes case): Lam is a unique measure m on [-1,inf), and polynomials are dense in L^2(m).
 In the same way E_Q'[prod Ybar X] -> int(1+x)^n E_xX dm. So Ybar converges in L^2 to a variable x_inf with law m, after subtracting 1, and by density E[X|x_inf] = E_xX at x = x_inf almost surely, for all X in a countable set that spans the polynomials. The a_m have sub-Gaussian norms, so moments determine the conditional laws: **P_x exists for m-almost every x**, with finite exponential moments of sum|a_m|rho^m for all rho < 1.

**7.5 x <= 1, without the gas.** For x in [-1,1] the two-point formula of Section 8 holds:
 E_x e^{i sqrt(alpha)(H(z1)-H(z2))} = (1-x)/2 + ((1+x)/2)F, F = (1-|z1|^2)(1-|z2|^2)/|1-z1 zbar2|^2.
 Both sides are power series in z_i, zbar_i whose coefficients are polynomials in x. So it holds for P_x, m-almost every x (exponential moments). Let S be the average of e^{i sqrt(alpha)H} over the circle |z| = rho. Then 0 <= E_x|S|^2 = (1-x)/2 + ((1+x)/2)<F>, and <F> -> 0 as rho -> 1. **Hence x <= 1.**

**Lemma 6.** Under the hypothesis above, Q' = int_{[-1,1]}P_x dm(x) as laws: E_Q'X = int_{[-1,1]}E_xX dm(x), and mu = int(1+x)/2 dm. []
 For J_k >= 0 let psi = 2pi int rho in the limit, with a^psi = -i alpha a^sigma, abar^psi = i alpha abar^sigma, alpha' = 1/alpha. (1.2) and E_xi = e^Delta give, for f, g of degrees n, m, E_sigma[e^{-Delta/2}fg] = i^{n+m}B(f,g); for psi the functional is (-i)^n i^m i^{n+m}B = (-1)^mB(f,g). J -> -J acts on the l-th summand as (-1)^l. So **psi has the same m with x replaced by -x, at 1/alpha.**
 The set of these laws is closed. R commutes with Moebius maps, so the family is defined in the same way on the line. Call it M_line.

## 8. Order formula for every x, with phases

**Lemma 7.** z_1..z_2n in the disc, e_i = +-1, sum e_i = 0, D_ij = |1-zbar_iz_j|. For x in [-1,1]
 E_x exp(i sqrt(alpha)sum e_iH(z_i)) = sum over neutral A of ((1+x)/2)^{|A|/2}((1-x)/2)^{|B|/2}T_A, B the complement,
 T_A = prod_{i in A}D_ii prod_{i<j in A}D_ij^{2e_ie_j} prod_{i in A, j in B}[(D_ij/|z_i-z_j|)u_ij]^{e_ie_j}, u_ij = phase of (z_i-z_j)(1-zbar_iz_j).
 (An extra factor z_i in u_ij would cancel, because B is neutral.) **The phases cannot be dropped.** Real part and symmetry follow from the sum over A and B.
Proof. The exponential series converges by (7.1). i sqrt(alpha)a_m = +-x_m/(sqrt2 m), so the holomorphic factor on the vacuum is the product of spin-1/2 vertex operators V_{e_i}(z_i) times prod_{i<j}(z_i-z_j)^{-e_ie_j/2}. R maps V_e to u_eV_e + v_eV_{-e}, |u|^2 = (1+x)/2, |v|^2 = (1-x)/2. A = set of points whose image keeps its sign in the sense of x = 1. Neutrality of the images: A is neutral. For x = -1 only A = empty survives and the value is 1 (H = const). Relative to it, changing the image of i in A gives the zbar_i-dependent factor prod_j(1-zbar_iz_j)^{e_ie_j}prod_{j in B}(zbar_i-zbar_j)^{-e_ie_j}. Pairs inside A combine to D_ij^2; pairs A-B give the modulus and phase stated.
 *Signs.* Each coefficient is +-((1+x)/2)^{|A|/2}((1-x)/2)^{|B|/2}. Given A, pair the points into opposite charges inside A and inside B, and let every pair coalesce. T_{A'} -> 1 if A' is a union of pairs; T_{A'} -> 0 if it splits a pair, because of a factor |z_i-z_j|. The left side -> 1. So sum_k(signed count)((1+x)/2)^k((1-x)/2)^{n-k} = 1 for all x, which forces every sign to be +. []
 (Checked against the direct Taylor expansion to fourth order, scripts/ward.py.)

**Clustering.** Half plane, heights y_i <= y, horizontal distances |t_i-t_j| >= r >= y for i != j. (In all applications the heights are equal.) Then |t_i-t_j| <= D_ij <= |t_i-t_j|(1+4y^2/r^2)^{1/2}, so D_ij/|z_i-z_j| lies between 1 and a constant. Products of like charges grow with distance, so neutrality of A is needed in full. With k = |A|/2, t^+ and t^- the positions of the two signs, and Cauchy's determinant,
 prod_{i<j in A}D_ij^{2e_ie_j} <= C|det(1/(t_i^+-t_j^-))|^2 <= C(k!)^2r^{-2k}, prod_{i in A}D_ii <= (2y)^{2k}.
 Hence |T_A| <= C_n(y/r)^{|A|}, however far apart the points are. **So the 2n-point function is ((1-x)/2)^n + O((y/r)^2), uniformly in x and in the size of the windows, phases included.** (Tested on random configurations, k = 1, 2, 3.)

**Lemma 8 (order variable).** Q in M_line, measure m. S_I = average of e^{i sqrt(alpha)H(t+iy)} over t in I. For A = S_I conj(S_I'), as y/|I|, y/|I'| -> 0: A -> A_inf in L^2, the same variable for all windows, A_inf = (1-x_inf)/2. For polynomials X and continuous F: E_Q[F(A_inf)X] = int F((1-x)/2)E_xX dm. (8.1)
Proof. The average over tuples with some distance < r_1 has weight O(r_1/|I|), and |e^{i..}| <= 1. For the rest use clustering, first y -> 0, then r_1 -> 0: E[A_1^j conj(A_2)^k] -> int((1-x)/2)^{j+k}dm for any two choices. So A_1 - A_2 -> 0 in L^2. For (8.1) add currents. By the Ward identity a current contracts with a current or acts on V(w) with a factor 1/(z-w). Move the windows to infinity: the correlator factorises with error O(1/distance). Approximate F by polynomials. []
 A_inf = 0 is exactly the free field.

## 9. Zoom

**Lemma 9.** Q in 𝒦, Q|_W << Q'|_W, W an arc around 0, Q' as in Lemma 6. Then dist(S_lam Q, M_line) -> 0 as lam -> 0.
Proof. *Observables.* H^W = extension of phi restricted to W (constant subtracted). Near 0 the derivatives of H - H^W are O(1) in L^2. So lam dH(lam zeta) and lam dH^W(lam zeta) differ by O(lam). These variables determine the limits of S_lam phi. Let p be a bounded continuous function of finitely many of them.
 *Density.* rho = dQ/dQ' on W, in L^1(Q'). Let eps > 0.
 1. Bounded Lipschitz functions F(phi(f_1),..,phi(f_j)), f_i smooth with mean zero, are dense in L^1(Q').
 2. Replace f_i by f_{i,delta}: multiply by a cut-off that removes a delta-neighbourhood of 0, and restore mean zero with O(delta) times a fixed bump away from 0. The change is O(delta^{1/2}) in L^2, hence in H^{-1/2}, so by 1.2 E_Q'|phi(f_i)-phi(f_{i,delta})|^2 -> 0. Only second moments are used, and F is Lipschitz.
 3. For fixed delta the variables phi(f_{i,delta}) have exponential moments, so the bounded F is approximated in L^2(Q') by polynomials in them.
 So there is a polynomial G in phi(f_i), 0 not in supp f_i, with E_Q'|rho-G| < eps.
 *Mixing under dilations.* Under E_x correlators are rational functions of points and images. When a group of points shrinks to 0 at rate lam, its scaled correlator with fixed points tends to E_x^line[group]E_x[rest], error O(lam), uniformly in x in [-1,1] (Ward identity). Smearing the fixed points up to the boundary away from 0 is harmless (almost analytic extensions as in 1.3). Moments determine joint laws, so E_Q'[G p(S_lam)] -> int E_x^line[p]E_x[G]dm.
 *Conclusion.* E_x[G]dm(x) is the signed law of x_inf under G Q'; as eps -> 0 it converges in total variation to dm~, the law of x_inf under rho Q'. So S_lam Q -> int P_x dm~(x). []

## 10. The distribution over scales
P^(k) are limit states, or circle laws P_{beta'_k} with beta'_k >= 8R_k; R_k -> inf; nu = any limit of (1/ln R_k)int_0^{ln R_k}delta_{S_lP^(k)}dln l. In the second case the scales with beta'_k/l < K have weight O(ln K/ln R_k) for every K, so nu is again a probability on 𝒦 (laws on the line), invariant under all S_l. (Circle laws, continued periodically, have a discrete spectrum and are not in 𝒦. The empirical distributions live on the larger set of laws obeying (1.1) alone, which holds for the periodic continuation at every y. That set is compact; fix one metric on it. The limits lie in 𝒦.)

**Proposition 10.** nu(M_line) = 1.
Proof. Put beta = 4l and beta'' = beta for limit states, beta'' = beta'_k/floor(beta'_k/4l) for circle laws. In the second case 1 <= beta''/4l < 1+1/N with N = floor(beta'_k/4l) -> inf, except on a set of l of vanishing weight. Consider the triples (S_lP^(k) on [-1,1], nu_beta'', P_beta''), all in units of l, and a limit of their empirical distribution. The conditions of Lemma 4 (a), (a'), (b) are closed: relative entropy is lower semicontinuous, and |int F dnu| <= C_2||F||_{L^2(P)} for continuous F passes to the limit. By Lemmas 5A, 6 and compactness dist(P_b, family) -> 0 as b -> inf, for **all** b; there is no exceptional set. Hence nu-almost every Q satisfies Lemma 9, dist(S_lamQ,M_line) -> 0, and by invariance nu(dist(Q,M_line) > eps) = nu(dist(S_lamQ,M_line) > eps) -> 0. []
No convergence of the flow is used; x may drift with the scale. The map Q -> m is continuous on M_line (moments), so measurability is no issue.

## 11. Information, and the end of the proof

**11.1 Budgets.** a uniform in [0,r], b uniform in [2r,3r], independent of the field; s fixed.
 *Phase, any U.* psi = phi + h; h rises by 2pi on [a,a+s], falls on [b-s,b]. The relative entropy of the shifted law is (1/2)sum K|h_n|^2 + E int[U(phi+h)-U(phi)]; the linear term vanishes by stationarity; the last term is at most 4s||U||; P_inf is invariant under time reversal, since K depends on |w| only. Two opposite ramps cost 2 alpha[ln(distance/s)+3/2+o(1)] + (2pi)^2C/s. So
 I(a,b;psi) <= 2 alpha ln(r/s) + C_s, for beta >= 8r and, by (S4), for P_inf. (11.1)
 *Charge, J_k >= 0, J_1 > 0.* Add a charge + uniform in [a,a+s] and - uniform in [b-s,b]. Compare with the unchanged gas, with a unit charge + marked uniformly among those in [a,a+s] and a unit charge - in [b-s,b] (dummy mark if there is none). Mecke: the density relative to the unchanged marked gas is (2/(sJ_1))^2 n_+n_-e^{+[E(rho')-E(rho)]}, E the energy, n counted in rho' (the modified gas gives rho' the weight e^{-E(rho)}, the reference e^{-E(rho')}). n_+ = 1 + n_+(rho), E n_+(rho) = (sJ_1/2)<cos phi> <= sJ_1/2, so these factors cost at most 2 ln(1+2/(sJ_1)). The energy term linear in rho has mean 0 by charge conjugation. The pair energy is (1/pi)int_0^inf(1-cos wD)/K dw <= (2/alpha)ln(1+Omega D)+C. The unchanged gas does not depend on (a,b):
 I(a,b;rho') <= (2/alpha)ln r + C'. (11.2)

**11.2 Blocks.** a uniform in [0,1], d = its first M binary digits, psi = phi + 2pi 1_{t>=a}, phi ~ Q. I_M(Q) = I(d;psi); I_M^L(Q): psi observed on [-L,L] only (modulo constants). I_M^L increases to I_M and is lower semicontinuous, jointly in Q and in a ramp width -> 0.

**Lemma 11.** alpha < 1: int I_M(Q)dnu <= alpha M ln 2.
Proof. Blocks of M digits of a/r. Given the earlier digits, a is uniform in a cell of length l = 2^{-kM}r. Observe within Ll of the cell; except for O(1) blocks b is outside. The block contributes at least I_M^L(S_lP; ramp s/l). The same for b by time reflection (P_inf is invariant). a and b are independent, so I(a,b;psi) >= I(a;psi)+I(b;psi). Chain rule: 2 sum_k I_M^L(S_{l_k}P; s/l_k) <= 2 alpha ln(r/s) + C. Average over ln r in an interval of length M ln 2, divide by ln R, R -> inf (Fatou), then L -> inf. []

**Lemma 12 (free field, digits only).** Q free, alpha < 1: I_M(Q) >= alpha M ln 2 - C(alpha).
Proof. y = 2^{-M}. From psi form Y = Poisson smoothing at height y plus independent noise of spectrum (1-e^{-2|w|y})/(g|w|). Its noise has spectrum 1/(g|w|), its signal is the smoothed step h_a. hbar = int_0^1h_ada, g_a = h_a - hbar, P_* the law with signal hbar. In the form g|w|
 (g_a,g_b) = 2 alpha Re int_0^inf(dw/w)e^{-2wy}(e^{iwa}-m(w))conj(e^{iwb}-m(w)), m(w) = int_0^1e^{iwa}da,
 and |(g_a,g_b) - 2 alpha ln(1/max(|a-b|,y))| <= C. I(a;Y) = E_aD(P_a||P_*) - D(Pbar||P_*). The first term is (1/2)E||g_a||^2 >= alpha M ln 2 - C. The second is E[Z ln Z] <= (p-1)^{-1}ln E Z^p, Z = int_0^1exp(X_a-Var X_a/2)da, Cov X = (g_a,g_b).
 *E Z^p <= C for 1 < p < min(2,1/alpha).* By Kahane (F(x) = x^p, p > 1; Riemann sums for the integral over a, Fatou; the new covariance is larger for all pairs) replace the covariance by C + 2 alpha ln_+(1/|a-b|) cut at y, a sum of a constant and independent layers j <= M of range 2^{-j} and variance 2 alpha ln 2 + O(2^{-j}). Given the layers up to j, the increments of Z_{j+1} over alternate intervals of length 2^{-j} are independent with mean 0. von Bahr-Esseen and (int_Bf)^p <= |B|^{p-1}int_Bf^p:
 E|Z_{j+1}-Z_j|^p <= C 2^{-j(p-1)}2^{j alpha p(p-1)} = C 2^{-j(p-1)(1-alpha p)}, summable.
 *Finer digits.* I(a;Y|d) <= C, since signals within a cell of length y differ by bounded energy. So I(d;psi) >= I(d;Y) >= alpha M ln 2 - C. []

**Lemma 13 (decoding).** Q in M_line, 0 < alpha < 1: liminf_M I_M(Q)/(M ln 2) >= m(x<1) + alpha m(x=1).
Proof. *x_inf is known.* It is computed from psi in windows far to the left. On the line psi - phi is constant there; for the harmonic extension this holds up to O(y/distance), which vanishes in the limit defining x_inf. So x_inf is a function of psi, independent of a, and I(d;psi) = I(d;psi|x_inf). For x = 1 use Lemma 12.
 *x < 1, digit j.* Given the earlier digits a is uniform in a cell of length l = 2^{-(j-1)}. y << lam << l. S = average of e^{i sqrt(alpha)H^psi(.+iy)} over a window of length lam ending lam to the left of the midpoint, S' over a window of length l ending lam to the left of the cell. Without the step S conj(S') -> (1-x)/2 > 0 in probability as y/lam -> 0 (Lemma 8; unequal lengths are allowed). A step at distance >= lam from the windows multiplies e^{i sqrt(alpha)H} by exp(2 pi i sqrt(alpha)) + O(y/lam) to its right and 1 + O(y/lam) to its left. **0 < sqrt(alpha) < 1, so exp(2 pi i sqrt(alpha)) != 1**: S conj(S') is near (1-x)/2 or near exp(+-2 pi i sqrt(alpha))(1-x)/2, and arg tells on which side of the midpoint a lies. The error probability is e(x) = O(lam/l) + o(1). It does not depend on j, because P_x on the line is scale invariant and lam/l, y/lam are the same for all j.
 By Fano's inequality digit j gives at least ln 2 - h(e) with h(e) the binary entropy, so liminf I_M(P_x)/(M ln 2) >= 1 - h(e)/ln 2. Let y/lam -> 0, then lam/l -> 0: the limit is 1 for every fixed x < 1. Fatou in x. []

**11.3 alpha < 1.** Lemmas 11, 13, Proposition 10, Fatou in M: int[m_Q(x<1) + alpha m_Q(x=1)]dnu <= alpha. Since m_Q(x<1)+m_Q(x=1) = 1, m_Q = delta_1: nu is concentrated on the free field.

**11.4 alpha > 1.** By Ginibre drop all J_k except J_1 (this raises mu and V2). Apply 11.2 to psi = 2pi int rho with alpha' = 1/alpha: a unit charge is a 2pi step, (11.2) is (11.1) at alpha', and psi has m with x -> -x, by the following passage from phi to psi.
 *Passage to the dual field.* sigma = G rho gives psi(f) = sigma(f~_l) with f~_l^(w) = c_0 i alpha sgn(w)(1+|w|/(Omega l))f^(w) in units of l, |c_0| = 1. (1.2) determines all moments of sigma from those of phi. By 1.4 E_gas cosh sigma(f) <= e^{(1/2)<f,Gf>}, so sigma is sub-Gaussian with the free form, uniformly.
 - *Capacitance:* since (1+|w|/(Omega l)) times the capacitive factor of G is 1, the variance proxy of psi(f) is at most C alpha int(1+|w|/(Omega l))|f^|^2dw/|w|; the difference from f~_inf has H^{-1/2} norm O(1/(Omega l)) -> 0.
 - *Hilbert transform:* f~_inf is not of compact support, but lies in H^{-1/2} and is approximated there by smooth compactly supported functions of mean zero; the error is uniform in l by the same bound.
 - *Circles (for Theorem C):* the multiplier acts on the frequencies 2 pi n l/beta'. For fixed smooth f with mean zero the circle H^{-1/2} norms are Riemann sums converging to the line norms as beta'/l -> inf, so the same compactly supported approximation works uniformly.
 - *Tightness:* the spectrum of psi is at most C(1+1/|w|), so psi(l.) modulo constants is tight in H^{-2} on compact sets.
 So if phi(l.) converges in law, all moments of sigma(f~_l), and hence the law of psi(l.), converge. **Proposition 10 for phi thus gives psi in M_line(1/alpha), nu-almost surely,** with x -> -x (end of Section 7). So x = -1: nu is concentrated on phi = const.

**11.5 Averages.** For smooth f, Var_{S_lP}phi(f) = (1/pi)int_0^inf mu(w/l)|f^(w)|^2dw/(gw) up to the capacitance. Averaging over ln l gives the log average of mu times the free variance, up to O(1/ln R). So the averages tend to 1 and 0, uniformly over limit states, as P^(k), R_k were arbitrary.

**11.6 Every tau.** By reflection positivity the covariance is convex on (0,beta') and symmetric, so V2 is concave and nondecreasing on [0,beta'/2], and at beta = inf. V2(tau) = (4/alpha)int_0^inf mu(w)(1-cos w tau)dw/w, mu <= min(1,Omega/w).
 alpha > 1: V2(tau) <= mean over [tau,2tau] <= (4/alpha)[C + 2int_{1/tau}^1 mu dw/w] = o(ln tau).
 alpha < 1: V2(tau) >= mean over [tau/2,tau] >= (4/alpha)(1-C/q)int_{q/tau}^1 mu dw/w; tau -> inf, then q -> inf. Upper bound: the free value. []

**11.7 Theorem C: every beta >= 8R.** Suppose it fails: there are R_k -> inf and beta'_k >= 8R_k with averages staying away from m. Run the proof with P^(k) = P_{beta'_k}. Since beta'_k >= 8R_k -> inf, beta_0/beta'_k -> 0, and no restriction to a compact set of beta_0/beta' is needed.
 - Sections 1-3 hold on circles. Lemma 4(a') and Lemma 5A give Proposition 10 for these laws: nu(M_line) = 1.
 - Budgets: (11.1) and (11.2) hold for beta' >= 8r, uniformly. In Lemma 11 take r = R_k 2^{-u}, u uniform in [0,M]. Use only blocks with Ll <= r; the others are O(ln L) in number. Fatou needs only that S_lP^(k) -> Q in law on [-L,L]. So int I_M dnu <= alpha M ln 2 (alpha < 1), and likewise for psi at 1/alpha.
 - Lemmas 12, 13 concern nu, that is laws on the line. So 11.3 and 11.4 hold and nu is concentrated on one point.
 - 11.5 with sums: Var phi(f(./l)) is a sum over w_n with the same weights; averaging over ln l in [0,ln R_k] gives (1/ln R_k)sum(2 pi/beta')mu(w_n)/w_n over 1/R_k <= w_n <= 1, up to O(1/ln R_k), as the spacing is 2 pi/beta' <= (pi/4)/R_k. This tends to m: contradiction.
 - V2: for alpha > 1 use the average with R = tau; for alpha < 1 with R = tau/q, q fixed, then q -> inf (beta' >= 8 tau >= 8R in both cases). 11.6 uses V2 on [tau/2,2tau], inside [0,beta'/2] for beta' >= 8 tau, where it is concave and nondecreasing.
 With w_c: the comparisons of Section 12 are made at fixed beta. []

**11.8 Where the hypotheses enter.** alpha = 1: the phase in Lemma 13 is 1. J_k >= 0: only in (ii), through 1.4, (11.2) and Ginibre. J_1 > 0: (11.2), whose constant 2 ln(1+2/(sJ_1)) diverges as J_1 -> 0. It is necessary for all 1 < alpha < 4, see the remark on the period in 0.2; at alpha = 4 with period pi the model is marginal. Locality of the junction: Section 2.

## 12. Bath cut-off, and what is not proved

**Finite cut-off (after #7988; J_k >= 0).**
- alpha < 1, every w_c > 0: K_c <= K, so mu_{w_c} >= mu mode by mode (Ginibre); mu <= 1+|w|/w_c. []
- alpha > 1: if K_c >= (alpha''/2pi)|w| + C''w^2 for some alpha'' > 1, C'' > 0, Ginibre and Theorem B at (alpha'',C'') give the claim. With u = |w|/w_c this needs 2 pi Cw_c > max_u[alpha''(1+u)-alpha]/(u(1+u)). As alpha'' -> 1 the maximum of (u-(alpha-1))/(u(1+u)) is at u = alpha-1+sqrt(alpha(alpha-1)) and equals (sqrt(alpha)-sqrt(alpha-1))^2. Since 2 pi C = pi/(4E_C): **w_c > (4E_C/pi)(sqrt(alpha)-sqrt(alpha-1))^2.** []
- **Priority.** Both items are in Physics Commons #7988 (H. Sun, posted 25 December 2026, 20:49 UTC), Theorem 3: the kernel sandwich, Ginibre, alpha < 1 for every w_c, and for alpha > 1 the condition w_c > (alpha E/pi)(1-sqrt(1-1/alpha))^2 with E = 4E_C, conditional on w_c = infinity. It is the same condition, since alpha(1-sqrt(1-1/alpha))^2 = (sqrt(alpha)-sqrt(alpha-1))^2. **The corollary is therefore taken from #7988; neither independence nor priority is claimed.**
- **The last restriction is not removed.** Attempt 1: the condition is optimal for a direct comparison of kernels. Attempt 2: for smaller w_c, 1/K_c <= 1/K'' + a smooth covariance of finite variance; absorbing this noise into the potential leaves a potential on separated time arcs, to which Section 2 does not apply.

**Not proved.** Convergence of mu(w) at each frequency; a rate (Prop. 10 uses compactness); boundedness of V2 for 1 < alpha < 2 (only o(ln tau)); alpha = 1; alpha > 1 with coefficients of both signs (HEURISTIC: for 1 < alpha < 4 the statement should then be false on a set of codimension one. Between a symmetric double well centred at 0 and one centred at pi the renormalised first harmonic changes sign, and where it vanishes only harmonics as in the case of period pi are left, for which the average is 1. So the sign condition is probably not merely technical); finite w_c for potentials with signs; less regular U in (i).

## 13. Relation to earlier work
I opened the relevant parts of every source below, unless marked "not opened". Published versions of arXiv papers were not compared.
- **Prediction.** A. Schmid, Phys. Rev. Lett. 51, 1506 (1983) (not opened); S. A. Bulgadaev, JETP Lett. 39, 315 (1984) (not opened; volume and page from Canli's list).
- **A. Canli**, "The resistively shunted Josephson junction at every Josephson energy: no superconductor above the resistance quantum, no insulator below it", version 1, 24 December 2026, https://github.com/arhancanli/physics-papers/tree/main/schmid-transition (unrefereed; its author states that the proofs were made by AI systems and that no human specialist has checked them). For the cosine potential, every E_J, E_C > 0 and every 0 < w_c <= infinity he proves, at each low Matsubara frequency and uniformly in the temperature:
  - alpha >= 2: the phase is localised, <(phi_t-phi_s)^2> <= B, and mu(w) = O(|w|);
  - alpha <= 1/2: mu(w) >= 1-B|w|^{1/2}, and V2 = (4/alpha)ln tau + O(1);
  - 1/2 < alpha < 1: mu(w) >= c(alpha) > 0 at every low frequency, so no superconductor;
  - 1 < alpha < 2: a smoothed increment of the phase has variance below the free value by c(alpha) > 0, so no insulator, on average over a window of frequencies.
  In the ranges alpha <= 1/2 and alpha >= 2 his results are stronger than Theorem B and have no condition on w_c. **For the cosine potential Theorems B and C are new, with respect to his paper, only for 1/2 < alpha < 2**, where he leaves a state in between open. The proof here does not use his.
- **Physics Commons #7988** (H. Sun, 25 December 2026, unrefereed): the finite cut-off, Section 12; monotonicity of <|phi_n|^2> in the kernel (Theorem 2).
- **Companion text of this project** (main-theorem.md): cosine potential, pointwise in w, every w_c, by another route, partly after Canli. For that potential it claims more than Theorem B. Theorem B adds the other potentials and a separate proof.
- **The conclusion is an old belief.** Affleck, Oshikawa, Saleur (cond-mat/0009084; Nucl. Phys. B 594, 535 (2001)): for one free boson "it is widely believed that only D and N phases generally occur"; later, "Even the case of the free boson c = 1 is not fully understood yet". Yi and Kane (cond-mat/9602099; Phys. Rev. B 57, R5579 (1998)): in one dimension "either the small or the large barrier limit is stable, but not both. There are two phases". The argument is one of stability; it does not exclude further fixed points.
- **Paris, Giacomelli, Daviet, Ciuti, Dupuis, Mora** (arXiv:2407.01699v2; Phys. Rev. B 111, 064509 (2025)) announce a "rigorous non-perturbative proof" that the line is at R_Q for all E_J/E_C. The content is: the beta function, computed to third order in E_J and second order in alpha - 1, vanishes at alpha = 1; a conformal fermionic model is identified for the low energies at alpha = 1; its spectrum agrees with exact diagonalisation. They say that the earlier CFT argument rested on two assumptions, (i) conformal invariance at low energy and (ii) that the identified CFT is the right one although the flow cannot be followed from the original model, and that their numerical confirmation "bridges this gap". The authors thus support (i) and (ii) numerically and conclude that the line separates an insulating from a superconducting phase. It is a physics-level argument, not a derivation of (i) and (ii) from the model, and it has no separate argument against a third phase with 0 < mu < 1 at alpha != 1 beyond perturbation theory.
- **Numerical support.** N. Paris, O. Bouverot-Dupuis, C. Mora, arXiv:2611.14637 (2026), Monte Carlo on the integer chain; F. G. Capone et al., Phys. Rev. Lett. 137, 087101 (2026), arXiv:2603.16227. Both support the line alpha = 1; neither is a proof (read in part).
- **Contrary results.** K. Masuki, H. Sudo, M. Oshikawa, Y. Ashida (arXiv:2111.13710v3; Phys. Rev. Lett. 129, 087001 (2022)) find by numerical and functional renormalisation that the insulating phase "is strongly suppressed to the deep charge regime", while the system "is always superconducting in the transmon regime". This was criticised by T. Sepulcre et al., Phys. Rev. Lett. 131, 199701 (2023) (not opened), and defended in the reply, arXiv:2210.10361; ibid. 199702. C. Altimiras, D. Esteve, C. Girit, H. le Sueur, P. Joyez (arXiv:2312.14754v5) conclude that the transition "cannot exist" and that for a finite cut-off w_c > 0 and R < infinity the ground state of their action "is localized for all parameters". They argue that this remains so for w_c -> infinity, and they stress the role of the cut-off. For the model of Section 0 and the logarithmic average of mu, Theorems B, B' and C at alpha < 1 exclude a superconducting response for every E_J/E_C and every w_c (J_k >= 0 when w_c is finite). We have not compared the circuit models and observables of these papers with ours in detail. Altimiras et al. also use <cos phi> > 0 as a sign of superconductivity; that quantity is not addressed here.
- **Classification of the c = 1 boundary states: Friedan's.** D. Friedan, "The space of conformal boundary conditions for the c = 1 Gaussian model", unpublished note of 5 May 1999 on work of 1993, http://www.physics.rutgers.edu/~friedan/papers/boundary_c=1_1999.pdf. For irrational radius the space B of boundary conditions lies over the interval [-1,1], and the neutral primary fields generate the algebra of Legendre polynomials on it; his +1 is Dirichlet, our x = -1. "The space of conformal boundary states can now be described as the space of measures on B". So the interval, the Legendre coefficients of 7.3 and **the description as a mixture over x are his; no novelty is claimed for them.** The note is a summary; its abstract says that reconstructing the proofs would need more work.
  - Janik (hep-th/0109021; Nucl. Phys. B 618, 675 (2001)): circle of irrational radius, the family constructed and fixed by sewing conditions.
  - Gaberdiel, Recknagel (hep-th/0108238; JHEP 11 (2001) 016): rational radius, family SU(2)/(Z_M x Z_N), with "strong arguments" that, together with the Dirichlet and Neumann states, these are all the fundamental ones; also the Legendre form at irrational radius, with reference to Friedan.
  - Gannon, Rayhaun (arXiv:2606.05279, Section 4.6): the corresponding topological *lines* of the u(1) chiral algebra, L_a with |a| < 1 and M_lambda (Claim 4.8), graded by t = 2|a|^2-1 in [-1,1]; they remark that folding turns the lines into boundary conditions of the non-compact boson. They apply theorems "outside their naive regime of validity" and expect that this can be made rigorous.
  - Choi, Lam, Rayhaun (arXiv:2610.40818) "completely classify" the unitary conformal boundaries of the non-compact boson: Dirichlet, or a disc of generalised Neumann conditions N_a, |a| < 1. Our P_x corresponds to |a|^2 = (1-x)/2, so mu = 1-|a|^2 (my reading: N_0 is Neumann, x = 1, and the rim is the Dirichlet lattice, x = -1). Their remote-detectability criterion is "not yet mathematically crisp enough to be stated as a conjecture".
  - What Section 7 adds is only a proof for probability laws, from (6.2) and moment bounds, without operator products or a sewing axiom.
- **g-factor.** In Choi et al. the generalised Neumann conditions have infinite g. The entropy s here has the zero mode of phi modulo 2pi and is finite; the two must not be confused.
- **Entropy decreases:** conjectured by Affleck and Ludwig (Phys. Rev. Lett. 67, 161 (1991), not opened); known at physics level, Friedan, Konechny (hep-th/0312197; Phys. Rev. Lett. 93, 030402 (2004)), general gradient formula. They leave the lower bound open; partial results in "Infrared properties of boundaries in 1-d quantum systems", hep-th/0512023 (J. Stat. Mech. (2006) P03014). **Lower bound:** Friedan, Konechny, Schmidt-Colinet (Phys. Rev. Lett. 109, 140402 (2012), not opened), at conformal points under conditions on the bulk; Kusuki (arXiv:2612.21074), physics level, for compact unitary bulk theories; the approach to an infrared fixed point stays open there. The bulk boson of the junction is non-compact, so that result does not apply as stated. Lemmas 1-3 prove both facts for this model, at C > 0, by other means.
- **Cost against information (Section 11):** the ancestor is the energy-entropy argument of Thouless, made rigorous for the 1/n^2 Ising chain by B. Simon and A. D. Sokal, J. Stat. Phys. 25, 679 (1981).
- **Not found in our literature search:** a proof of Theorem B for 1/2 < alpha < 2, the combination "entropy plus classification excludes a third phase", and the exclusion by information cost against the phase exp(2 pi i sqrt(alpha)). A search cannot prove absence.
