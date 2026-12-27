# The Schmid transition of the resistively shunted junction: full proof

## 0. Result, status, credits

**Model.** alpha = R_Q/R, R_Q = h/4e^2. A path phi is a continuous real function on the circle of length L = beta (hbar = 1). Its weight is
 exp( -(1/2L) sum_w A(w)|phi_w|^2 + g int_0^L cos phi_t dt ), A(w) = (alpha/2pi)|w|/(1+|w|/w_c) + M w^2,
g = E_J > 0, M = 1/(8E_C) > 0, 0 < w_c <= infinity, w in (2pi/L)Z, phi_w = int phi_t e^{-iwt}dt. The mean of phi is uniform over a period. Here **E_C = e^2/2C**, with the charge e of one electron, so M = C/4e^2 and the capacitance term is int (phi_t')^2dt/(16E_C). Put
 P(w) = <|phi_w|^2>/L, r(w) = Z(iw)/R = (alpha/2pi)|w|P(w), w != 0.

**Main Theorem.** Fix g, M > 0 and 0 < w_c <= infinity.
- alpha > 1: sup{ r(w) : L > 0, w in (2pi/L)Z, 0 < w <= w_0 } -> 0 as w_0 -> 0.
- alpha < 1: inf{ r(w) : the same set } -> 1 as w_0 -> 0, and r(w) <= 1 + w/w_c.

The bound is uniform over all beta with w in (2pi/beta)Z, the lowest Matsubara frequency included. No rate is given. **alpha = 1 is not covered.**

**Status.** The proofs were written by AI systems (see ../README.md for who did and checked what). They have been refereed by other AI systems only; no human expert has checked them. The Main Theorem is also proved in Lean 4 (../lean/); that proof follows this text in outline but not step by step (../lean/GAPS.md).

**Credits.** A. Canli, "The resistively shunted Josephson junction at every Josephson energy: no superconductor above the resistance quantum, no insulator below it", version 1, 24 December 2026, https://github.com/arhancanli/physics-papers/tree/main/schmid-transition (unrefereed; its author states that the proofs were made by AI systems and not checked by a specialist).
- *Taken from it,* in the numbering of the present text: the charge representation (1.1)-(1.2); Lemma 1.1 and the Hilbert inequality after it; the form of Lemma 2.1 for covariances and Villain functions; the order (2.1) and Lemma 2.2; Lemmas 3.1-3.4; the reduction in Proposition 4.1; Lemmas 9.1(a), (c), 9.2, 9.3 and the kernel estimates in 9.1(b); the comparison step of Theorem 9.4; steps 1 and 2 of Theorem 9.5, that is the pins and the reading of the winding numbers as charges at 1/alpha; the use of the monotonicity of P to pass from averages to single frequencies; the duality in 10(c). (His Lemmas 5.1, 5.2, 6.2, 7.1, 10.1-10.3, 14.1, Corollary 10.4, Proposition 15.1(i) and Sections 5, 8, 9, 12, 13.)
- *Changed:* charged tests throughout, with the extended zero-mode vector; Lemma 1.1 derived by cutting the series; the smooth kernel K and estimate (3.3); a shorter proof that T > 0; the range 0 < d < 1 instead of 1/2 <= d < 1; Proposition 4.1 stated for general families; the Moebius coordinate in 9.1(b).
- *Licence:* the adapted passages are used under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/), with the changes listed.

His theorems settle alpha >= 2 and alpha <= 1/2 and exclude the wrong phase for all alpha != 1 (for alpha > 1 on average over a window of frequencies); the last statement is not used here. All that is used is proved again here. J. Ginibre, Commun. Math. Phys. 16, 310 (1970): the inequality behind Lemma 2.1; the version for charged tests is proved here. New here: the reference ring and its limit state (Sections 4-6); the charge-one sector, the constancy of the limit state and the arrangement of Section 9.

**Related work.** "Not read" means that neither the author nor the literature search had the text.
- *The prediction:* A. Schmid, Phys. Rev. Lett. 51, 1506 (1983); S. A. Bulgadaev, JETP Lett. 39, 315 (1984) (Russian original: Pis'ma Zh. Eksp. Teor. Fiz. 39, 264) (neither read).
- *Same conclusion, other means:* N. Paris et al., Phys. Rev. B 111, 064509 (2025), announce a "rigorous non-perturbative proof" that the line is at R_Q for all E_J/E_C. It rests on the beta function to third order in E_J, an identified conformal theory at alpha = 1 and the agreement of its spectrum with exact diagonalisation. It is not a derivation with error bounds.
- *Numerical support:* N. Paris, O. Bouverot-Dupuis, C. Mora, arXiv:2611.14637 (2026), Monte Carlo on the integer chain; F. G. Capone et al., Phys. Rev. Lett. 137, 087101 (2026), arXiv:2603.16227. Both support the line alpha = 1; neither is a proof (read in part).
- *Contrary results:* K. Masuki et al., Phys. Rev. Lett. 129, 087001 (2022), find by numerical and functional renormalisation that the insulating phase "is strongly suppressed to the deep charge regime" and that the system "is always superconducting in the transmon regime". This was criticised by T. Sepulcre et al., Phys. Rev. Lett. 131, 199701 (2023), and defended in the reply, 199702. C. Altimiras et al., arXiv:2312.14754v5, conclude that the transition "cannot exist" and that, for w_c > 0 and R < infinity, "the ground state of the action ... is localized for all parameters". For the model of this section and the quantity r(w), the Main Theorem at alpha < 1 excludes a superconducting response at every E_J/E_C and every w_c. We have not compared the circuit models and observables of these papers with ours in detail; Altimiras et al. also study the coherence <cos phi>, which is positive on both sides of the transition and is not addressed here.
- *Closest strategy to Section 7:* Baverez-Jego, arXiv:2407.09080, "The CFT of SLE loop measures and the Kontsevich-Suhov conjecture", prove with Virasoro representations that the measure on loops with the conformal restriction property is unique up to a factor for each central charge c <= 1; it is the SLE_kappa loop measure, 0 < kappa <= 4 (Theorem 1.3; abstract and introduction read). Irreducibility at c = 1: V. G. Kac, Lect. Notes Phys. 94, 441 (1979); B. L. Feigin, D. B. Fuchs, Funct. Anal. Appl. 16, 114 (1982) (neither read).
- *The integer chain:* Kjaer-Hilhorst, J. Stat. Phys. 28, 621 (1982), duality and logarithmic growth at the self-dual point (not read; known through citing papers). Frohlich-Zegarlinski, J. Stat. Phys. 63, 455 (1991), localisation at low temperature (not read; through citing papers). Marchetti, J. Stat. Phys. 66, 1319 (1992), smooth phase at inverse temperature beta > 1, according to its title (not read; we do not know its conditions on the couplings). C. Garban, arXiv:2312.04536, Gaussian limit with unchanged coefficient at high temperature (abstract read). Physics Commons #5604 (F.-Y. Kuang) and #5940, 23 December 2026: for the chain with Dirichlet conditions the threshold lies between alpha = 1 and alpha = 2, ends included (unrefereed). **So no claim of novelty is made for 10(c).**
- *Energy against entropy in the 1/r^2 Ising chain:* Simon-Sokal, J. Stat. Phys. 25, 679 (1981) (read in full by the literature search; not used here).
- The literature search found no earlier proof of the Main Theorem for 1/2 < alpha < 2. It is not exhaustive.

**Textbook facts used without proof.** (F1) Kac determinant at c = 1: the Verma module (1,h) is irreducible unless h = j^2/4 with an integer j. (F2) A function f, not identically 0, is a complete Bernstein function if and only if 1/f is a Stieltjes function (R. L. Schilling, R. Song, Z. Vondracek, Bernstein Functions, 2nd ed., de Gruyter 2012, Thm 7.3). (F3) Let G be continuous on an open interval (a,b) and sum c_ic_jG(t_i+t_j) >= 0 for all finite families of real c_i and t_i in (a/2,b/2). Then G(t) = int e^{-pt}dnu(p) on (a,b), nu >= 0 a measure on the real line (D. V. Widder, Bull. Amer. Math. Soc. 40, 321 (1934)). (F4) Theorems of Kolmogorov (extension), Levy, Vitali, Arzela-Ascoli.

**Plan.** d = 1/alpha for alpha > 1, d = alpha for alpha < 1; always 0 < d < 1.
1. At large scale a junction fluctuates at most as much as one fixed ring of N sites, up to C/N (Sections 2-4, 9).
2. The ring has a limit state P_* as N -> infinity, covariant under all smooth maps of the circle (5, 6).
3. In P_* the average of e^{i phi(v)} is one number c > 0 for all v of charge one. So the path is constant with probability >= c (7).
4. A slightly larger alpha on the low modes removes all other paths: in the limit the ring does not fluctuate at all (8).
5. For alpha < 1 the winding numbers of the phase form such a ring with 1/alpha (9).

**Notation.** T = R/Z, theta = 2 pi x, e_m(x) = e^{im theta}. Lam(x) = -log|2 sin pi x|. On Z/N: C_N(0) = 1, C_N(r) = -log((N/pi)sin(pi|r|/N)); so C_N(i-j) = Lam((i-j)/N)+log(2pi/N) for i != j. |u| is the Euclidean norm; "neutral" = total charge zero. (H)_K for a sequence f: f_m^2 <= K f_{m-1}f_{m+1} for all m. **All rings that serve as upper bounds have N >= 4.** M is the mass in Sections 0, 9, 10 and a number of cells in Sections 3-6; in Section 9 the number of cells is M_*.

## 1. Charges

**Families with a zero mode.** Let I be a finite index set: sites x, and one extra index * for a test variable Y. Fix the **extended zero-mode vector** e with e_x = 1 at the sites and e_* = v_0, the total charge of the test. A symmetric matrix C on I is given with u.Cu >= 0 for u.e = 0 (such u are called neutral). Put C_rho = C + rho^{-1} + rho^2 ee^T, positive definite for large rho; averages are limits rho -> infinity.
**Site functions.** f(X) = sum_m f_me^{imX}, f_m = f_{-m} >= 0, f_0 > 0, sum(1+m^2)f_m < infinity; the weight is prod_xf^{(x)}(X_x). Examples: e^{lambda cos X}; Villain, h^Q_m = Q^{m^2}, 0 < Q < 1. **Pinned variables** (X_x in 2 pi Z) are not site functions in this sense, as f_m = 1 is not summable. They occur only as limits lambda -> infinity of e^{lambda cos X}/I_0(lambda), and only in Lemma 2.1, never in Lemma 2.2.
**Representation.** From E e^{iu.X} = e^{-u.C_rho u/2}: for rho -> infinity only u = (q,1) with sum q = -v_0 survives. So for v_0 in Z and Y = v.X
 <cos Y> = N(v)/N(0), N(v) = sum_{q integer, sum q = -v_0} prod_xf_{q_x} e^{-(q+v).C(q+v)/2}. (1.1)
If all f_m > 0 then N(v) > 0. For neutral v
 <(v.X)^2> = v.Cv - <(v.Cq)^2>_q, <e^{v.X}> = e^{v.Cv/2}<cos(q.Cv)>_q <= e^{v.Cv/2}, (1.2)
< >_q being the probability measure with the weights of N(0). If Y contains a summand xi independent of all variables that carry a potential, <cos Y> has the exact factor e^{-Var(xi)/2}.
**Continuous time.** Replace int cos phi_t dt by a Riemann sum with p points per cell. Then the variables phi_t at the points, together with Y = int v phi, form a finite family as above. As p -> infinity at fixed L the averages of cos Y and Y^2 converge: paths are continuous (M > 0), the weights lie in [e^{-gL},e^{gL}], and Gaussian moments dominate. All bounds below are uniform in p. Charges are measures mu = sum of +-delta_t.

**Lemma 1.1 (Canli).** C_N(k) := sum_rC_N(r)e^{-ikr}, k = 2 pi n/N != 0, nu = |n|/N <= 1/2:
 C_N(k) = 1-log 2pi-gamma-(psi(nu)+psi(1-nu))/2 >= 1-log(pi/2) > 1/2, |C_N(k)-pi/|k|| <= C.
*Proof.* For r != 0, C_N(r) = log(2pi/N)+sum_{m>=1}cos(2 pi mr/N)/m; cut the series at m <= NJ. Summing over r != 0 against e^{-ikr} gives
 1 - log(2pi/N) + (1/2)sum_{0<=j<J}[1/(j+nu)+1/(j+1-nu)] - sum_{m<=NJ}1/m,
and sum_{j<J}1/(j+nu) = log J - psi(nu)+o(1), sum_{m<=NJ}1/m = log(NJ)+gamma+o(1). J -> infinity gives the formula. psi is concave, so the expression is convex in nu and symmetric about 1/2, where psi(1/2) = -gamma-2log 2. Last claim: psi(nu) = psi(1+nu)-1/nu. []
**Hilbert inequality.** The circulant matrix with entries (pi/N)cot(pi r/N), r != 0, has eigenvalues of modulus (pi/N)|N-2n| (0 < n < N) or 0: norm <= pi. The same for submatrices.

## 2. Two inequalities, for charged tests

**Lemma 2.1 (Ginibre; for covariances and Villain functions Canli).** Family as in Section 1, v_0 in Z arbitrary, all potentials e^{lambda cos} or Villain, or limits lambda -> infinity of such models. <cos Y> does not increase if (a) some lambda or some Q is lowered or a potential is dropped, or (b) C is replaced by C' with u.(C'-C)u >= 0 for all real u = (q,c) with **sum q + c v_0 = 0**. If v_0 = 0, <Y^2> does not decrease.
*Proof.* First let C be positive definite, weight exp(sum_jl_jcos(m_j.X)), l_j >= 0. Then Cov(cos m.X,cos n.X) >= 0 for all real vectors m, n: take a copy X', a = (X+X')/sqrt2, b = (X-X')/sqrt2, again two independent copies. cos m.X-cos m.X' = -2 sin(m.a/sqrt2)sin(m.b/sqrt2), cos m.X+cos m.X' = 2 cos(m.a/sqrt2)cos(m.b/sqrt2). Expanding the exponential, twice the covariance times the squared normalisation is a sum with positive coefficients of terms E[Pi(a)Pi(b)] = E[Pi(a)]^2.
(a) d<cos Y>/d lambda is such a covariance. (b) Along a path of positive definite matrices with dC_s/ds = D >= 0 the log density changes at the rate X.GX/2+const, G = C_s^{-1}DC_s^{-1} >= 0, a sum of squares (u.X)^2; and Cov(cos Y,(u.X)^2) <= 0, as (u.X)^2 = lim 2(1-cos(eps u.X))/eps^2. No neutrality of Y is used. If D = C'-C is >= 0 only on e^perp, then for each eps' > 0 there is s with D+eps'+s^2ee^T >= 0 (compactness of the unit sphere). The term s^2ee^T has the form of the zero mode and only enlarges rho. Let rho -> infinity, then eps' -> 0.
Villain: Q^{m^2} = E e^{imY'}, Var Y' = 2log(1/Q). So h^Q(X_x) is the limit lambda -> infinity of E' e^{lambda cos(X_x+Y'_x)}/I_0(lambda), Y'_x independent; the coefficients I_m(lambda)Q^{m^2}/I_0(lambda) are <= Q^{m^2}, so the averages (1.1) converge by dominated convergence. Lowering Q raises the covariance of Y'_x. Second moments: replace Y by eps Y at finite rho, divide by eps^2. []

