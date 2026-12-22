# Recheck of the second-review argument on #4227 (k_c >= 23/20)

Date: 2026-12-22. Script: `check_4227_gap.py` (mpmath, 30 digits; quadrature, not interval arithmetic).

## 1. Comparison of Dirichlet forms (derived independently; agrees with the review)

Units as in the issue. In the sigma representation the hard-sphere kernel is B_H = |u|/2 (isotropic; its angular
integral 2 pi |u| reproduces nu(0) = 4 sqrt(2 pi)), and the Maxwell kernel of the review is B_M = 1/2.
With g = h / M^{1/2} and Delta = g' + g'_* - g - g_*, the Dirichlet form is D_B(h) = (1/4) int B M M_* Delta^2.

Since |u| >= a - (a - |u|)_+ :  D_H >= a D_M - (1/4) int (a - |u|)_+ (1/2) M M_* Delta^2 d sigma d xi d xi_*.

M M_* depends only on the centre of mass V and on |u|. At fixed V and |u| let n be the direction of u and
G(n) = g(V + |u| n/2) + g(V - |u| n/2). Then Delta = G(sigma) - G(n) with sigma, n independent and uniform, so
E Delta^2 = 2 Var G <= 2 E G^2 <= 4 E (g^2 + g_*^2). Hence the correction is at most
(1/4)(1/2)(4 pi) * 8 * int (a - |u|)_+ M M_* g(xi)^2 = 4 pi int h^2 [ int (a - |u|)_+ M(xi - u) du ]
<= 4 pi (2 pi)^{-3/2} (pi a^4 / 3) ||h||^2 = (sqrt(2 pi)/3) a^4 ||h||^2.

So D_H >= a D_M - (sqrt(2 pi)/3) a^4 ||h||^2, as stated in the review. (The first-review formula
g/2 >= pi R/3 - sqrt(2 pi) R^4/6 is the same inequality with the Maxwell eigenvalue 2 pi/3; it is now reproduced.)

## 2. Maxwell eigenvalues (Santos, arXiv:0903.1054, Eq. (26), read in the paper)

lam_{k,l} = pi int_0^pi sin x [1 + d_k0 d_l0 - cos^{2k+l}(x/2) P_l(cos(x/2)) - sin^{2k+l}(x/2) P_l(sin(x/2))] dx.
The shear sector S contains only l >= 1. Parity in velocity is (-1)^l.
- even l >= 2: minimum pi, at (k,l) = (0,2); odd l with (0,1) removed: minimum 2 pi/3, at (1,1).
- tail: |P_l| <= 1 gives lam >= pi (2 - 8/(n+2)) >= pi for n = 2k + l >= 6, so only n <= 5 needs the table.

At a = 1: g_e >= pi - sqrt(2 pi)/3 = 2.3060 > 2.3 and g_o >= 2 pi/3 - sqrt(2 pi)/3 = 1.2589 > 1.25. PASS.

## 3. Scalar equation (checked by hand)

Lyapunov-Schmidt with lambda = -s: s - k^2 m = 0, m = <phi, A^{-1} phi>, phi = v_z psi_0 (even, norm 1),
A = -QLQ - s + ik Q v_z Q. In the even/odd splitting the even block of A^{-1} is the inverse of the Schur
complement P_e + k^2 V P_o^{-1} V^*, with P_e = -L_e - s >= g_e - s and P_o >= g_o - s > 0. Hence m is real,
0 < m <= 1/(g_e - s), and d m/ds = <phi, S^{-1}(1 - k^2 V P_o^{-2} V^*) S^{-1} phi> <= 1/(g_e - s)^2.
On 0 <= s <= 23/20, 0 <= k <= 23/20: g_o - s >= 0.108 > 0; d/ds (s - k^2 m) >= 1 - k^2/(g_e - s)^2 > 0;
the function is negative at s = 0 (k > 0) and positive at s = 23/20. Unique root, continuous in k, s(0) = 0. PASS.
The argument is optimal within itself: it needs s >= k and k <= g_e - s, so k <= g_e/2 = 1.153.

Conclusion: k_c >= 23/20 holds. The first success alternative of the issue (k_c >= 1) is achieved by the review.
