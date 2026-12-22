"""Recheck of the constants in the short proof that the mean-field entropy of softened gravity (eps = 1/100, unit
ball) is not concave (review of physics-commons#4231). Floating point; margins are large."""
import numpy as np
from scipy.integrate import quad
eps = 0.01
w = lambda r: (1 + 1e4 * r * r) ** -0.25
Z = sum(quad(lambda r: 4 * np.pi * r * r * np.exp(15 * w(r)), a, b, epsabs=1e-12, epsrel=1e-12)[0]
        for a, b in [(0, 1e-3), (1e-3, 1e-2), (1e-2, 0.1), (0.1, 1)])
print("int_B exp(15 w) =", Z, "(needs <= 64, so that h(rho) <= log 64 - 15 m)")
ms = np.linspace(np.sqrt(0.12) + 1e-9, 1, 2000001)
v = 1.5 * np.log((2 / 3) * (-6 + 50 * ms * ms)) + np.log(64) - 15 * ms
print("sup_m of the upper bound on s_red(-6):", v.max(), "(needs < -1)")
def Q_ball(R, n=4000):
    x, wt = np.polynomial.legendre.leggauss(n); r = (x + 1) / 2 * R; wr = wt / 2 * R
    mass = 4 * np.pi * r * r * wr / (4 / 3 * np.pi * R**3)
    A, B = np.meshgrid(r, r, indexing="ij")
    return mass @ (2 / (np.sqrt((A + B) ** 2 + eps**2) + np.sqrt((A - B) ** 2 + eps**2))) @ mass
for R, e, need in [(9 / 2000, -40.0, -66 / 5), (1.0, 4.0, 3.0)]:
    Q = Q_ball(R); T = (2 / 3) * (e + Q / 2)
    print(f"uniform ball R = {R}: Q = {Q:.5f}, T = {T:.5f}, s_red({e}) >= {1.5 * np.log(T) + np.log(4 / 3 * np.pi * R**3):.5f} (needs > {need})")
print("chord at e = -6 (t = 17/22):", (5 / 22) * (-66 / 5) + (17 / 22) * 3)
