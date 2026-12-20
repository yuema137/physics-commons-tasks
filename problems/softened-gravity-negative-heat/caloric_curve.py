"""Floating-point radial caloric curve for the softened-gravity mean-field model.

Unit ball, U(q,q') = -1/sqrt(|q-q'|^2 + eps^2), eps = 0.01.
Solves rho = exp(-Phi[rho]/T)/Z with T = (2/3)(e - W[rho]) by damped iteration
at fixed energy e (microcanonical), on two branches. Prints
S = -int rho ln rho + (3/2) ln T, which equals s(e) up to an additive constant
on a critical point. Not rigorous: radial symmetry is assumed, no error bounds,
and a critical point need not be the global maximizer.
"""
import numpy as np
np.seterr(all="ignore")
eps, n, c = 0.01, 500, 7.0
x, w = np.polynomial.legendre.leggauss(n)
u, wu = (x + 1) / 2, w / 2
r = np.sinh(c * u) / np.sinh(c)
vol = 4 * np.pi * r**2 * c * np.cosh(c * u) / np.sinh(c) * wu
R, Rp = np.meshgrid(r, r, indexing="ij")
# shell-averaged kernel
K = -2 / (np.sqrt((R + Rp) ** 2 + eps**2) + np.sqrt((R - Rp) ** 2 + eps**2))

def state(rho, e):
    Phi = K @ (vol * rho)
    W = 0.5 * np.sum(vol * rho * Phi)
    return Phi, W, (2 / 3) * (e - W)

def solve(e, rho, damp=0.1, it=60000):
    d = np.inf
    for _ in range(it):
        Phi, W, T = state(rho, e)
        if T <= 0:
            return None
        new = np.exp(-(Phi - Phi.min()) / T)
        new /= np.sum(vol * new)
        d = np.max(np.abs(new - rho) / (rho + 1e-300) * (vol * rho > 1e-14))
        rho = (1 - damp) * rho + damp * new
        if d < 1e-10:
            break
    Phi, W, T = state(rho, e)
    S = -np.sum(vol * rho * np.log(rho + 1e-300)) + 1.5 * np.log(T)
    return rho, T, W, S, d

print("gas branch (continued downward from e = 1)")
rho = np.ones(n) / (4 * np.pi / 3)
for e in np.arange(1.0, -0.31, -0.1):
    rho, T, W, S, d = solve(e, rho)
    print(f"e={e:6.2f} T={T:.4f} W={W:.4f} S={S:.5f} rho(0)={rho[0]:.3e} res={d:.0e}")
print("core-halo branch (reached at e = -0.4, continued both ways)")
rho0 = solve(-0.4, rho)[0]
for grid in (np.arange(-0.4, -0.75, -0.1), np.arange(-0.3, 0.05, 0.1)):
    rho = rho0.copy()
    for e in grid:
        rho, T, W, S, d = solve(e, rho)
        print(f"e={e:6.2f} T={T:.4f} W={W:.4f} S={S:.5f} rho(0)={rho[0]:.3e} res={d:.0e}")
