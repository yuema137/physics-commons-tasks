"""Check of nu_0 = 2.21 for the Pekar-Tomasevich bipolaron (review of physics-commons#4194).
(1) e_P >= -0.114454: sharp Hardy-Littlewood-Sobolev (n = 3, lambda = 1, p = 6/5), sharp Hausdorff-Young
    (p = 12/7 -> 12/5) and Hoelder with the weight (a + b k^2), optimized over b.
(2) A three-Gaussian trial function psi = sum_k c_k exp(-p_k R^2 - q_k r^2), R = (x1 + x2)/2, r = x1 - x2,
    with P_2.21[psi] = -0.229570 < 2 e_P. All integrals are closed forms; evaluated with 40 digits."""
from mpmath import mp, mpf, sqrt, pi, gamma
mp.dps = 40
p = [mpf('0.06705'), mpf('0.11420'), mpf('0.09138')]; q = [mpf('0.01201'), mpf('0.02410'), mpf('0.05011')]
c = [mpf(1), mpf('3.7631'), mpf('-3.3747')]; nu = mpf('2.21'); N = 3
S = [[(pi / (p[i] + p[j])) ** mpf('1.5') * (pi / (q[i] + q[j])) ** mpf('1.5') for j in range(N)] for i in range(N)]
K = [[(3 * p[i] * p[j] / (p[i] + p[j]) + 12 * q[i] * q[j] / (q[i] + q[j])) * S[i][j] for j in range(N)] for i in range(N)]
V = [[S[i][j] * 2 * sqrt((q[i] + q[j]) / pi) for j in range(N)] for i in range(N)]
n = sum(c[i] * c[j] * S[i][j] for i in range(N) for j in range(N))
num = sum(c[i] * c[j] * (K[i][j] + nu * V[i][j]) for i in range(N) for j in range(N))
w, b = [], []
for i in range(N):
    for j in range(N):
        w.append(2 * c[i] * c[j] * S[i][j] / n); b.append(1 / (1 / (p[i] + p[j]) + 1 / (4 * (q[i] + q[j]))))
D = sum(w[a] * w[d] * 2 * sqrt(b[a] * b[d] / (b[a] + b[d])) / sqrt(pi) for a in range(9) for d in range(9))
E = num / n - D
C_hls = sqrt(pi) / gamma(mpf('2.5')) * (gamma(mpf('1.5')) / gamma(3)) ** (-mpf(2) / 3)
pp, ppp = mpf(12) / 7, mpf(12) / 5
A = (pp ** (1 / pp) / ppp ** (1 / ppp)) ** mpf('1.5')
c6 = pi ** mpf('1.5') * gamma(mpf('4.5')) / gamma(6)
coef = C_hls * A**4 * c6 ** (mpf(1) / 3) * (16 * sqrt(3) / 9) / (2 * pi)
eP = -coef**2 / 4
print("P_2.21[psi]      =", E)
print("lower bound e_P  =", eP, "  (D(rho, rho) <= coef sqrt(T), coef =", coef, ")")
print("2 e_P - P[psi]   =", 2 * eP - E, "(positive: binding at nu = 2.21)")
