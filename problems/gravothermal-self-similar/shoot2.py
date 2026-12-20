"""Step 2: two-sided shooting for the LBE (1980) self-similar gas model, with
the boundary condition at infinity imposed through the asymptotic expansion
(power law + the decaying halo mode of LBE Appendix 1, eq. (A4)).

Unknowns: c1, alpha (centre side), ln A, B (infinity side).
Matching of y = [ln M, ln P, ln V, l] at r = r_m.
Centre side: DOP853 (non-stiff for r <~ 30).  Outer side: Radau (the
conduction mode grows outward like exp(const r^(3-alpha/2)), so it is
integrated inward only, where it decays).
"""
import sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve
from bvp_finite import rhs as rhs_vec


def rhs(x, y, c1, al):
    return rhs_vec(x, y.reshape(4, 1) if y.ndim == 1 else y, (c1, al)).ravel()


def jac(x, y, c1, al, h=1e-7):
    f0 = rhs(x, y, c1, al)
    J = np.empty((4, 4))
    for i in range(4):
        yy = y.copy(); yy[i] += h
        J[:, i] = (rhs(x, yy, c1, al) - f0) / h
    return J


def centre_series(r0, c1):
    # higher-order centre series is not needed at r0 = 1e-4 (error ~ r0^4)
    P2 = -1.0 / 6; V2 = -c1 / 6; rho2 = P2 - V2
    M = r0**3 / 3 + rho2 * r0**5 / 5
    return np.array([np.log(M), np.log1p(P2 * r0**2), np.log1p(V2 * r0**2), c1 * r0**2 / 3])


def lam_decay(al):
    return (2.5 - al) + np.sqrt((2.5 - al) ** 2 + 1.2 * (al - 1))


def outer_state(R, lnA, B, al):
    a = (3 - al) / (3 - al / 2)
    lam = lam_decay(al)
    A = np.exp(lnA)
    m = B * R ** (-lam)
    k = 1 - lam / (3 - al)
    uu = (2.0 / 3) * (k + 1 / a) * m
    lnM = np.log(A * R ** (3 - al) / (3 - al)) + m
    lnrho = np.log(A) - al * np.log(R) + k * m
    lnV = np.log(A * R ** (2 - al) / (2 * (al - 1) * (3 - al))) + uu
    l = (al - 2) + lam * uu
    return np.array([lnM, lnrho + lnV, lnV, l])


def mismatch(p, rm=10.0, r0=1e-4, R=1e6, rtol=1e-12, ret=False):
    c1, al, lnA, B = p
    xm = np.log(rm)
    yc = solve_ivp(rhs, (np.log(r0), xm), centre_series(r0, c1), method="DOP853",
                   rtol=rtol, atol=1e-14, args=(c1, al))
    yo = solve_ivp(rhs, (np.log(R), xm), outer_state(R, lnA, B, al), method="Radau",
                   rtol=rtol, atol=1e-14, args=(c1, al), jac=jac)
    d = yc.y[:, -1] - yo.y[:, -1]
    if ret:
        return d, yc, yo
    return d


if __name__ == "__main__":
    c1, al = 1 / 428.877451, 2.206376491
    yc = solve_ivp(rhs, (np.log(1e-4), np.log(30)), centre_series(1e-4, c1), method="DOP853",
                   rtol=1e-12, atol=1e-14, args=(c1, al), dense_output=True)
    for r in [5, 10, 20, 30]:
        y = yc.sol(np.log(r)); rho = np.exp(y[1] - y[2])
        print("r", r, "rho r^alpha", rho * r**al, "l", y[3])
    lnA0 = np.log(np.exp(yc.sol(np.log(30))[1] - yc.sol(np.log(30))[2]) * 30**al)
    p = np.array([c1, al, lnA0, 0.0])
    for R in [1e5, 1e6, 1e7]:
        for rm in [5.0, 10.0, 20.0]:
            sol, info, ier, msg = fsolve(lambda q: mismatch(q, rm=rm, R=R), p, full_output=True, xtol=1e-14)
            res = mismatch(sol, rm=rm, R=R)
            print(f"R={R:.0e} rm={rm:4.1f} ier={ier} c1^-1={1/sol[0]:.9f} alpha={sol[1]:.12f} A={np.exp(sol[2]):.9f} B={sol[3]:.6f} |res|={np.abs(res).max():.1e}", flush=True)
            p = sol