**Order.** For f with all f_m > 0 let rho_l(f) = sup_mf_m/(f_{m-l}f_{m+l})^{1/2}. **f > h** ("f dominates h") means 2 sum_{l>=1}h_lrho_l(f) <= h_0. Since under (H)_K the sequence log f_m+(m^2/2)log K is convex,
 (H)_K implies rho_l(f) <= K^{l^2/2}. (2.1)

**Lemma 2.2 (compare; Canli).** Family as in Section 1, any C, any v_0 in Z. If f^{(x)} > h^{(x)} at **every** site with a potential, then <cos Y>_f >= <cos Y>_h; for v_0 = 0 also <Y^2>_f <= <Y^2>_h.
*Proof.* Finite rho, a, b as before. At one site
 f((a+b)/sqrt2)h((a-b)/sqrt2) = sum_{p,q}T_{pq}e^{i(pa+qb)/sqrt2}, T_{m+l,m-l} = f_mh_l, other entries 0.
T is real, symmetric (h even), commutes with p -> -p, and is >= 0: for real finite w, by Cauchy-Schwarz,
 |sum_{l != 0}sum_mh_lf_mw_{m+l}w_{m-l}| <= sum_{l != 0}h_lrho_{|l|}sum_m(f_{m+l}f_{m-l})^{1/2}|w_{m+l}w_{m-l}| <= 2sum_{l>=1}h_lrho_l sum_mf_mw_m^2 <= h_0sum_mf_mw_m^2.
So T_{pq}(f_pf_q)^{-1/2} is a bounded operator on l^2(Z) with spectrum in [0,2h_0], and its square root commutes with the reflection. Expanding the square root in an orthonormal basis of real even and real odd sequences,
 f(..)h(..) = sum_nc_n(a)c_n(b) - sum_ns_n(a)s_n(b), c_n even, s_n odd, real,
the sign coming from i^2; absolute convergence by Cauchy-Schwarz, since at b = -a the right side is sum c_n(a)^2+sum s_n(a)^2 <= 2h_0sum f_p. Also cos Y(X)-cos Y(X') = -2 sin(Y(a)/sqrt2)sin(Y(b)/sqrt2), again of the form -s(a)s(b), for any real v. Multiply over all sites: each term of (cos Y(X)-cos Y(X'))prod f(X_x)h(X'_x) is (-1)^nu Pi(a)Pi(b), nu the number of odd factors. nu odd: E Pi(a) = 0. nu even: E[Pi(a)]^2 >= 0. So the expectation is >= 0; the normalisations are sums of positive terms. rho -> infinity. f(X) >= 0 is not needed, only f_m > 0 and f > h. []
*Warning.* The lemma is used on all sites at once. Potentials are dropped only while they are cosine or Villain (Lemma 2.1), never singly after some h_{z,A} (Section 3) has been introduced.

## 3. One change of scale (after Canli)
0 < d < 1. b is a multiple of 4, chosen in Lemma 3.3 from d alone; b_0 = b/2. "Universal" constants do not depend on b.

**Levels.** N_n = N >= 4, N_j = b^{n-j}N. Site i of level j+1 is the cell {bi,...,bi+b-1} of level j. Inner sites bi+y: y in B = {b/4,...,3b/4-1}, |B| = b_0, position s = (y+1/2)/b in (1/4,3/4). S_0: the sites of level 0 which are inner and whose ancestors at levels < n are all inner. u^{(j)}: sums of u over the cells of level j. For q on B
 |q|_*^2 = sum_{s,s'}(1+min(s,s'))q_sq_{s'} = Q^2+int_0^1U^2, Q = sum q_s, U(x) = sum_{s>x}q_s;
the same definition for measures on [0,1). Summation by parts, x_0 left of the support: sum_sq_sk(s) = k(x_0)Q+int_{x_0}k'U. (3.1)

**Smooth kernels.** K(x,y) = sum K^_{mn}e_m(x)e_n(y), real symmetric on T^2, |K| := sum|K^_{mn}|(1+|m|)^4(1+|n|)^4, K_M := (K(i/M,j/M)), diagonal included. For neutral u on Z/M |u.K_Mu| <= C|K|u.C_Mu. (U_m = sum u_ie_m(i/M) is 0 for m = 0 mod M; otherwise |U_m|^2 <= C|m|u.C_Mu by Lemma 1.1, as the residue of m is not larger than |m|.) So there is a universal eps_0 <= 1 with C_M+K_M >= C_M/2 on neutral vectors for |K| <= eps_0.

**Lemma 3.1 (levels).** There are a universal c_4 and, for each b, a matrix Gamma >= 0 on B with Gamma 1 constant and Gamma_yy <= log b+c_4, and K_b, such that for all n, all N >= 4, all |K| <= 1 and all neutral u = q+r with q supported on S_0 (q, r need not be neutral separately)
 u.(C_{N_0}+K_{N_0})u <= u^{(n)}.(C_N+K_N)u^{(n)} + sum_{j<n}sum_iq^{(j)}|_i.Gamma q^{(j)}|_i + K_bsum_{j<n}|r^{(j)}|^2. (3.2)
*Proof.* q^{(1)} lives on the set S_0 of the shorter chain, so one step suffices. N_0 = bN_1, Lam~(t) = -log|(N_1/pi)sin(pi t/N_1)|. For x = bi+y, x' = bi'+y': C_{N_0}(x-x') = -log b+Lam~(i-i'+s-s') if x != x', and -log b+(1+log b) if x = x'. Constants drop out. The kernel of u.C_{N_0}u-u^{(1)}.C_{N_1}u^{(1)} is
 Lam~(i-i'+s-s')-Lam~(i-i') (i != i'); Lam~(s-s')-1 (i = i', s != s'); log b (x = x').
