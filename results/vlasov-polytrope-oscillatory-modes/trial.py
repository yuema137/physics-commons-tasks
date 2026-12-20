"""Floating-point Ritz step (NOT rigorous): produces a trial function
f = sum_a k (E0-E)_+^{k-1+a} w Psi_a(r),  Psi_a(r) = sum_j d[a][j] r^(2j+1),
whose Rayleigh quotient is then enclosed rigorously by ritz_rig.py.
Any coefficients give a valid trial function; floats are only used to choose them."""
import sys, json
import numpy as np
from numpy.polynomial import Legendre, Polynomial
from scipy.linalg import eigh
sys.path.insert(0, __file__.rsplit("/", 2)[0] + "/src")
import rayleigh_ritz2 as rr2


def build(k, alphas, N, nq=3000):
    # replicate rr2.ritz2 but keep the eigenvector
    from kunze_criterion import steady_state
    from rayleigh_ritz import profiles
    from numpy.polynomial.legendre import leggauss
    from numpy.polynomial import legendre as Lg
    st = steady_state(k)
    R = st["R"]
    x, wq = leggauss(nq)
    t = (x + 1) / 2
    r = R * (1 - (1 - t) ** 2); dr = R * 2 * (1 - t) * wq / 2
    y, rho, P, gp, U1 = profiles(st, r)
    s = 2 * (r / R) ** 2 - 1
    B, dB = [], []
    for j in range(N):
        cj = np.zeros(j + 1); cj[j] = 1
        Pj = Lg.legval(s, cj); dPj = Lg.legval(s, Lg.legder(cj)) * 4 * r / R**2
        B.append(r * Pj); dB.append(Pj + r * dPj)
    w = 4 * np.pi * r**2 * dr
    m = rr2.m
    idx = [(a, i) for a in alphas for i in range(N)]
    n = len(idx)
    A = np.zeros((n, n)); Mm = np.zeros((n, n))
    for I, (a, i) in enumerate(idx):
        for J, (b, j) in enumerate(idx):
            p = k - 1 + a + b
            S = m(p + 1, y) / (p + 1); Q = m(p + 2, y) / ((p + 1) * (p + 2)); m0 = m(p, y)
            ja = k * m(k + a, y) / (k + a); jb = k * m(k + b, y) / (k + b)
            f, df, g_, dg = B[i], dB[i], B[j], dB[j]
            Af, Bf, Cf = df, f / r, -U1 * f
            Ag, Bg, Cg = dg, g_ / r, -U1 * g_
            tt = (3 * Q * Af * Ag + 8 * Q * Bf * Bg + 2 * Q * (Af * Bg + Bf * Ag)
                  + m0 * Cf * Cg + S * (Af * Cg + Cf * Ag) + 2 * S * (Bf * Cg + Cf * Bg))
            A[I, J] = np.sum(w * (k * tt - 4 * np.pi * ja * jb * f * g_))
            Mm[I, J] = np.sum(w * k * S * f * g_)
    vals, vecs = eigh(A, Mm)
    v = vecs[:, 0]
    v = v / np.max(np.abs(v))
    gap = 4 * np.pi**2 / st["T_E0_0"] ** 2
    coeffs = {}
    for ai, a in enumerate(alphas):
        poly = Polynomial([0.0])
        for i in range(N):
            # P_i(2x-1) as polynomial in x = (r/R)^2
            px = Legendre.basis(i, domain=[0, 1]).convert(kind=Polynomial)
            poly = poly + v[ai * N + i] * px
        cx = poly.coef
        coeffs[str(a)] = [float(cx[j] / R ** (2 * j)) for j in range(len(cx))]
    return dict(k=k, alphas=list(alphas), N=N, lam_float=float(vals[0]), gap_float=float(gap), coeffs=coeffs)


if __name__ == "__main__":
    k = float(sys.argv[1]); out = sys.argv[2]
    alphas = tuple(float(a) for a in sys.argv[3].split(",")) if len(sys.argv) > 3 else (0.0, 0.5, 1.0)
    N = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    d = build(k, alphas, N)
    print(f"k={k} alphas={alphas} N={N}: float lambda={d['lam_float']:.8f}, float gap={d['gap_float']:.8f}, ratio={d['gap_float']/d['lam_float']:.5f}")
    json.dump(d, open(out, "w"), indent=1)
