"""Multi-start search for other roots of the matching map (alpha in (2, 2.5)),
plus the Jacobian conditioning at the root found.  Non-rigorous."""
import numpy as np, warnings
from scipy.optimize import fsolve
from shoot2 import mismatch
warnings.filterwarnings("ignore")
kw = dict(rm=10.0, R=1e4, rtol=1e-8)
root = np.array([1/428.877448692, 2.206376490595, np.log(2.953350829), 51.923373])
f = lambda q: mismatch(q, **kw)
# Jacobian at the root (scaled unknowns)
J = np.empty((4, 4)); h = [1e-9, 1e-7, 1e-7, 1e-4]
for i in range(4):
    e = np.zeros(4); e[i] = h[i]
    J[:, i] = (f(root + e) - f(root - e)) / (2 * h[i])
print("Jacobian:\n", J, flush=True)
print("singular values (columns scaled by unknown magnitudes):",
      np.linalg.svd(J * np.array([root[0], 1, 1, 1]), compute_uv=False), flush=True)
found = []
for al0 in [2.02, 2.05, 2.1, 2.15, 2.25, 2.3, 2.35, 2.4, 2.45, 2.48]:
    for c1f in [0.5, 2]:
        for B0 in [50.0]:
            p0 = np.array([c1f / 428.9, al0, np.log(2.95), B0])
            try:
                sol, info, ier, msg = fsolve(f, p0, full_output=True, xtol=1e-12, maxfev=120)
            except Exception as ex:
                continue
            res = np.abs(f(sol)).max()
            if ier == 1 or res < 1e-7:
                found.append((al0, c1f, B0, sol[1], 1 / sol[0], np.exp(sol[2]), sol[3], res))
                print(f"start alpha={al0} c1x{c1f} B0={B0}: alpha={sol[1]:.9f} 1/c1={1/sol[0]:.5f} A={np.exp(sol[2]):.6f} B={sol[3]:.3f} res={res:.1e}", flush=True)
print("distinct alphas:", sorted(set(round(x[3], 6) for x in found)))