*q-q, i != i'.* Let rho >= 1 be the cyclic distance of the cells. Inner positions lie in (1/4,3/4), so the argument keeps a distance >= rho/2 from N_1Z, and there |Lam~''| <= C rho^{-2}, |Lam~'''| <= C rho^{-3}. The kernel is Lam~'(i-i')(s-s')+R, with R, its s- and s'-derivatives and its mixed derivative O(rho^{-2}). By (3.1) in both variables, base point 1/4, R contributes <= C sum_i|q_i|_*^2. The linear part is 2sum_{i != i'}Lam~'(i-i')xi_iQ_{i'}, xi_i = sum s q_s = int U_i, and is <= C sum|q_i|_*^2 by the Hilbert inequality.
*q-q, i = i'.* Let T(s,s') = log(1/|s-s'|), s != s', T(s,s) = 1+log b. The kernel is T plus Lam~(h)+log|h|-1, h = s-s' (value -1 at h = 0), smooth on |h| <= 1/2 uniformly in N_1 >= 4. By (3.1) the difference costs <= C|q_i|_*^2.
*K-part, q-q.* See (3.3) below: <= C|K|sum_i|q_i|_*^2, C universal.
*Terms with r.* For rho >= 2 the expansion holds for all positions in [0,1), and |r_i|_* <= Cb^{1/2}|r|_i|. For rho <= 1 there are finitely many entries per cell, each <= C(1+log b). K-part: r-r <= (C/N_1)(sum|r_x|)^2 <= Cb|r|^2, q-r similarly. On the finite set B |q| <= C_b|q|_*. So these terms are <= sum_i|q_i|_*^2+K_b|r|^2.
Thus one step costs at most sum_iq_i.Gamma_0q_i+K_b|r|^2 with Gamma_0 = T+kappa_1(1+min(s,s')), kappa_1 universal.
*T >= (1-log 2)1.* T depends on j = |y-y'| < b through t_0 = 1+log b, t_j = log(b/j) for 1 <= j <= b, t_j = 0 for j > b. The decrements D_j = t_j-t_{j+1} are 1, log 2, log(3/2), ..., log(b/(b-1)), 0, ...; they decrease strictly up to j = b. So c_n = D_{n-1}-D_n > 0 for 1 <= n <= b, and t_j = sum_{n=1}^bc_n(n-j)_+. Each matrix (n-|y-y'|)_+ = sum_{k in Z}1{k <= y < k+n}1{k <= y' < k+n} is a Gram matrix, hence >= 0, and for n = 1 it is the identity, with c_1 = 1-log 2. So Gamma_0 >= 0.
*Equal row sums.* p_y = b_0^{-1}sum_{y'}Gamma_0(y,y') lies between 0 and a universal constant, as sum_{y'}t_{|y-y'|} <= 1+log b+2sum_{j<=b_0}log(b/j) <= Cb_0. With its mean pbar let th_y = 1-(p_y-pbar), sum th = b_0, Gamma = Gamma_0+th th^T. Then Gamma >= Gamma_0, Gamma 1 = b_0(p+th) = b_0(1+pbar), Gamma_yy <= 1+log b+2kappa_1+C. []

**The error of K, in full.** *One step from ring N_{j} to ring N_{j+1}, q on inner sites, q_i its restriction to cell i.* The position of x = bi+y is (i+y/b)/N_{j+1} with y/b = s-1/(2b); its cell stands at i/N_{j+1}. For g in C^1(T), by (3.1) with the base point x_0 = 1/(2b) < 1/4, which corresponds to the point i/N_{j+1},
 |sum_yq_{bi+y}[g((i+y/b)/N_{j+1})-g(i/N_{j+1})]| <= C|g'|_inf|q_i|_*/N_{j+1}, |sum_yq_{bi+y}g| <= C|g|_{C^1}|q_i|_*.
Write K(x,x')-K(xbar,xbar') = [K(x,x')-K(xbar,x')]+[K(xbar,x')-K(xbar,xbar')] and apply the first bound in the changed variable, the second in the other:
 |sum_{x,x'}q_xq_{x'}(K(x,x')-K(xbar,xbar'))| <= (C|K|/N_{j+1})(sum_i|q_i|_*)^2 <= C|K|sum_i|q_i|_*^2, (3.3)
**since there are N_{j+1} cells.** The product (cell charge) x (cell moment) is included, because |q_i|_* contains the charge Q_i.
- *Noise at every level.* K_{N_0}-K_N is the telescoping sum of the n one-step differences, and step j is paid by the noise of level j. Noise of level 0 alone would not do.
- *Gamma depends on this estimate, once:* kappa_1 contains the constant of (3.3), so c_4 is larger than for K = 0, and the row sums are equalised after this change. c_4 is universal and valid for all |K| <= 1.
- *Order of choice, not circular:* c_4 universal; then b, A_*, z_*, Q_0 from d (below); then K with |K| <= eps_0; then N; then n.

**The family.** For 0 < z < 1, A >= 0 let h_{z,A}: h_m = z^{|m|}e^{-A(m^2-|m|)/2}. log h is concave, with second difference -2log(1/z) at 0 and -A elsewhere.
**Lemma 3.2.** Let f_m > 0 and f_{m-1}f_{m+1} >= e^{-A}f_m^2 for m >= 1. Then f > h_{z,A} if z <= (1/3)min(f_1/f_0,e^{-A/2}). In particular (H)_K gives f > h_{z,A} if A >= log K and z <= (1/3)min(K^{-1/2},e^{-A/2}).
*Proof.* Let e^{-ell} = min(f_1/f_0,e^{-A/2}), Delta_m the second difference of log f: Delta_0 >= -2ell, Delta_m >= -A >= -2ell. In log(f_{m-l}f_{m+l}/f_m^2) = sum_{|j|<l}(l-|j|)Delta_{m+j} the weights sum to l^2 and Delta_0 has weight <= l. So this is >= -A(l^2-l)-2ell l; rho_l <= e^{A(l^2-l)/2+ell l}, h_lrho_l <= (ze^{ell})^l <= 3^{-l}, 2sum 3^{-l} = 1 = h_0. (H)_K at m = 0: f_1/f_0 >= K^{-1/2}. []

**Lemma 3.3 (one step).** Let 0 < d < 1. There are b(d), A_*(d) >= 1 such that for A >= A_*, z <= 1/4b the coefficients of F(X) = E prod_{y in B}h_{z,A}(X+Z_y), Cov Z = 2d Gamma, satisfy
 (i) F_m^2 <= e^{A'}F_{m-1}F_{m+1} for m >= 1, A' = max(A-1,A_*); (ii) F_1/F_0 >= 6z.
*Proof.* G = 2d Gamma, G_max <= 2d log b+2dc_4. F_m = sum_{sum q = m}W(q), W(q) = prod h_{q_y}e^{-q.Gq/2}.
(ii) One unit charge: F_1 >= zb_0e^{-G_max/2} >= (z/2)b^{1-d}e^{-dc_4}. F_0 <= (sum_lh_l)^{b_0} <= (1+2.2z)^{b/2} <= 2. The ratio is >= (z/4)b^{1-d}e^{-dc_4} >= 6z for large b. **(d < 1.)**
(i) Expand F_m^2 over pairs (q,q') of charge m. Assign to each pair an image of charges (m-1,m+1). Two facts: h_{k-1}h_{k'+1} >= h_kh_{k'} if k >= k'+1 (concavity); going from (q,q') to (q-delta_x,q'+delta_y) multiplies the Gaussian factor by exp[(Gq)_x-(Gq')_y-(G_xx+G_yy)/2].
*Case 1, u = q-q' != 0.* As sum u_x(Gu)_x >= 0 there is x with u_x != 0, u_x(Gu)_x >= 0. If u_x > 0 the image is (q-delta_x,q'+delta_x); if u_x < 0 it is (q'-delta_x,q+delta_x). The weight ratio is >= e^{-G_max}. An image is used at most 2b_0 times.
*Case 2, q = q' not constant.* u = q-m/b_0 has sum 0 and G1 is constant, so u.Gq = u.Gu >= 0. Hence sum_{x,y}u^+_xu^-_y[(Gq)_x-(Gq)_y] >= 0, and there are x, y with u_x > 0 > u_y, (Gq)_x >= (Gq)_y; then q_x >= q_y+1. Image (q-delta_x,q+delta_y), ratio >= e^{-G_max}, used at most b_0^2 times.
*Case 3, q = q' = nu 1, nu >= 1.* All b_0^2 pairs (q-delta_x,q+delta_y) are different images; each has the factor e^{-A} from h and >= e^{-G_max}, since (Gq)_x = (Gq)_y. So W(q)^2 <= b_0^{-2}e^{A+G_max}F_{m-1}F_{m+1}.
Cases 1, 2 give at most 3b_0^2e^{G_max} <= e^{A_*}/2 with e^{A_*} := max(e,6b_0^2b^{2d}e^{2dc_4}). Case 3: e^{G_max}/b_0^2 <= 4e^{2dc_4}b^{2d-2} <= e^{-2} for large b **(d < 1 again)**. Together <= (1/2+e^{-1})e^{A'} <= e^{A'}. []

**Lemma 3.4 (flow).** Let z_* = min(1/4b,e^{-A_*/2}/6), h_* = h_{z_*,A_*}. Let X^{(n)} have any covariance on the N coarse sites; add independent noises Z^{(j)}_i of covariance 2d Gamma at all levels j < n, and put h_{z,A} at every site of S_0, A >= A_*, z <= min(z_*,e^{-A/2}/6). If n >= n_0(z,A,d) then for every linear functional Y of X^{(n)} of integer charge, plus independent noise, <cos Y> >= <cos Y>_{h_*} and (Y neutral) <Y^2> <= <Y^2>_{h_*}, with h_* at all N coarse sites.
*Proof.* Given the other fields integrate over Z^{(0)}. Each site of level 1 in use receives F of Lemma 3.3, as all b_0 inner sites of its cell are in S_0. By Lemma 3.2 F > h_{z',A'}, z' = min(2z,z_*,e^{-A'/2}/6). Use Lemma 2.2 on all sites. The new parameters are admissible. After finitely many steps A = A_*; then z doubles until z_*; both stay. []
h_* satisfies (H) with K_* = max(z_*^{-2},e^{A_*}), so by (2.1) **h_* > h^Q for 0 < Q <= Q_0(d) := K_*^{-1/2}/3.** (3.4)

## 4. Comparison with a small ring
**Ring(N,d,Q,K):** Z/N, covariance 2d(C_N+K_N), potential h^Q, 0 < Q <= Q_0(d), |K| <= eps_0. Test v = w dx on T, w bounded, v_0 in Z; v^{(N)}_i its cell masses. c_N(v) = <cos(v^{(N)}.X)>, Var_N(v) = <(v^{(N)}.X)^2> for neutral v.

**Proposition 4.1 (after Canli).** Let S be a family as in Section 1 with potentials of Lemma 2.1 and test variable Y of charge v_0 in Z. Let N >= 4, M = Nb^n. After dropping some potentials let the remaining ones sit in the cells (length 1/M) of S_0, and suppose that for all charges mu there and real c with mu(T)+cv_0 = 0
 Var_S(mu+cY) <= 2d ubar.(C_M+K_M)ubar + sum_{x in S_0}Var(Y_x.mu_x) + c^2eps, ubar = mubar+cr, (B)
mubar_x = charge of mu in x, r a vector on Z/M of total charge v_0, Y_x Gaussian noises, independent for different cells. Suppose the cell functions F_x(X) = E[weight of cell x at X+Y_x] are site functions in the sense of Section 1 (summable) and satisfy (H)_{K_0}. If n >= n_0(K_0,d), then
 <cos Y> >= exp(-dK_bsum_{j<n}|r^{(j)}|^2-eps/2) <cos(r^{(n)}.X)>_{Ring(N,d,Q,K)},
 <Y^2> <= <(r^{(n)}.X)^2>_{Ring}+2dK_bsum_{j<n}|r^{(j)}|^2+eps (v_0 = 0).
*Proof.* Dropping potentials lowers <cos Y>. Insert (3.2) with q = mubar and cr for r into (B). The right side is the variance of mu+cY in the family {X^{(n)}+sum_jZ^{(j)}+Y_x}, Y -> r^{(n)}.X^{(n)}+xi, Var xi = 2dK_bsum|r^{(j)}|^2+eps, xi independent. The bound holds for all (mu,c) orthogonal to the extended zero-mode vector (1,...,1,v_0), which is what Lemma 2.1(b) requires. So the covariance is raised **once**, for sites and test together, while the potentials are of Ginibre's class. Integrate over Y_x: F_x > h_{z,A}, A = max(A_*,log K_0), z = min(z_*,e^{-A/2}/6,K_0^{-1/2}/3), by Lemma 3.2; then Lemma 2.2, Lemma 3.4, and h_* > h^Q. []

**Lemma 4.2 (sites to cells).** Let W be a union of cells of length 1/M, and let sites x_k in W have mutual distances >= c_1/M. For u on these sites let
 E(u) = sum_{k != l}u_ku_l[Lam(x_k-x_l)+K(x_k,x_l)]+sum_k(log M+s_k)u_k^2, |s_k| <= s, |K| <= 1.
Then for neutral u: |E(u)-ubar.(C_M+K_M)ubar| <= kappa|u|^2, kappa = kappa(c_1,s).
*Proof.* A cell has <= 1+1/c_1 sites, so its charge and first moment are <= C|u|_cell|. Drop the constant log(2pi/M) in C_M. Cells at distance rho >= 2: Lam(x_k-x_l)-Lam((i-j)/M) is the linear term plus O(rho^{-2}), as in Lemma 3.1. rho <= 1: distances are in [c_1/M,2/M], both kernels are log M+O(1), finitely many pairs per cell. Diagonal: bounded. K: |K(x_k,x_l)-K(i/M,j/M)| <= C/M and (sum|u_k|)^2 <= CM|u|^2; the terms K(x_k,x_k)u_k^2 are bounded. []

**Corollary 4.3 (chains).** Let S be a chain with covariance 2dE(.) as in 4.2 and potential h^{Q'}, 0 < Q' < 1, such that every cell of S_0 lies in W and contains a site. Let r~ be a test on sites in W, r its cell sums. Then (B) holds with Var(Y_x.mu_x) = 4d kappa mu_x^2, eps = 4d kappa|r~|^2: keep one site per cell of S_0 and use |q+cr~|^2 <= 2|q|^2+2c^2|r~|^2. The cell function is h^{Q''}, Q'' = Q'e^{-2d kappa}, K_0 = Q''^{-2}.
If r~ consists of the masses of w dx on the intervals between consecutive sites, of length <= 1/M, then |r^{(j)}|^2 <= 4|w|_inf^2/N_j, so sum_{j<n}|r^{(j)}|^2 <= C|w|_inf^2/N, |r~|^2 <= C|w|_inf^2/M, r^{(n)} = v^{(N)}+O(|w|_inf/M). The sums r are used at every level; they need not be the masses of w dx on the cells.
**Replacing r^{(n)} by v^{(N)}.** Both have charge v_0, and each entry of the difference is <= 2|w|_inf/M. N is fixed, so <((r^{(n)}-v^{(N)}).X)^2>_{Ring} <= C_N|w|_inf^2/M^2 by (1.2). Hence |<cos(r^{(n)}.X)>-c_N(v)| <= C_N|w|_inf/M and <(r^{(n)}.X)^2>^{1/2} <= Var_N(v)^{1/2}+C_N|w|_inf/M. Both errors vanish as M -> infinity at fixed N. (4.1)

## 5. The limit state
**Theorem 5.1.** |K| <= eps_0, Q <= Q_0(d), w bounded, v_0 in Z. (a) Psi^K(v) = lim_Nc_N(v) exists, does not depend on Q, and Psi^K(v) >= e^{-C(d)|w|_inf^2/N}c_N(v) > 0 for every N >= 4. (b) If v_0 = 0, lim Var_N(v) exists.
*Proof.* 4.3 with S = Ring(N',d,Q,K), sites k/N', n maximal with M = Nb^n <= N', so 1/(bM) < 1/N' <= 1/M. N' -> infinity at fixed N, with (4.1): liminf c_{N'}(v) >= e^{-C|w|^2/N}c_N(v). Now limsup over N. (b): the same with reversed inequalities. Q' <= Q <= Q_0: c^{Q'} <= c^Q by Lemma 2.1; conversely take S with Q' and the ring with Q. c_N(v) > 0 by (1.1): **every charge v_0 occurs, since h^Q_1 > 0.** []
**Continuity.** If v_0 = v'_0, |c_N(v)-c_N(v')| <= <((v-v').X)^2>^{1/2} <= Var_free(v-v')^{1/2} <= C|w-w'|_{L^2}. (The Villain weight is a positive measure.) The same in the limit. (5.1)

**The measure P_*.** K = 0. phi = sum_kphi_ke_k, v_k = int v e_k, phi(v) = sum_kv_kphi_k. Free: <|phi_k|^2> = d/|k|. The limits of <e^{i phi(v)}> for all integer v_0 determine the joint laws of phi_0 mod 2pi and finitely many phi_k, k != 0 (Levy; the first variable is on a circle, tightness of the others by (1.2)). By Kolmogorov they define one probability measure P_* on (R/2piZ) x C^N, Psi(v) = <e^{i phi(v)}>_*. <|phi_k|^2>_* <= d/|k|, so phi(v) is defined for bounded w; by (1.2) all moments converge. For v_0 = 0 phi(v) does not contain phi_0.

## 6. Smooth maps and the Ward identities
For an orientation-preserving diffeomorphism f of T let a = log f',
 K_f(x,y) = Lam(f(x)-f(y))-Lam(x-y)+a(x)/2+a(y)/2.
It is smooth, 0 on the diagonal, and |K_f| -> 0 if f -> identity. **K_f = 0 for Moebius maps,** since |f(z)-f(z')| = |z-z'||f'(z)f'(z')|^{1/2} on the unit circle. For neutral u on sites x_k, sum_{l != k}u_l = -u_k gives the exact identity
 sum_{k != l}u_ku_lLam(f(x_k)-f(x_l)) = sum_{k != l}u_ku_l[Lam(x_k-x_l)+K_f(x_k,x_l)] + **sum_ku_k^2a(x_k)**. (6.1)

**Theorem 6.1.** If f is Moebius or |K_f| <= eps_0, then **Psi(f_*v) = Psi^{K_f}(v)** for all bounded w, v_0 in Z.
*Proof.* *>=:* S = Ring(N',d,Q,0), sites y_k = k/N', test f_*v. In the coordinate x = f^{-1}(y) its form is, by (6.1), that of 4.2 with kernel K_f and s_k = a(x_k)+O(1); the test is v. By 4.3 with Ring(N,d,Q,K_f): Psi(f_*v) >= e^{-C/N}c_N^{K_f}(v); N -> infinity.
*<=:* S = Ring(N',d,Q,K_f), sites x_k = k/N', test v. In the coordinate y = f(x), by (6.1) read backwards, the kernel is Lam alone (**K_f cancels exactly**) and s_k = -a(x_k)+O(1); the test is f_*v. By 4.3 with Ring(N,d,Q,0): Psi^{K_f}(v) >= e^{-C/N}c_N(f_*v). []
(n is chosen with 1/M >= largest gap >= 1/(bM). c_1, s depend on f, the limit does not. The two chains are matched to the same f; for unrelated f and K there is no such equality.)
**Consequence: P_* is invariant under Moebius maps.**

**Lemma 6.2 (moments).** On Ring(N,d,Q,0) let G = 2dC_N, om(u) = prod h^Q_{q_x}e^{-u.Gu/2}, u = q+v neutral, U_m = sum_xu_xe_m(x/N). There is eps_1(d) > 0 such that for all N, v
 N(0)^{-1}sum_qom(q+v)exp(eps_1sum_{m != 0}(1+|m|)^{-3}|U_m|^2) <= 2. (6.2)
*Proof.* Completing the square, for real a (mod constants) sum om(u)e^{u.a} = e^{a.G^{-1}a/2}N(v-G^{-1}a) <= e^{a.G^{-1}a/2}N(0), since |<cos>| <= 1. Linearise: e^{kappa|U|^2} = E e^{Re(conj(g)U)}, g complex Gaussian, E|g|^2 = 4kappa. Modes m = 0 mod N have U_m = 0 and are dropped, so a = Re sum conj(g_m)e_m has mean 0 and G^{-1}a is defined. By Lemma 1.1 a.G^{-1}a <= C sum over residues n of |n||g~_n|^2; aliased modes add their variances, |n| <= |m|, and g~_{-n} = conj(g~_n). The Gaussian average is <= prod_{1<=n<=N/2}(1-C|n|kappa~_n)^{-1} (for n = N/2 the mode is real and the exponent -1/2) <= 2 for small eps_1, as sum|m|(1+|m|)^{-3} < infinity. []

**Theorem 6.3 (Ward identities).** Let v have a real trigonometric polynomial as density, v_0 in Z, n >= 1. Psi is an entire function of any finite set of modes v_k, k != 0, and
 sum_{k != 0}k v_{k+n}dPsi/dv_k = (1/d)sum_{j=1}^{n-1}j(n-j)d^2Psi/dv_{-j}dv_{-(n-j)}. (6.3)
The mirror identities (v_k <-> v_{-k}) hold too, and sum_kkv_kdPsi/dv_k = 0.
*Proof.* *Entire.* Fix a cut-off J and treat (v_k), 1 <= |k| <= J, as 2J independent complex variables, i.e. complex densities v+ib, v and b real, b neutral. By (1.1) |N(v+ib)| <= e^{b.Gb/2}N(v) <= e^{b.Gb/2}N(0). So c_N is entire on C^{2J} and locally bounded uniformly in N. It converges on the real densities {v_{-k} = conj(v_k)}, a set of uniqueness for entire functions; by Vitali it converges locally uniformly on C^{2J} to an entire function, still called Psi, and all derivatives converge. **Both sides of (6.3) are entire** (Psi is taken with cut-off J+n and then v_k = 0 for |k| > J), so (6.3), once proved for real densities, holds for independent v_k and v_{-k}. This is how Section 7 uses it. The last identity is rotation invariance.
*Differentiability.* Let xi be a real trigonometric polynomial, f_s: theta -> theta+s xi(theta), K_s = K_{f_s}. For |s| <= s_0 let
 g_N(s) = c_N^{K_s}(v) = sum om(q+v)e^{-d(q+v).K_s(q+v)} / sum om(q)e^{-dq.K_sq} on the uniform ring Z/N.
|u.K_su| <= |K_s|sum(1+|m|)^{-4}|U_m|^2. The first two s-derivatives bring at most four factors U_m with coefficients of fast decay. By (6.2), and since the denominator is >= N(0)exp(-d<|q.K_sq|>) >= cN(0) (Jensen), |g_N'|, |g_N''| <= C uniformly in N, |s| <= s_0. By 5.1 and 6.1 g_N(s) -> Psi(f_{s*}v) **for each s.** So the limit is C^1 in s and g_N'(0) tends to its derivative at 0 (Arzela-Ascoli).
*Left side.* (f_{s*}v)_k = int v e^{ikf_s} = v_k+s ik int v xi e_k+O(s^2). So f_{s*}v = v+s dv+O(s^2) in C^1, dv with finitely many modes, and by (5.1) the O(s^2) changes Psi by O(s^2). For xi = e^{in theta} (real and imaginary part, then linearity) the derivative is sum_kik v_{k+n}dPsi/dv_k.
*Right side.* With z = e^{i theta}, z' = e^{i theta'},
 dK_s/ds = -(1/2)(xi-xi')cot((theta-theta')/2)+(dxi/dtheta+dxi'/dtheta')/2 = -i sum_{j=1}^{n-1}z^jz'^{n-j}+(terms in one variable),
from (z^n-z'^n)(z+z')/(z-z') = z^n+z'^n+2sum_{j=1}^{n-1}z^jz'^{n-j}. Terms in one variable vanish on neutral u (the matrix K_s contains its diagonal, which is 0). So
 g_N'(0) = id sum_jN(0)^{-1}sum_qom(q+v)U_jU_{n-j} - id c_N(v)sum_j<U_jU_{n-j}>_{v=0}.
The last average has lattice momentum n: it is 0 for N > n. The density e^{ij theta}, which changes v_{-j} only, has cell masses N^{-1}(1+O(1/N))e_j, and GN^{-1}e_j = (d/j)(1+o(1))e_j by Lemma 1.1. Hence dN(v)/dv_{-j} = -(d/j)(1+o(1))sum om U_j, and sum om U_jU_{n-j} corresponds to (j(n-j)/d^2)d^2/dv_{-j}dv_{-(n-j)}; the contact term has momentum n and vanishes. Divide by i. []

**The diagonal term.** Moving the sites of a finite ring changes the self-energies in first order: by (6.1) the diagonal of the covariance 2d(..) changes by 2d a(x_k) = 2ds dxi/dtheta+O(s^2). This term is accounted for as follows.
- It enters only in Theorem 6.1, at a **fixed** s, as the bounded number s_k of Lemma 4.2. There it is cell noise: it changes kappa and n_0 but not the limit.
- The function that is differentiated, g_N(s), lives on the uniform ring with covariance 2d(C_N+K_s), where no site moves and the diagonal of K_s is exactly 0. It converges to Psi(f_{s*}v) for every s; only then is the derivative taken, by the uniform C^2 bound.
*Check of (6.3).* The free functional exp(-d sum_{k>0}v_kv_{-k}/k), v_0 = 0, satisfies it.

## 7. Charge one
**Proposition 7.1.** 0 < d < 1. There is c > 0 with **<e^{i phi(v)}>_* = c for every bounded density of total charge 1.**
*Proof.* Put Psi = exp(-(d/2)sum_{k>0}v_kv_{-k}/k)B. For k > 0 let
 a_{-k} = sqrt(d/2)v_k, a_k = sqrt(2/d)k d/dv_k; abar_{-k} = sqrt(d/2)v_{-k}, abar_k = sqrt(2/d)k d/dv_{-k}; a_0 = abar_0 = sqrt(d/2)v_0.
Then [a_k,a_{-k}] = k. Substitute in (6.3): the terms v_jd/dv_{-(n-j)}, 0 < j < n, cancel between the two sides. What is left is
 [sum_{k>0}kv_{k+n}d/dv_k+(d/2)v_0v_n+(d/4)sum_{j=1}^{n-1}v_jv_{n-j}]B
 = [sum_{m>0}(n+m)v_{-m}d/dv_{-(n+m)}+nv_0d/dv_{-n}+(1/d)sum_{j=1}^{n-1}j(n-j)d^2/dv_{-j}dv_{-(n-j)}]B.
With L_m = (1/2)sum_ka_ka_{m-k}, m != 0, this and the mirror identity read
 **L_{-n}B = Lbar_nB, Lbar_{-n}B = L_nB, n >= 1.** (7.1)
L and Lbar are commuting Virasoro algebras with c = 1 on the Fock spaces F (polynomials in v_k, k > 0) and Fbar (in v_{-k}); the vacuum has weight h = a_0^2/2 = dv_0^2/4.
*Irreducibility.* a_0 is real, so F has the inner product with a_k^+ = a_{-k}, L_m^+ = L_{-m}, and the submodule generated by the vacuum is irreducible. By (F1) the Verma module (1,h) is irreducible unless h = j^2/4, j integer; then its level dimensions are the partition numbers, as for F. So F is this irreducible module and **contains no vector != 0 of level >= 1 killed by all L_m, m >= 1.** For v_0 = 1, 0 < d < 1: 0 < h = d/4 < 1/4.
*Uniqueness.* B is entire in any finite set of modes and so has a formal power series. Rotation invariance gives B = sum_{l>=0}B_l, B_l in F_l x Fbar_l, finite dimensional; each coefficient of (7.1) is a finite sum, reached with a finite cut-off J. Psi = 1 solves (6.3), as all derivatives vanish; let B^1 be its B, B^1_0 = 1. Let D = B-B_0B^1. If D != 0 let l >= 1 be its lowest nonzero level. For m >= 1 the component of L_mD = Lbar_{-m}D in F_{l-m} x Fbar_l is L_mD_l = Lbar_{-m}D_{l-m} = 0. Write D_l = sum e_i x f_i with independent f_i: every e_i is killed by all L_m, m >= 1, so D_l = 0, a contradiction. Hence Psi = B_0 =: c on trigonometric polynomials of charge 1; these are L^2-dense in the bounded densities of charge 1, and (5.1) extends the statement. c > 0 by Theorem 5.1. []
*At d = 1* h = 1/4 is degenerate; a second solution appears at level 2.

**Corollary 7.2.** P_*(phi_k = 0 for all k != 0) >= c.
*Proof.* Let v have charge 1, w_1..w_m neutral. For all real s_j <e^{i phi(v)}e^{i sum s_jphi(w_j)}> = c. Average over s in [-S,S]^m, S -> infinity: <e^{i phi(v)}1{phi(w_j) = 0 for all j}> = c, so the event has probability >= c. Let w_j run through the real and imaginary parts of the modes. []

## 8. The ring does not fluctuate
**Lemma 8.1.** P_*-almost surely phi is constant or E(phi) := sum_{k>0}k|phi_k|^2 = infinity.
*Proof.* As <|phi_k|^2> <= d/|k|, the harmonic extension u of phi (modulo constants) exists a.s. in the open disc, and E is a constant times int|grad u|^2. Let g be a hyperbolic Moebius map of the disc and D_0 the region between a suitable geodesic and its image; the sets g^j(D_0) tile the disc. e_j = int_{g^jD_0}|grad u|^2 in [0,infinity] is e_0 evaluated for phi o g^j (conformal invariance), so (e_j) is stationary under P_*. The event O = {sum e_j < infinity} is shift invariant, and on O e_j -> 0. So <min(e_0,1);O> = <min(e_j,1);O> -> 0: e_0 = 0 a.s. on O, likewise every e_j, and phi is constant on O. []

**Theorem 8.2.** For every d' in (0,1) the state P_* at d' is a constant path: <|phi_j|^2>_* = 0 for all j != 0.
*Proof.* Choose d in (d',1), Q <= min(Q_0(d),Q_0(d')). In Ring(N,d',Q) raise 2d'C_N(k) to 2dC_N(k) for the modes k = 2 pi j/N with |j| > K; leave |j| <= K. By Lemma 2.1 all variances rise. The new model is Ring(N,d,Q) with the additional density
 exp(-(1/2)sum_{0<|j|<=K}(1/2d'-1/2d)|X_j|^2/(NC_N(k_j))), X_j = sum_xX_xe^{-2 pi ijx/N}.
For N -> infinity X_j/N -> phi_j jointly, NC_N(k_j) ~ N^2/2|j|, and the density tends to e^{-delta E_K}, E_K = sum_{0<i<=K}i|phi_i|^2, delta = 1/d'-1/d > 0, bounded and continuous; |phi_j|^2 is uniformly integrable by (1.2). So for all K >= j
 <|phi_j|^2>_{*,d'} <= <|phi_j|^2e^{-delta E_K}>_{*,d}/<e^{-delta E_K}>_{*,d}.
The denominator is >= P_{*,d}(phi constant) >= c > 0 for all K. For K -> infinity the numerator tends to <|phi_j|^2e^{-delta E}>, which is 0 by Lemma 8.1: phi_j = 0 or E = infinity. []

**Corollary 8.3.** For 0 < d < 1, Q <= Q_0(d): eps_N := sup{Var_N(v) : v_0 = 0, |w|_inf <= 1} -> 0.
*Proof.* v^{(N)}.X = N^{-1}sum_jv^_jconj(X_j), |v^_j| <= 1, N^{-1}sum_j|v^_j|^2 <= 1/N. The part |j| > J has second moment <= N^{-1}sum|v^_j|^22dC_N(k_j) <= C/J, the part 0 < |j| <= J has second moment <= S_{N,J} := (sum_{0<|j|<=J}<|X_j/N|^2>^{1/2})^2. So eps_N <= 2C/J+2S_{N,J}, and S_{N,J} -> 0 for N -> infinity by 8.2. []

## 9. The junction
**Test function,** fixed once: eta >= 0 smooth, even, not 0, supported in [-1/2,1/2]; rho = eta'. Then int rho = 0 and |rho^(y)| = |y|eta^(y) >= c|y| for |y| <= 2.
**Coordinate.** For l <= L/4 let R = L/l, s = t/l, x = f_R(s) = (1/pi)arctan((R/pi)tan(pi s/R)), a Moebius map from the circle of length R to T, and
 f_R'(s) = (1/pi)/(cos^2(pi s/R)+(R/pi)^2sin^2(pi s/R)), 1/(pi(1+s^2)) <= f_R'(s) <= 1/pi for all R >= 4.
So l^{-1}rho(t/l)dt = w dx with |w|_inf <= C, uniformly in R. Let N >= 4 be even and
 **W_N := {x in (-1/2,1/2] : |x| <= 1/2-1/(4N)}.**
For M_* = Nb^n, n >= 1, W_N is a union of cells of length 1/M_*, since (1/2-1/(4N))M_* = (2N-1)b^n/4 is an integer. The complement is an interval of 2^{-1}b^n >= 2 cells around the far point x = 1/2, so no two cells of W_N are neighbours across it. S_0 lies in W_N: the far point is a boundary of the N cells, and points of S_0 have a distance >= 1/(4N) from such boundaries. On W_N |s| <= (R/pi)|tan(pi s/R)| = |tan pi x| <= 4N/pi, and there f_R' >= c_N > 0, **uniformly in R.** (9.1)
If |s| <= 3/4 then |x| <= 3/(4pi) < 7/16, so x in W_N; in particular supp rho is mapped into W_N.

**Lemma 9.1.** (a) On a circle of length N' >= 4 with cells [i,i+1), Lam~ as in Section 3: |iint u u Lam~(t-t')-sum u_iu_jC_{N'}(i-j)| <= K_a int u^2 for neutral u in L^2.
(b) Let alpha > 1, d = 1/alpha, tau = 2 pi M/alpha, M_* = Nb^n, n >= 1, with l/M_* in [tau,b tau). For all neutral finite measures u carried by the cells (length 1/M_* in x) of W_N, with cell masses ubar,
 Var_{g=0}(u) <= 2d ubar.C_{M_*}ubar+kappa sum_i|u_i|_*^2, kappa = kappa(N,b,alpha,M,w_c), uniform in R >= 4 and l. (9.2)
(c) *Uniform version.* Let L >= 4tau and divide the circle of length L into M_* >= 4 equal cells of time length in [tau,2tau]. Then (9.2) holds for all neutral finite measures u on the circle, with kappa = kappa(alpha,M,w_c), and with C_{M_*} the matrix of this uniform ring.
*Proof.* (a) Distance rho >= 2: linear term and O(rho^{-2}), as in 3.1. rho <= 1: Lam~(t-t') is -log of the cyclic distance plus a bounded function, a Hilbert-Schmidt kernel on two cells with bounded norm.
(b) *Kernel.* For w_c = infinity 1/A = 2d[pi/|w|-pi tau/(1+tau|w|)]. For finite w_c add 1/A-1/A_inf <= c_0/(1+w^2), as A_inf-A = (alpha/2pi)w^2/(w_c+|w|). So on neutral u the covariance is at most 2d[Lam((t-t')/L)-V_L(t-t')]+c_0E_L; E_L is the kernel of 1/(1+w^2), V_L the periodisation of V(|t|/tau),
 V(y) = int_0^inf p e^{-yp}/(1+p^2)dp; |V| <= y^{-2}, |V'| <= 2y^{-3}, |V''| <= 6y^{-4}; V''+V = y^{-2}.
Near 0: V = -log y-gamma+(pi/2)y+V_2(y), V_2 = O(y^2|log y|), so V_2(0) = V_2'(0) = 0; V_2'' = -V in L^2_loc. Lam-V_L is continuous, so by the Moebius identity and neutrality Lam((t-t')/L) may be replaced by Lam(x-x') exactly, the diagonal included (functions of one variable integrate to 0).
*Cell coordinate:* y = M_*x = i+sigma. dt/dy = l/(M_*f_R') is >= pi tau everywhere and <= C_N tau on W_N. The higher y-derivatives of t/tau are <= C_N: 1/(pi f_R'(s)) = 1+((R/pi)^2-1)sin^2(pi s/R) has first and second s-derivatives bounded by 2|s| and 2.
*Cells at distance rho >= 2.* Lam: as in 3.1. V_L: both ways round the circle the time distance is >= pi tau(rho-1). So V_L and its first and mixed derivatives in (sigma,sigma') are O_N(rho^{-2}), summable. Use (3.1).
*rho <= 1.* In V_L the nearest image is singular. All other images have a time distance >= pi tau(M_*-2)+(|m|-1)L, m != 0, because dt/dy >= pi tau on the whole circle; since M_* >= 16 they give a smooth function with bounded derivatives. Up to bounded constants the kernel is -log|y-y'|+log(|t-t'|/tau)-(pi/2)|t-t'|/tau-V_2(|t-t'|/tau)+smooth. The first two terms combine to the log of the mean of tau^{-1}dt/dy between y' and y, smooth with bounded derivatives. In one cell the mixed derivative of -(pi/2)|t-t'|/tau is (pi/tau)(dt/dsigma)delta(sigma-sigma'), which costs C_N int U^2; for neighbouring cells it is 0 inside. The mixed derivative of V_2 is in L^2. By (3.1) in both variables the total is <= C_N|u_i|_*|u_j|_*.
*c_0E_L.* Let f = E_L*u, q = iint E_Ldu du = int(f^2+f'^2) = int f du. Integration by parts in the cells and f(t_i)^2 <= C int_cell(f^2+f'^2) (cell lengths in [pi tau,C_N tau]) give q <= Cq^{1/2}(sum|u_i|_*^2)^{1/2}.
(c) The same proof with t linear in y, dt/dy in [tau,2tau]; no W_N is needed, as all cells have comparable time lengths. For M_* < 16 the other images are at a time distance >= tau for rho <= 1, so they are still bounded with their derivatives. []

**Lemma 9.2 (cell function).** Let Y be a Gaussian process on a cell of time length a', Var Y <= kappa', f(X) = E exp(g int_cell cos(X+Y_t)dt). Then f_m > 0 and (H) holds with K = max(2e^{kappa'},(2e^{ga'+kappa'/2}/(ga'))^2).
*Proof.* f_m is the sum over configurations of m+j positive and j negative charges with the weight (g/2)^{m+2j}/((m+j)!j!)int e^{-Var/2}. Let m >= 1 and view f_{m-1} as a measure on configurations (m-1+j,j). One more positive charge at t multiplies e^{-Var/2} by a factor e^{-et(t)}, two more by e^{-et(t)-et(t')-Cov(Y_t,Y_t')} >= e^{-et(t)-et(t')-kappa'}. With J = (g/2(m+j))int e^{-et}dt: f_m = f_{m-1}<J>, f_{m+1} >= f_{m-1}e^{-kappa'}<J^2(m+j)/(m+j+1)> >= (1/2)e^{-kappa'}f_m^2/f_{m-1}. For m = 0: f_0 <= e^{ga'}, f_1 >= (ga'/2)e^{-kappa'/2}.
*Riemann sums:* if int_cell dt is replaced by (a'/p)sum over p points of the cell, the proof is the same word for word, **with the same K for every p.** So n_0(K_0,d) in Proposition 4.1 does not depend on p, and the limit p -> infinity of Section 1 may be taken in its conclusion. []

**Lemma 9.3.** P(w) does not increase in |w|, w != 0, for every L.
*Proof.* Replace A by A+eps with the mean of phi real; the potential is periodic, so P_eps(w) -> P(w) for w != 0 as eps -> 0 (this regularises the zero mode). In the variable x = w^2: x^{-1/2}+1/w_c is a Stieltjes function, so its reciprocal x^{1/2}/(1+x^{1/2}/w_c) is a complete Bernstein function; so are x and constants, and sums. Hence 1/(A+eps) is Stieltjes; it vanishes at infinity and is finite at 0, so 1/(A+eps) = int dmu(lambda)/(lambda+w^2), mu >= 0 (F2). The free covariance is C(t) = int dmu(lambda)cosh(m(L/2-t))/(2m sinh(mL/2)), m = lambda^{1/2}, 0 <= t <= L. For t, t' in [0,L/2] cosh m(L/2-t-t') = cosh m(L/4-t)cosh m(L/4-t')+sinh m(L/4-t)sinh m(L/4-t'). So C(t+t') is of positive type: the Gaussian measure is reflection positive under t -> -t, and so is the full one, as the potential is a function of the path on [0,L/2] times its reflection. Hence G(t) = <phi_0phi_t> satisfies sum c_ic_jG(t_i+t_j) >= 0. G is continuous, as M > 0. By (F3) on (0,L) and G(L-t) = G(t), G(t) = int cosh(p(L/2-t))dnu(p), nu >= 0, so P_eps(w) = int 2p sinh(pL/2)/(p^2+w^2)dnu(p). []

**Theorem 9.4 (alpha > 1). r(w) -> 0 as w -> 0, uniformly in L.**
*Proof.* w = 2 pi k/L, l = 1/w, so L/l = 2 pi k >= 4. Test v = l^{-1}rho(t/l)dt; Var_J(v) = L^{-1}sum_{w'}|rho^(w'l)|^2P(w'). By Lemma 9.3
 Var_J(v) >= (2/L)P(w)sum_{m=1}^kc^2(m/k)^2 >= c'wP(w) = c''r(w).
*Upper bound.* d = 1/alpha. Fix an even N >= 4 and l large, n >= 1, M_* as in 9.1(b). Work with Riemann sums (Section 1, end of Lemma 9.2). Keep the cosine only at times in cells of S_0. For charges mu there and real c, (9.2) with u = mu+cv and |mu_i+cv_i|_*^2 <= 2|mu_i|_*^2+2c^2|v_i|_*^2 gives (B) with the noises Y_i = (2kappa)^{1/2}(gamma_i+Brownian path), Var Y_i <= 4kappa, and eps = 2kappa sum|v_i|_*^2 <= C_N/M_*. **mu and v both live in W_N, so no separate estimate of cross terms is needed.** Lemma 9.2 gives (H) with K_0 depending on N and the junction, not on l, L. The masses of v satisfy |v^{(j)}|^2 <= |w|_inf^2/N_j, and v^{(n)} = v^{(N)}. By 4.1, for l >= l_0(N, junction) and all L >= 4l
 Var_J(v) <= Var_{Ring(N,1/alpha,Q,0)}(v)+C/N+C_N/M_* <= C(eps_N+1/N)+C_N/l.
Let l -> infinity, then N -> infinity. []

**Theorem 9.5 (alpha < 1). r(w) -> 1 as w -> 0, uniformly in L.**
*Proof.* *Upper side.* P <= 1/A (Lemma 2.1, g -> 0), so r <= 1+w/w_c.
*Lower side.* A smaller w_c lowers A and raises P (Lemma 2.1), so let w_c = infinity. Then r <= r_free = 1/(1+tau w), tau = 2 pi M/alpha. Put d = alpha. l = 1/w_* is large, and L >= 2 pi l >= 4M; so with N' = [L/M] >= 4 we have a = L/N' in [M,2M].
1. *Pins.* On the Cameron-Martin space (phi in H^1 of the circle, modulo constants), with u = phi', the friction energy is (alpha/2pi^2)iint u u Lam((t-t')/L). By 9.1(a) the energy sum A|phi_w|^2/L is <= M'int phi'^2+(alpha/2pi^2)sum_{ij}C_{N'}(i-j)dphi_idphi_j, dphi_i = phi_{(i+1)a}-phi_{ia}, M' = M+alpha K_a a/(2pi^2). The covariance is mu.C mu = sup_phi (int phi dmu)^2/energy(phi) over this space, for every neutral finite measure mu (H^1 embeds in C^0). So the larger energy has the smaller covariance on all neutral measures, and Lemma 2.1(b) lowers variances. In addition insert e^{lambda cos phi_{ia}}/I_0(lambda) at all times ia and let lambda -> infinity: by Lemma 2.1(a) variances fall for each lambda. The limit exists: given y_i = phi_{ia} the paths inside the cells are independent Brownian bridges (this uses that the new energy is M'int phi'^2 plus a function of the increments), so the y_i, y_0 in one period, have a continuous density with Gaussian decay in the increments, and e^{lambda cos y}dy/(2 pi I_0(lambda)) converges to the sum of the unit masses at 2 pi Z. **So phi_{ia} is pinned to 2 pi Z.** Now dphi_i = 2 pi m_i, m integer and neutral, with the weight prod F_{m_i}exp(-m.(2 alpha C_{N'})m/2), F_m = const e^{-M'(2 pi m)^2/2a}E_bridge e^{g int cos}. The last factor is in [e^{-ga},e^{ga}] and F_m = F_{-m}, so (H) holds with K = sup over a in [M,2M] of exp(4ga+4 pi^2M'/a), which depends on alpha, g, M only. F_m is summable, so Lemma 2.2 applies to F. **m are the charges, as in (1.1), of a ring X with covariance 2dC_{N'} and site function F.**
2. *Test.* l = 1/w_*, w_* = 2 pi k/L. v'_i = mass of l^{-1}rho(t/l)dt in [ia,(i+1)a), neutral, |v'|^2 <= Ca/l. U = 2 alpha C_{N'}v', v = sum_i(U_i-U_{i-1})delta_{ia}, neutral. Then phi(v) = -sum U_idphi_i = -2 pi U.m, and by (1.2)
 Var_J(v) >= 4 pi^2<(U.m)^2> = 4 pi^2[v'.2 alpha C_{N'}v'-<(v'.X)^2>_F].
3. *Free side.* v^(w) depends on k_1 = wa mod 2pi, |v^|^2 = 4sin^2(k_1/2)(2 alpha C_{N'}(k_1))^2|v'^(k_1)|^2. In L^{-1}sum_w|v^|^2/A(w) the alias |k_1| <= pi has 1/A <= 2 pi a/(alpha|k_1|); with 4sin^2(k_1/2) <= k_1^2 and |k_1|C_{N'}(k_1) = pi+O(k_1) it gives <= 4 pi^2v'.2 alpha C_{N'}v'+C|v'|^2. The aliases j != 0 have 1/A <= Ca^2/j^2 and give <= C|v'|^2. So with p(w) = A(w)P(w) <= 1
 L^{-1}sum_w|v^(w)|^2(1-p(w))/A(w) <= 4 pi^2<(v'.X)^2>_F+C|v'|^2. (9.3)
4. *The dual chain in the coordinate f_R.* First replace F by some h^{Q'}, Q' = Q'(K), on **all** sites (F > h^{Q'} by (2.1), Lemma 2.2); this raises <(v'.X)^2>. Only then are potentials dropped, by Lemma 2.1. For L/l -> infinity the test sits on a vanishing part of the circle of N' sites, so uniform sites (4.3 in the original coordinate) would be useless: the chain must be mapped by f_R. Put x_k = f_R(ka/l). By (6.1) for the Moebius map f_R the form of 2dC_{N'} on sites in W_N is that of Lemma 4.2 with K = 0 and the diagonal log(N'/R)-log f_R'(ka/l)+O(1) = log(l/a)+O_N(1). Gaps in W_N lie between c_Na/l and a/(pi l). For l >= 4a the test v' lives on |ka/l| <= 3/4, hence in W_N. Choose M_* = Nb^n, n >= 1, with 1/M_* in [a/(pi l),ba/(pi l)); then the diagonal is log M_*+O_N(1), and 4.3 applies with c_1, s depending on N only. Sites outside W_N carry neither test nor kept potential; that the sites are not quasi-uniform near the far point does not matter. With (4.1) and (x+y)^2 <= 2x^2+2y^2, <(v'.X)^2>_F <= C(eps_N+1/N)+C_Na/l for l >= l_0(N, junction), uniformly in L >= 4l. Hence (9.3) is <= et(l), et(l) -> 0 as l -> infinity, uniformly in L.
5. *Extraction.* For w in [w_*,2w_*]: |v'^(wa)-rho^(wl)| <= Cwa <= 2Ca/l (up to complex conjugation), |rho^(wl)| >= c as wl is in [1,2], and 2sin(k_1/2)2 alpha C_{N'}(k_1) = 2 pi alpha+O(k_1), k_1 = wa. So |v^(w)|^2 >= c for l >= l_0, and 1/A >= cl. So with w_m = 2 pi m/L: (1/k)sum_{m=k}^{2k}(1-p(w_m)) <= C et. Let e = 1-r(w_k) in (0,1]. By Lemma 9.3 r(w_m) <= (m/k)r(w_k) for m >= k, which is <= (1+e/2)(1-e) <= 1-e/2 for k <= m <= (1+e/2)k. There are at least max(1,ek/2) such m, and there 1-p = 1-r/r_free >= e/2-Cw_*. So either e <= 4Cw_*, or e^2/8 <= C et. Thus 1-r(w_*) <= C(et(1/w_*)^{1/2}+w_*) -> 0, uniformly in L. []

Theorems 9.4 and 9.5 are the Main Theorem. **No theorem of Canli for alpha >= 2 or alpha <= 1/2 is used:** d = 1/alpha and d = alpha run through all of (0,1), and Sections 3-8 need only d < 1.

## 10. What follows and what does not
**(a) Phase spread at every time. PROVED.** V_L(t) = <(phi_t-phi_0)^2> = L^{-1}sum_w(2-2cos wt)P(w). As t -> infinity, uniformly in L >= 2t: **V_L(t)/log t -> 0 for alpha > 1 and -> 4/alpha for alpha < 1.** Proof: given delta choose w_0 with r <= delta (or |r-1| <= delta) below w_0. With m_0 = [w_0L/2pi], th = 2 pi t/L in (0,pi],
 L^{-1}sum_{0<|w|<=w_0}(2-2cos wt)/|w| = (2/pi)sum_{m=1}^{m_0}(1-cos m th)/m = (2/pi)[log m_0+log(2sin(th/2))+O(1)+O(1/(m_0sin(th/2)))]
by Abel summation. **L >= 2t is used here:** sin(th/2) >= th/pi = 2t/L, so for w_0t >= pi m_0sin(th/2) >= c w_0t and the sum is (2/pi)log(w_0t)+O(1), uniformly in L. The frequencies |w| > w_0 contribute at most (4/L)sum_{|w|>w_0}1/(Mw^2) = O_{w_0}(1). Multiply by 2 pi/alpha. []

**(b) Bounded spread (localisation), rates. NOT PROVED for alpha > 1.** Section 8 is a compactness argument; it gives only o(log t).
- *One-ring criterion, PROVED.* Fix alpha > 1, d = 1/alpha. **If** for one Q <= Q_0(d) the variances <(X_i-X_j)^2> in Ring(N,d,Q,0) are bounded by B uniformly in N >= 4, i, j, **then** V_L(t) is bounded uniformly in t and L for every junction at this alpha. The hypothesis is open.
 *Proof.* Lemma 9.1(c) and 9.2 (noise variance <= 4kappa) give a K_0 that depends on the junction only; let n = n_0(K_0,d) of Proposition 4.1, fixed. If L >= 4b^n tau put N = [L/(b^n tau)] >= 4; the Nb^n cells have time length in [tau,2tau]. Test v = delta_t-delta_s: sum_i|v_i|_*^2 <= 4, |v^{(j)}|^2 <= 2, and v^{(n)} is 0 or a difference of two unit vectors. Proposition 4.1 gives V_L(t-s) <= B+4dK_bn+8kappa. If L < 4b^n tau, V_L <= V_free <= (4/L)sum_{w != 0}1/(Mw^2) <= CL/M. []
- *What is missing:* a bound of the form "probability of slips in n given blocks <= z_0^n, uniformly in the ring". That P_* is constant says only that slips become rare on large scales.

**(c) Integer chain.** X_i in 2 pi Z on Z/N', Gaussian weight with (alpha/2pi)|2sin(k/2)|, r_alpha(k) = (alpha/2pi)|2sin(k/2)|P(k).
- *Exact duality, PROVED:* r_alpha(k)+r_{1/alpha}(k) = 1 (Kjaer-Hilhorst; in this form Canli, Prop. 15.1(i); see also Physics Commons #7988, Theorem 5). The increments m = dX/2pi are neutral integers with weight exp(-(1/2N')sum_k(2 pi alpha/|2sin(k/2)|)|m_k|^2), the charges of the chain 1/alpha. Insert in the identity P = C-C^2S (S = <|m_k|^2>/N'), which for pinned variables is Poisson's summation formula, or (1.2) for h^Q with Q -> 1 (dominated convergence, as the covariance is positive on neutral vectors).
- *Averages, PROVED.* Let alpha > 1 and v'_i = mass of l^{-1}rho(t/l)dt in [i,i+1). Then <(v'.X)^2> -> 0 as l -> infinity, uniformly in N' >= 4l. *Proof.* By Lemma 1.1 and pi/|2sin(k/2)| = pi/|k|+O(|k|) the covariance is at most (2/alpha)C_{N'}+kappa on neutral vectors. So for charges q and real c the variance of q+cv' is at most that of (2/alpha)C_{N'} plus 2kappa|q|^2+2c^2kappa|v'|^2. Replace each pinning by e^{lambda cos}/I_0(lambda). **First raise the covariance** to this bound (Lemma 2.1): X_i becomes X'_i+Y_i, X' of covariance (2/alpha)C_{N'}, Y_i independent of variance 2kappa, and the test gets an independent noise of variance 2kappa|v'|^2 <= C kappa/l. **Then let lambda -> infinity and integrate over Y_i:** the site function is the Villain function h^{Q'}, Q' = e^{-kappa} < 1, which is summable, so Lemma 2.2 applies from here on. Now continue as in 9.5 step 4 with a = 1. []
- By duality, for alpha < 1: N'^{-1}sum_k|v'^(k)|^2(1-r_alpha(k))/|2sin(k/2)| -> 0 in the same sense.
- At alpha = 1 r = 1/2 exactly. **Not proved:** statements at a single k, and localisation for alpha > 1.

**(d) Potentials.** U = -sum_{p>=1}J_pcos(p phi), J_p >= 0, finite sum.
- **J_1 > 0:** the Main Theorem holds with the same transition alpha = 1. alpha > 1: drop p >= 2 (Lemma 2.1). alpha < 1: 9.5 uses only that U is bounded, even and of Ginibre's class.
- **Only multiples of p_0 occur and J_{p_0} > 0:** phi -> p_0phi maps alpha to alpha/p_0^2 and M to M/p_0^2 and leaves r unchanged, so the transition is at alpha = p_0^2.
- **J_1 = 0 with harmonics that are not all multiples of the lowest one,** e.g. -J_2cos 2phi-J_3cos 3phi: only partial results. Let p_0 be the greatest common divisor. r -> 1 for alpha < p_0^2, by 9.5 after rescaling. r -> 0 for alpha > p^2 if J_p > 0, by dropping the other terms. **Between p_0^2 and the smallest such p^2 (1 < alpha <= 4 in the example) nothing is proved.**
- A constant shift of phi is harmless.
- **Not covered at all:** coefficients of both signs that no shift removes, and alpha = 1 (after rescaling).

## 11. Where the proof must fail, and does
- **alpha = 1:** Lemma 3.3 needs d < 1; 7.1 needs h < 1/4; 8.2 needs room d' < d < 1.
- **cos 2phi alone:** no unit charge, so c = 0. In charge 2 h = d, and for d < 1/4 the argument runs again: transition at alpha = 4, consistent with 10(d).
- **Negative harmonics:** Lemmas 2.1, 2.2 fail.
- **Several phase fields:** the Fock module of more than one field is reducible under Virasoro; 7.1 fails.
- **"P_* is constant" does not mean c = 1.** phi_0 mod 2pi has some law with first moment c > 0; c is not computed and not needed.

## 12. For the referee
**Read first:** Section 3; 9.1(b), cells at distance <= 1; and 9.1(c) with the one-ring criterion in 10(b), the first bullet on averages in 10(c), and the pinning limit in 9.5 step 1.
**Not claimed:** alpha = 1; rates; uniformity in alpha, E_J, E_C, w_c; bounded phase spread for alpha > 1; real-frequency or dc transport.
**Not done:** reading by a human expert; formal verification of this text step by step (the theorem itself is proved in ../lean/).

**Machine checks (scripts/, NUMERICAL; they test estimates, not the theorem).**
| Check | Result |
|---|---|
| least eigenvalue of T, b = 4..256 (3.1) | 1.0 falling to 0.5485, above 1-log 2 = 0.307; the Gram form of T is exact to 3e-15 |
| one-level error of C relative to sum of q_*^2, b = 4..32, N_1 = 4..16 | upper edge 0.49 to 0.94; increments shrink with b |
| one-level error of K = cos cos, same range | upper edge 1.6 to 3.5; increments shrink with b |
| error of K over n = 1..6 levels relative to the noises of all levels (3.3), 400 vectors each | 1.49, 1.19, 1.01, 0.95, 0.91, 0.89: no growth with n |
| identity (6.1), s = 0.1, 0.01, 0.001 | exact to 4e-13 with the diagonal term; error of first order in s without it |
| sites under f_R, N = 4, R = 400, l/a = 4..512 (4.2, 9.5) | kappa = 18, 41, 65, 89, 53; follows the largest number of sites per cell (17, 42, 66, 78, 40), which is bounded |
| excess in 9.5 step 3, alpha = .3, .6, .9, N' = 8..8192 | negative, independent of N' |
| least C_N(k) | 0.5484 = 1-log(pi/2) |
| Ward identities, solution spaces up to level 5 (ward.py) | charge 1: dimension 1 for d < 1; 2 from level 2 on at d = 1 |
| charged Ginibre and sub-Gaussian bound, 5 sites (small.py) | 300 cases each, no violation |
| cosine sum of 10(a) minus log(w_0t), L/t = 2..1000, w_0t = pi..10^4 | between 0.12 and 0.86 |
| V+log y+gamma-(pi/2)y divided by y^2 abs(log y), y = .3..0.01 (9.1) | -0.94 to -0.60, bounded |
| 10(c): pinned variance against its bound after raising the covariance, N' = 4, alpha = 1.2, 1.5, 2.5 | 2.60 <= 7.07, 0.84 <= 5.27, 0.017 <= 3.01 |

**Not opened, cited from bibliographic records or from papers that cite them:** Schmid, Bulgadaev, Ginibre, Kac, Feigin-Fuchs, Widder, Schilling-Song-Vondracek, Kjaer-Hilhorst, Frohlich-Zegarlinski, Marchetti, and the comment of Sepulcre et al.
