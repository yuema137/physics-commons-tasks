"""Independent floating-point spot-check of the kernel table and of the weights (NOT part of the proof).

For random (x-box, y-cell) pairs: sample points, evaluate K1_reg by a fine quadrature of our own, and
compare with the stored upper bound Abar.  For random cells and s-intervals: compare om with a
quadrature of w_s.  Prints the worst ratio sample/bound (must be <= 1).

usage: python verify2.py <grid> <nparts> <npairs> [cert-file]
"""
import sys
import numpy as np
from scipy.special import erf
from grids import GRIDS

C2 = 4/np.sqrt(2*np.pi); C1 = 1/np.sqrt(2*np.pi)
GX, GW = np.polynomial.legendre.leggauss(8)


def nu(r):
    r = np.maximum(r, 1e-9)
    return 2*np.pi*(np.sqrt(2/np.pi)*np.exp(-r*r/2) + (r + 1/r)*erf(r/np.sqrt(2)))


def quad_phi(f, a, b, sing=True):
    """int_a^b f(phi) dphi, panels graded towards a"""
    if b <= a:
        return 0.0
    br = [a] + [a + (b - a)*2.0**(-n) for n in range(40 if sing else 0, -1, -1)]
    tot = 0.0
    for p, q in zip(br[:-1], br[1:]):
        x = (p + q)/2 + (q - p)/2*GX
        tot += np.sum(f(x)*GW)*(q - p)/2
    return tot


def K1reg(rho, z, rp, zp, phistar):
    def k2(ph):
        u2 = (rho - rp)**2 + (z - zp)**2 + 4*rho*rp*np.sin(ph/2)**2
        D = (rho*rho + z*z) - (rp*rp + zp*zp)
        return C2*np.exp(-u2/8 - D*D/(8*u2))/np.sqrt(u2)

    def k1(ph):
        u2 = (rho - rp)**2 + (z - zp)**2 + 4*rho*rp*np.sin(ph/2)**2
        return C1*np.sqrt(u2)*np.exp(-(rho*rho + z*z + rp*rp + zp*zp)/4)
    return 2*(quad_phi(lambda p: k2(p)*np.cos(p), phistar, np.pi) - quad_phi(lambda p: k1(p)*np.cos(p), 0.0, np.pi))


if __name__ == '__main__':
    name = sys.argv[1]; nparts = int(sys.argv[2]); npairs = int(sys.argv[3])
    g = GRIDS[name]
    re = np.array(g['rho']); ze = np.array(g['z']); nr = len(re)-1; nz = len(ze)-1; nzh = nz//2
    parts = [np.load('tab_%s_%d_%d.npz' % (name, p, nparts)) for p in range(nparts)]
    xs = np.concatenate([p['xs'] for p in parts]); o = np.argsort(xs); xs = xs[o]
    Abar = np.concatenate([p['Abar'] for p in parts])[o]; mnear = np.concatenate([p['mnear'] for p in parts])[o]
    phi_hi = parts[0]['phi_hi']
    print('table', Abar.shape, Abar.dtype, 'min %.3e max %.3e' % (Abar.min(), Abar.max()), 'entries below 1e-200:', int((Abar < 1e-200).sum()))
    Rlo = np.repeat(re[:-1], nz); Rhi = np.repeat(re[1:], nz); Zlo = np.tile(ze[:-1], nr); Zhi = np.tile(ze[1:], nr)
    rng = np.random.default_rng(12345)
    worst = 0.0; nbad = 0
    # half of the pairs: neighbours (within 3 cells), the rest uniform; always include the boxes at the origin
    pairs = [(0, int(np.where((Rlo == 0) & (Zlo == 0))[0][0])), (0, int(np.where((Rlo == 0) & (Zhi == 0))[0][0]))]
    while len(pairs) < npairs:
        i = int(rng.integers(len(xs))); jx = xs[i]
        if rng.random() < 0.5:
            ir = jx//nz + int(rng.integers(-3, 4)); iz = jx % nz + int(rng.integers(-3, 4))
            if not (0 <= ir < nr and 0 <= iz < nz):
                continue
            j = ir*nz + iz
        else:
            j = int(rng.integers(nr*nz))
        pairs.append((i, j))
    for (i, j) in pairs:
        jx = xs[i]; ps = phi_hi[mnear[i, j]] if mnear[i, j] > 0 else 0.0
        smax = 0.0
        for t in range(12):
            if t < 4:      # corners nearest to each other, then random points
                rho = np.clip(0.5*(Rlo[j] + Rhi[j]), Rlo[jx], Rhi[jx]); z = np.clip(0.5*(Zlo[j] + Zhi[j]), Zlo[jx], Zhi[jx])
                rp = np.clip(rho, Rlo[j], Rhi[j]); zp = np.clip(z, Zlo[j], Zhi[j])
                rho += (Rhi[jx] - Rlo[jx])*1e-3*t; zp += 0.0
                rho = np.clip(rho, Rlo[jx], Rhi[jx])
            else:
                rho = rng.uniform(Rlo[jx], Rhi[jx]); z = rng.uniform(Zlo[jx], Zhi[jx]); rp = rng.uniform(Rlo[j], Rhi[j]); zp = rng.uniform(Zlo[j], Zhi[j])
            if ps == 0.0 and (rho - rp)**2 + (z - zp)**2 < 1e-12:
                continue
            smax = max(smax, abs(K1reg(rho, z, rp, zp, ps)))
        ratio = smax/Abar[i, j] if Abar[i, j] > 0 else np.inf
        if ratio > 1:
            nbad += 1
            print('VIOLATION pair', i, j, 'mnear', mnear[i, j], 'sample', smax, 'Abar', Abar[i, j])
        worst = max(worst, ratio)
    print('kernel table: %d pairs checked, worst sample/Abar = %.4f, violations %d' % (len(pairs), worst, nbad))
    if len(sys.argv) > 4:
        c = np.load(sys.argv[4]); k = int(sys.argv[4].split('_k')[1].split('.')[0])
        om = c['om']; sints = c['sints']; zp_e = ze[nzh:]
        worst = 0.0
        for t in range(60):
            n = int(rng.integers(len(sints))); ir = int(rng.integers(nr)); iz = int(rng.integers(nzh)) if t % 2 else 0
            sa, sb = sints[n]
            best = 0.0
            for s in np.linspace(sa, min(sb, 4*np.sqrt(2*np.pi) - 1e-12), 7):
                # int over the cell of w_s rho drho dz, z graded towards 0
                zb = [zp_e[iz]] + [zp_e[iz] + (zp_e[iz+1] - zp_e[iz])*2.0**(-m) for m in range(45, -1, -1)]
                rb = np.linspace(re[ir], re[ir+1], 9)
                tot = 0.0
                for p, q in zip(zb[:-1], zb[1:]):
                    zz = (p + q)/2 + (q - p)/2*GX
                    for p2, q2 in zip(rb[:-1], rb[1:]):
                        rr = (p2 + q2)/2 + (q2 - p2)/2*GX
                        R_, Z_ = np.meshgrid(rr, zz, indexing='ij')
                        a = nu(np.sqrt(R_*R_ + Z_*Z_)) - s
                        tot += np.sum(a/(a*a + k*k*Z_*Z_)*R_*GW[:, None]*GW[None, :])*(q - p)/2*(q2 - p2)/2
                best = max(best, tot)
            worst = max(worst, best/om[n, ir, iz])
            if best > om[n, ir, iz]:
                print('VIOLATION weight', n, ir, iz, best, om[n, ir, iz])
        print('weights: 60 cells checked, worst quadrature/om = %.4f' % worst)
