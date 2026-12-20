"""Step 1: Lynden-Bell & Eggleton (1980) self-similar gas model, solved as a
finite-domain BVP exactly as LBE did (outer conditions (3.29), (3.30) imposed
at a large but finite radius R).  Collocation with scipy.solve_bvp.

Variables (x = ln r*):  y = [ln M, ln P, ln V, l],  P = rho v^2, V = v^2,
l = L / (rho r v).  Parameters: c1, alpha  (c2 = a c1, a = (3-alpha)/(3-alpha/2)).

  d lnM/dx = u := r^3 rho / M
  d lnP/dx = -w,  w := M / (r V)
  d lnV/dx = -l
  d l /dx  = r^2 v [c1 - c2 (w - 5 l / 2) / u] - l (1 - w + l/2)

Centre (3.31): M = L = 0, rho = v = 1.  Outer (3.29)-(3.30): l -> alpha-2,
w -> 2 alpha - 2.
"""
import sys
import numpy as np
from scipy.integrate import solve_bvp


def rhs(x, y, p):
    c1, al = p
    a = (3 - al) / (3 - al / 2)
    c2 = a * c1
    lnM, lnP, lnV, l = y
    r = np.exp(x)
    M, P, V = np.exp(lnM), np.exp(lnP), np.exp(lnV)
    rho = P / V
    v = np.sqrt(V)
    u = r**3 * rho / M
    w = M / (r * V)
    dl = r**2 * v * (c1 - c2 * (w - 2.5 * l) / u) - l * (1 - w + l / 2)
    return np.vstack([u, -w, -l, dl])


def centre_state(r0, c1):
    P2 = -1.0 / 6
    V2 = -c1 / 6
    rho2 = P2 - V2
    M = r0**3 / 3 + rho2 * r0**5 / 5
    return np.array([np.log(M), np.log1p(P2 * r0**2), np.log1p(V2 * r0**2),
                     c1 * r0**2 / 3])


def solve(R, r0=1e-3, guess=None, n=400, tol=1e-8):
    x0, x1 = np.log(r0), np.log(R)

    def bc(ya, yb, p):
        c1, al = p
        ys = centre_state(r0, c1)
        r = R
        M, V = np.exp(yb[0]), np.exp(yb[2])
        w = M / (r * V)
        return np.array([ya[0] - ys[0], ya[1] - ys[1], ya[2] - ys[2],
                         ya[3] - ys[3], yb[3] - (al - 2), w - (2 * al - 2)])

    if guess is None:
        x = np.linspace(x0, x1, n)
        r = np.exp(x)
        V = 1.0 / (1 + 0.01 * r**0.2) ** 1   # mild decline
        rho = 1.0 / (1 + r**2 / 2) ** 1.1
        # integrate M
        from scipy.integrate import cumulative_trapezoid
        M = r0**3 / 3 + cumulative_trapezoid(r**3 * rho, x, initial=0)
        l = np.clip(0.0023 * r**2 / 3, 0, 0.2)
        y = np.vstack([np.log(M), np.log(rho * V), np.log(V), l])
        p = np.array([1 / 430, 2.208])
    else:
        x, y, p = guess
    sol = solve_bvp(rhs, bc, x, y, p=p, tol=tol, max_nodes=200000, verbose=0)
    return sol


if __name__ == "__main__":
    prev = None
    for R in [1e2, 3e2, 1e3, 3e3, 1e4, 3e4, 1e5]:
        sol = solve(R, guess=prev)
        c1, al = sol.p
        print(f"R={R:9.0e} status={sol.status} nodes={sol.x.size} c1={c1:.10f} 1/c1={1/c1:.4f} alpha={al:.10f}")
        sys.stdout.flush()
        if sol.status != 0 and prev is None:
            print(sol.message)
        # extend the mesh for the next R
        x1 = np.log(R * (3 if str(R).startswith('1') else 10 / 3))
        xn = np.concatenate([sol.x, np.linspace(sol.x[-1], x1, 60)[1:]])
        yn = sol.sol(np.minimum(xn, sol.x[-1]))
        prev = (xn, yn, sol.p)
