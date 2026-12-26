# Averages over real frequencies (corollary of the Main Theorem)

Notation of proofs/main-theorem.md: L = beta, r(w) = Z(iw)/R. A(w), g, M, w_c, alpha are fixed. "Matsubara" means w in (2pi/L)Z, w > 0. This note extends Theorem 3.5 of A. Canli (24 December 2026) from alpha >= 2 and alpha <= 1/2 to all alpha != 1. Formula (1) and the method are his; the new input is the Main Theorem.

**Spectral form (Canli, Theorem 3.5 and Lemma `lem:spectral`).** For every L there is a positive measure s_L on [0,inf) with

    r(w) = (2/pi) int w/(w^2+x^2) ds_L(x)   for all Matsubara w.   (1)

*Proof.* The formula at the end of the proof of Lemma 9.3, P_eps(w) = int 2p sinh(pL/2)/(p^2+w^2) dnu_eps(p), has an integrand that is even in p and nonnegative. Folding it to p >= 0 gives P_eps(w) = int drho_eps(x)/(x^2+w^2) with a positive measure rho_eps on [0,inf). Let w_1 = 2pi/L. The measures drho_eps(x)/(x^2+w_1^2) have total mass P_eps(w_1), which is bounded. So along a sequence eps -> 0 they converge weakly on the compact interval [0,inf]. For each Matsubara w the function (x^2+w_1^2)/(x^2+w^2) is continuous there, so P(w) = c + int drho_L(x)/(x^2+w^2), where c >= 0 is the mass at infinity. As w -> inf the integral tends to 0 and P(w) <= 1/A(w) -> 0, so c = 0. A mass at x = 0 is allowed. Since r = (alpha w/2pi)P, (1) holds with s_L = (alpha/4)rho_L. []

Write m_L(W) = s_L([0,W])/W. The proofs below use only (1), not the uniqueness of s_L.

**Reading (not used in the proofs).** The action is that of a junction with capacitance M coupled to an ohmic (for w_c < inf: Drude) oscillator bath with counterterm. If chi is the response of phi to a current in that Hamiltonian model, the Kubo formula gives P(w) = (2/pi) int x chi''(x)/(x^2+w^2) dx at w != 0 and Re Z(x)/R = (alpha/2pi) x chi''(x). So s_L(dx) = Re Z(x)dx/R as a measure, at temperature 1/L, and m_L(W) is the mean of Re Z/R over 0 < x < W. By the uniqueness of s_L (Canli) this is the only possible reading. Three remarks:
- A point mass at x = 0 is not excluded for finite L. By (1) at w = 2pi/L it is at most pi^2 r(2pi/L)/L. It is counted in m_L(W).
- The phase is extended: phi and phi+2pi are different states, and paths close without winding. For a compact phase s_L changes, and nothing is claimed.
- The passage from the path measure to real-time dynamics with an infinite bath is standard, but it is not proved here. The value at w = 0 carries no information on dc transport.

**Corollary.**
(a) alpha > 1: sup{ m_L(W) : L > 0, 2pi/L <= W <= W_0 } -> 0 as W_0 -> 0.
(b) alpha < 1: for every eta > 0 there are K, W_0 > 0 with |m_L(W)-1| <= eta whenever K 2pi/L <= W <= W_0.

**Zero temperature.** So for alpha > 1 limsup_{L->inf} m_L(W) -> 0, and for alpha < 1 limsup_{L->inf} |m_L(W)-1| -> 0, as W -> 0. The same holds for every vague limit point s_inf of (s_L) as L -> inf. (Limit points exist, because s_L([0,W]) is bounded for large L. For W'' < W < W' the number s_inf([0,W]) lies between limsup s_L([0,W'']) and liminf s_L([0,W']); let W'' and W' tend to W.) We do not show that the limit L -> inf exists.

*Proof of (a).* The first inequality is Canli's bound s([0,w]) <= pi w r(w), up to the choice of w. Let w be the largest Matsubara frequency <= W; then W < 2w. For x <= W, w/(w^2+x^2) >= 1/(5w). By (1) s_L([0,W]) <= (5pi/2) w r(w) <= (5pi/2) W r(w), and r(w) -> 0 uniformly in L as w -> 0 by the Main Theorem. []

*Proof of (b).* The proof is that of part (iii) of Canli's Theorem 3.5, where alpha <= 1/2, with the Main Theorem in place of his Theorem 3.2. Suppose (b) fails. Then there are eta > 0, W_n -> 0 and L_n with L_nW_n -> inf and |m_{L_n}(W_n)-1| > eta. Put s_n(B) = s_{L_n}(W_nB)/W_n, so s_n([0,1]) = m_{L_n}(W_n), and

    f_n(u) = (2/pi) int u/(u^2+x^2) ds_n(x),   f_n(u) = r(W_nu) if W_nu is Matsubara.

The admissible u become dense in (0,inf), since their spacing is 2pi/(L_nW_n) -> 0. By the Main Theorem f_n(u_n) -> 1 for admissible u_n -> u > 0. For all u, u' > 0 we have f_n(u) <= max(u/u',u'/u) f_n(u'). Used in both directions, with u' admissible and close to u, this gives f_n(u) -> 1 for every u > 0.

Hence s_n([0,X]) <= pi X f_n(X) is bounded for each X, and along a subsequence s_n -> s vaguely on [0,inf). For x >= X we have u/(u^2+x^2) <= u/x^2 <= 2(u/X) X/(X^2+x^2), so int_{x>X} u/(u^2+x^2) ds_n <= (pi u/X) f_n(X) <= C u/X. By Fatou the tail of s obeys the same bound. With a continuous cut-off at X, let n -> inf and then X -> inf: (2/pi) int u/(u^2+x^2) ds(x) = 1 for all u > 0. The image of s under x -> x^2 has a Stieltjes transform that is known at all u^2 > 0, which determines it, and Lebesgue measure has this transform. So s is Lebesgue measure. The boundary of [0,1] in [0,inf) is {1}, which has s-measure 0, so s_n([0,1]) -> 1 along the subsequence, a contradiction. []

**What is new.** For 1 < alpha < 2 the mean tends to 0, and for 1/2 < alpha < 1 it tends to 1; Canli has a positive lower bound in the second range. For alpha >= 2 his result, m_L(W) <= K W, is stronger than (a).

**Not covered.** alpha = 1. Any rate. W << temperature, in particular the dc resistance at fixed positive temperature. For alpha < 1 the range 2pi/L <= W < K 2pi/L, where the argument of (a) gives only m_L(W) <= (5pi/2)(1+W/w_c). Values of Re Z at a single real frequency. Existence of the limit L -> inf. A compact phase.
