"""Independent floating-point cross-checks of the certificate (NOT part of the proof).

(i)  normalisation / sector reduction: int K1(x, y) f0(y) dm(y) = nu(|x|) f0(x), f0 = rho exp(-r^2/4);
(ii) the true Schur quantity I(x, s)/q(x) = int |K1(x, y)| w_s(y) q(y) dm(y) / q(x) for the stored q
     of a certified run, at sample points; it must lie below the certified theta.
Own quadrature (graded Gauss-Legendre panels), no code shared with ktab.py / weights.py / check.py.

usage: python verify1.py <grid> <k> [interval-index]
"""
import sys
import numpy as np
from scipy.special import erf
from grids import GRIDS

C2 = 4/np.sqrt(2*np.pi); C1 = 1/np.sqrt(2*np.pi); NU0 = 4*np.sqrt(2*np.pi)
GX, GW = np.polynomial.legendre.leggauss(6)


def nu(r):
    r = np.maximum(r, 1e-9)
    return 2*np.pi*(np.sqrt(2/np.pi)*np.exp(-r*r/2) + (r + 1/r)*erf(r/np.sqrt(2)))


def panels(breaks):
    """Gauss nodes and weights on consecutive panels"""
    b = np.asarray(breaks); a = b[:-1]; c = b[1:]
    x = (a[:, None] + c[:, None])/2 + (c - a)[:, None]/2*GX[None, :]
    w = (c - a)[:, None]/2*GW[None, :]
    return x.ravel(), w.ravel()


def graded(lo, hi, centre, nlev=34):
    """break points on [lo, hi] geometrically graded towards `centre`"""
    pts = {lo, hi}
    if lo < centre < hi:
        pts.add(centre)
    for n in range(nlev):
        d = 2.0**(-n)*max(hi - lo, 1.0)
        for p in (centre - d, centre + d):
            if lo < p < hi:
                pts.add(p)
    return sorted(pts)


PHB = [0.0] + [np.pi*2.0**(-n) for n in range(44, -1, -1)]
PH, PW = panels(PHB)
SIN2 = np.sin(PH/2)**2; COS = np.cos(PH)


def K1(rho, z, rp, zp):
    """K1(x, y) for arrays rp, zp (same shape)"""
    d2 = (rho - rp)**2 + (z - zp)**2
    u2 = d2[..., None] + 4*rho*rp[..., None]*SIN2
    u2 = np.maximum(u2, 1e-300)
    D = (rho*rho + z*z) - (rp*rp + zp*zp)
    k2 = C2*np.exp(-u2/8 - (D*D)[..., None]/(8*u2))/np.sqrt(u2)
    k1 = C1*np.sqrt(u2)*np.exp(-(rho*rho + z*z + rp*rp + zp*zp)/4)[..., None]
    return 2*np.sum((k2 - k1)*COS*PW, axis=-1)


def ygrid(rho, z, R=14.0):
    rb = graded(0.0, R, rho)
    zb = sorted(set(graded(-R, R, z)) | set(graded(-R, R, 0.0, 40)))
    rx, rw = panels(rb); zx, zw = panels(zb)
    return rx, rw, zx, zw


def kernel_on_grid(rho, z):
    rx, rw, zx, zw = ygrid(rho, z)
    Kxy = np.empty((len(rx), len(zx)))
    for i in range(0, len(rx), 8):
        RP, ZP = np.meshgrid(rx[i:i+8], zx, indexing='ij')
        Kxy[i:i+8] = K1(rho, z, RP, ZP)
    return rx, rw, zx, zw, Kxy


def qfun(g, q, qE):
    re = np.array(g['rho']); ze = np.array(g['z']); nr = len(re)-1; nz = len(ze)-1; nzh = nz//2
    zp = ze[nzh:]

    def f(rp, zz):
        za = np.abs(zz)
        ir = np.searchsorted(re, rp, side='right') - 1
        iz = np.searchsorted(zp, za, side='right') - 1
        out = (rp >= re[-1]) | (za >= zp[-1])
        ir = np.clip(ir, 0, nr-1); iz = np.clip(iz, 0, nzh-1)
        return np.where(out, qE, q[ir*nzh + iz])
    return f


if __name__ == '__main__':
    name = sys.argv[1]; k = int(sys.argv[2])
    g = GRIDS[name]
    c = np.load('cert_%s_k%d.npz' % (name, k))
    th = c['theta'].max(axis=1)
    n = int(sys.argv[3]) if len(sys.argv) > 3 else int(np.argmax(th))
    sa, sb = c['sints'][n]
    print('grid %s k %d interval %d: s in [%.4f, %.4f], certified theta %.4f' % (name, k, n, sa, sb, th[n]))
    qf = qfun(g, c['q'][n], float(c['qE'][n]))
    pts = [(0.02, 0.02), (0.35, 0.01), (1.05, 0.02), (1.55, 0.05), (2.05, 0.35), (0.55, 1.05), (3.05, 0.05), (1.05, 2.55), (5.1, 0.1), (0.15, 6.1)]
    for (rho, z) in pts:
        rx, rw, zx, zw, Kxy = kernel_on_grid(rho, z)
        RP, ZP = np.meshgrid(rx, zx, indexing='ij'); W2 = rw[:, None]*zw[None, :]*RP
        r = np.sqrt(RP*RP + ZP*ZP)
        f0 = RP*np.exp(-r*r/4)
        lhs = np.sum(Kxy*f0*W2); rhs = nu(np.sqrt(rho*rho + z*z))*rho*np.exp(-(rho*rho + z*z)/4)
        Q = qf(RP, ZP); qx = float(qf(np.array(rho), np.array(z)))
        out = []
        for s in (sa, 0.5*(sa + sb), min(sb, NU0 - 1e-9)):
            a = nu(r) - s
            w = a/(a*a + k*k*ZP*ZP)
            out.append(np.sum(np.abs(Kxy)*w*Q*W2)/qx)
        print('x = (%.2f, %.2f): K f0 / (nu f0) = %.6f ;  I(x,s)/q(x) at s = sa, mid, sb: %.4f %.4f %.4f ; frac of K1<0 mass %.2e'
              % (rho, z, lhs/rhs, out[0], out[1], out[2], np.sum(np.minimum(Kxy, 0)*W2)/np.sum(np.abs(Kxy)*W2)), flush=True)
