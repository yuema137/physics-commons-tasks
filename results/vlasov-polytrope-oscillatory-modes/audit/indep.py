"""Independent float recomputation (audit). Steady state, T(E,L), sampled sup T, Rayleigh quotient."""
import sys, json, math
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import brentq, minimize_scalar
from scipy.special import gamma

def Ck(p):
    return 4*math.sqrt(2)*math.pi*gamma(p+1)*gamma(1.5)/gamma(p+2.5)

class SS:
    def __init__(self, k):
        self.k = k; n = k+1.5; c = Ck(k); self.c = c; self.n = n
        # series start: y = 1 - (2pi/3) c r^2 + ..., m = (4pi/3) c r^3
        r0 = 1e-6
        y0 = 1 - 2*math.pi/3*c*r0**2; m0 = 4*math.pi/3*c*r0**3
        def f(r, z):
            y, m = z
            return [-m/r**2, 4*math.pi*r**2*c*max(y, 0.0)**n]
        ev = lambda r, z: z[0]; ev.terminal = True; ev.direction = -1
        sol = solve_ivp(f, [r0, 50], [y0, m0], method='DOP853', rtol=1e-13, atol=1e-15,
                        events=ev, dense_output=True)
        self.sol = sol
        self.R = sol.t_events[0][0]; self.M = sol.y_events[0][0][1]
        self.E0 = -self.M/self.R
        self.r0 = r0
    def y(self, r):
        if r < self.r0: return 1 - 2*math.pi/3*self.c*r**2
        if r >= self.R: return self.E0 - (-self.M/r)
        return float(self.sol.sol(r)[0])
    def m(self, r):
        if r < self.r0: return 4*math.pi/3*self.c*r**3
        if r >= self.R: return self.M
        return float(self.sol.sol(r)[1])
    def U(self, r):  # U0 = E0 - y
        return self.E0 - self.y(r)

def period(ss, E, L, nq=400):
    F = lambda r: 2*r*r*(E-ss.U(r)) - L
    if L <= 0:
        rm = 0.0
        rp = brentq(lambda r: E-ss.U(r), 0, ss.R) if E < ss.E0 else ss.R
    else:
        res = minimize_scalar(lambda r: -F(r), bounds=(1e-9, ss.R), method='bounded',
                              options={'xatol': 1e-12})
        rc = res.x
        if F(rc) <= 0: return None
        rm = brentq(F, 1e-12, rc, xtol=1e-15); rp = brentq(F, rc, ss.R, xtol=1e-15)
    c = (rp+rm)/2; d = (rp-rm)/2
    x, w = np.polynomial.legendre.leggauss(nq)
    th = x*math.pi/2
    s = 0.0
    for t, wi in zip(th, w):
        r = c + d*math.sin(t)
        G = 2*(E-ss.U(r)) - L/r**2
        s += wi*d*math.cos(t)/math.sqrt(G)
    return 2*s*math.pi/2

def Lmax(ss, E):
    res = minimize_scalar(lambda r: -2*r*r*(E-ss.U(r)), bounds=(1e-9, ss.R), method='bounded',
                          options={'xatol': 1e-12})
    return -res.fun

def sup_sample(ss, nE=40, nL=30):
    Emin = ss.U(0.0)
    best = (0, None)
    for i in range(1, nE+1):
        E = Emin + (ss.E0-Emin)*(1 - (1-i/nE)**2)
        if i == nE: E = ss.E0 - 1e-12
        Lm = Lmax(ss, E)
        for j in range(0, nL):
            L = Lm*(j/nL)**2
            T = period(ss, E, L)
            if T and T > best[0]: best = (T, (E, L, j))
    return best

def rayleigh(ss, d):
    k = ss.k; al = d['alphas']; co = [d['coeffs'][key] for key in d['coeffs']]
    def mom(p, y): return Ck(p)*y**(p+1.5)
    def dens(r):
        y = ss.y(r); m = ss.m(r)
        if y <= 0: return 0.0, 0.0
        U1 = m/r**2
        Psi = [r*sum(c*r**(2*j) for j, c in enumerate(cc)) for cc in co]
        A = [sum(c*(2*j+1)*r**(2*j) for j, c in enumerate(cc)) for cc in co]
        B = [P/r for P in Psi]; C = [-U1*P for P in Psi]
        tot = 0.0; den = 0.0
        for ia, a in enumerate(al):
            for ib, b in enumerate(al):
                p = k-1+a+b
                m0 = mom(p, y); S = mom(p+1, y)/(p+1); Q = mom(p+2, y)/((p+1)*(p+2))
                tot += (3*Q*A[ia]*A[ib] + 8*Q*B[ia]*B[ib] + 2*Q*(A[ia]*B[ib]+B[ia]*A[ib])
                        + m0*C[ia]*C[ib] + S*(A[ia]*C[ib]+C[ia]*A[ib]) + 2*S*(B[ia]*C[ib]+C[ia]*B[ib]))
                den += S*Psi[ia]*Psi[ib]
        J = sum(Psi[ia]*k*mom(k+a, y)/(k+a) for ia, a in enumerate(al))
        w = 4*math.pi*r*r
        return w*(k*tot - 4*math.pi*J*J), w*k*den
    # substitution r = R (1 - s^2)  to smooth the vacuum boundary
    R = ss.R
    fn = lambda s: dens(R*(1-s*s))[0]*2*R*s
    fd = lambda s: dens(R*(1-s*s))[1]*2*R*s
    num = quad(fn, 0, 1, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
    den = quad(fd, 0, 1, limit=400, epsabs=1e-14, epsrel=1e-12)[0]
    return num, den, num/den

if __name__ == "__main__":
    k = float(sys.argv[1]); jf = sys.argv[2]
    ss = SS(k)
    print(f"k={k}: R={ss.R:.12f} M={ss.M:.12f} E0={ss.E0:.12f} rho0(0)={ss.c:.10f}")
    T00 = period(ss, ss.E0, 0.0)
    print(f"T(E0,0)={T00:.10f}  gap(T00)={4*math.pi**2/T00**2:.10f}")
    best = sup_sample(ss)
    print(f"sampled sup T={best[0]:.10f} at {best[1]}")
    d = json.load(open(jf))
    num, den, lam = rayleigh(ss, d)
    print(f"Rayleigh: num={num:.10e} den={den:.10e} lambda={lam:.10f} (json float {d['lam_float']:.10f})")
    print(f"ratio gap(T00)/lambda = {4*math.pi**2/T00**2/lam:.6f}")
