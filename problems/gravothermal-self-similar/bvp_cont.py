"""Continuation in R of the finite-domain BVP (LBE's own procedure), with
power-law extrapolation of the mesh.  Shows the finite-R bias in alpha."""
import numpy as np
from bvp_finite import solve

prev = None
R = 30.0
while R <= 2.1e4:
    sol = solve(R, guess=prev, tol=1e-9)
    c1, al = sol.p
    print(f"R={R:10.1f} status={sol.status} nodes={sol.x.size:6d} 1/c1={1/c1:.6f} alpha={al:.9f}", flush=True)
    Rn = R * 1.5
    xe = sol.x[-1]
    xn = np.concatenate([sol.x, np.linspace(xe, np.log(Rn), 40)[1:]])
    yn = sol.sol(np.minimum(xn, xe))
    d = np.maximum(xn - xe, 0)
    yn[0] += (3 - al) * d
    yn[1] += (2 - 2 * al) * d
    yn[2] += (2 - al) * d
    prev = (xn, yn, sol.p)
    R = Rn
