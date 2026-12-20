"""Profile checks on the converged solution: L > 0, rho and V decreasing,
minimum local slope d ln rho / d ln r (LBE: steepens to about -2.4)."""
import numpy as np
from scipy.integrate import solve_ivp
from shoot2 import rhs, centre_series
from bvp_finite import solve
c1, al = 1/428.877447, 2.2063764907
yc = solve_ivp(rhs, (np.log(1e-4), np.log(30)), centre_series(1e-4, c1), method="DOP853",
               rtol=1e-12, atol=1e-14, args=(c1, al), dense_output=True)
x = np.linspace(np.log(1e-3), np.log(30), 4000)
Y = yc.sol(x)
lnrho = Y[1] - Y[2]
s = np.gradient(lnrho, x)
print("min over r in [1e-3,30]: l =", Y[3][1:].min(), " max dlnV/dx =", (-Y[3]).max())
print("min local slope dln rho/dln r =", s.min(), "at r =", np.exp(x[s.argmin()]))
# Large-r part from the finite-domain BVP (R = 2e3)
sol = solve(30.0, tol=1e-9)
prev = sol
for R in [60, 120, 250, 500, 1000, 2000]:
    xe = prev.x[-1]
    xn = np.concatenate([prev.x, np.linspace(xe, np.log(R), 40)[1:]])
    yn = prev.sol(np.minimum(xn, xe)); d = np.maximum(xn - xe, 0); a_ = prev.p[1]
    yn[0] += (3 - a_) * d; yn[1] += (2 - 2 * a_) * d; yn[2] += (2 - a_) * d
    prev = solve(R, guess=(xn, yn, prev.p), tol=1e-9)
xx = prev.x; yy = prev.y
print("BVP R=2000: alpha", prev.p[1], " min l (r>1e-3)", yy[3][1:].min(),
      " monotone rho:", np.all(np.diff(yy[1]-yy[2]) < 0), " monotone V:", np.all(np.diff(yy[2]) < 0))
