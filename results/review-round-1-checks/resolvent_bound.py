"""Numerical evaluation of N(k) = sup_xi int |K|(xi, eta) / |nu(eta) - nu0 + i k eta_z| d eta for the hard-sphere
linearized collision operator (kernel |(xi - xi*) . omega| over the whole sphere, unit Maxwellian).
If N(k) < 1 there is no eigenvalue of L - i k xi_z in (-nu0, 0]. |K| <= k1 + k2 (Grad's kernels)."""
import numpy as np
from scipy.special import erf
from scipy.integrate import quad
def nu(s):
    s = np.maximum(s, 1e-12)
    return 2 * np.pi * (np.sqrt(2 / np.pi) * np.exp(-s * s / 2) + (s + 1 / s) * erf(s / np.sqrt(2)))
nu0 = 4 * np.sqrt(2 * np.pi)
c1 = 2 * np.pi * (2 * np.pi) ** -1.5
def k1(xi, eta):
    return c1 * np.linalg.norm(xi - eta, axis=-1) * np.exp(-(np.sum(xi * xi, -1) + np.sum(eta * eta, -1)) / 4)
def k2_shape(xi, eta):
    u = np.linalg.norm(xi - eta, axis=-1)
    d = np.sum(xi * xi, -1) - np.sum(eta * eta, -1)
    return np.exp(-u * u / 8 - d * d / (8 * u * u)) / u
# fix the constant of k2 from K sqrt(M) = nu sqrt(M)  (collision invariant), at xi = 0 and check at other xi
def radial_int(f, xi, n=(160, 48, 48), R=14.0):
    # spherical coordinates centred at xi
    x, w = np.polynomial.legendre.leggauss(n[0]); r = (x + 1) / 2 * R; wr = w / 2 * R
    x, w = np.polynomial.legendre.leggauss(n[1]); ct = x; wt = w
    ph = (np.arange(n[2]) + 0.5) * 2 * np.pi / n[2]; wp = 2 * np.pi / n[2]
    Rr, Ct, Ph = np.meshgrid(r, ct, ph, indexing='ij'); St = np.sqrt(1 - Ct * Ct)
    eta = xi + np.stack([Rr * St * np.cos(Ph), Rr * St * np.sin(Ph), Rr * Ct], -1)
    W = (wr * r * r)[:, None, None] * wt[None, :, None] * wp
    return np.sum(W * f(np.broadcast_to(xi, eta.shape), eta))
sqM = lambda e: (2 * np.pi) ** -0.75 * np.exp(-np.sum(e * e, -1) / 4)
cs = []
for s in (0.0, 1.0, 2.5):
    xi = np.array([s, 0.0, 0.0])
    a = radial_int(lambda X, E: k2_shape(X, E) * sqM(E), xi); b = radial_int(lambda X, E: k1(X, E) * sqM(E), xi)
    cs.append((nu(np.array(s)) * sqM(xi) + b) / a)
print('c2 from the collision-invariant identity at |xi| = 0, 1, 2.5:', cs)
c2 = cs[0]
def N_at(xi, k, nr=140, nph=40, ns=260, Rmax=12.0, Z=12.0):
    x, w = np.polynomial.legendre.leggauss(nr); rho = ((x + 1) / 2) ** 2 * Rmax; wr = w / 2 * 2 * ((x + 1) / 2) * Rmax
    ph = (np.arange(nph) + 0.5) * 2 * np.pi / nph; wp = 2 * np.pi / nph
    x, ws = np.polynomial.legendre.leggauss(ns)
    tot = 0.0
    for r_, wr_ in zip(rho, wr):
        A = float(nu(np.array(r_)) - nu0) + 1e-9
        smax = np.arcsinh(k * Z / A); s = x * smax; wss = ws * smax
        z = A / k * np.sinh(s); jac = A / k * np.cosh(s)
        Zm, Pm = np.meshgrid(z, ph, indexing='ij')
        eta = np.stack([r_ * np.cos(Pm), r_ * np.sin(Pm), Zm], -1)
        X = np.broadcast_to(xi, eta.shape)
        ker = k1(X, eta) + c2 * k2_shape(X, eta)
        den = np.sqrt((nu(np.linalg.norm(eta, axis=-1)) - nu0) ** 2 + (k * Zm) ** 2)
        tot += wr_ * r_ * np.sum((wss * jac)[:, None] * wp * ker / den)
    return tot
for k in (1e2, 1e3, 1e4, 1e5, 1e6):
    vals = []
    for xi in ([0, 0, 0], [0.5, 0, 0], [1.5, 0, 0], [3, 0, 0], [0, 0, 0.5], [0, 0, 2], [1, 0, 1], [0.2, 0, 0.05], [5, 0, 0]):
        vals.append(N_at(np.array(xi, float) + 1e-7, k))
    print(f"k = {k:8.0f}: max over sample xi of the integral = {max(vals):.4f}   (claimed bound 1300/sqrt(2k) = {1300/np.sqrt(2*k):.3f})  values {np.round(vals,4).tolist()}")
