"""Kernel table for the Schur test in the sector S (azimuthal number m = 1).

Cylindrical coordinates xi = (rho, 0, z), eta = (rho', phi, z').  Reduced kernel
    K1(x, y) = int_0^{2 pi} (k2 - k1)(xi, eta) cos(phi) dphi = 2 int_0^pi (k2 - k1) cos(phi) dphi,
    k2 = C2 exp(-u^2/8 - Delta^2/(8 u^2))/u,   k1 = C1 u exp(-(|xi|^2 + |eta|^2)/4),
    u^2 = (rho-rho')^2 + (z-z')^2 + 4 rho rho' sin^2(phi/2),   Delta = | |xi|^2 - |eta|^2 |.

For every x-box i and y-cell j of a tensor grid this script computes, with outward rounding,
    Abar[i, j] >= sup_{x in box_i, y in cell_j} | K1_reg(x, y) |,
    mnear[i, j] = number of leading phi-cells declared "near" for the pair,
where K1_reg is K1 with k2 removed on the near phi-cells (phi < PHI[mnear]); the removed part is
bounded separately (see check.py).  A phi-cell is near when the lower bound of u^2 is < tau^2,
tau = TAUFAC * (rho-width of the y-cell).

usage: python ktab.py <grid-name> <ipart> <nparts>
"""
import sys, time
import numpy as np
from flint import arb
from ivl import dn, up, exp_neg, arb_lo, arb_hi, INF
from grids import GRIDS

C2 = 4/(2*arb.pi()).sqrt(); C1 = 1/(2*arb.pi()).sqrt()
C2lo, C2hi = arb_lo(C2), arb_hi(C2)
C1lo, C1hi = arb_lo(C1), arb_hi(C1)


def phi_nodes(g):
    """nodes 0 = phi_0 < ... < phi_M = pi with pi/2 among them (as arb), geometric near 0"""
    M1, M2, phimin = g['M1'], g['M2'], g['phimin']
    half = arb.pi()/2
    nodes = [arb(0)]
    for m in range(M1):
        # geometric from phimin to pi/2
        nodes.append(half*(arb(phimin)/half.mid())**(1 - arb(m)/(M1-1)) if M1 > 1 else half)
    nodes[-1] = half
    for m in range(1, M2+1):
        nodes.append(half + half*m/M2)
    return nodes


def phi_tables(g):
    nodes = phi_nodes(g)
    s_lo = np.array([max(arb_lo((x/2).sin()**2), 0.0) for x in nodes]); s_hi = np.array([arb_hi((x/2).sin()**2) for x in nodes])
    s_lo[0] = 0.0; s_hi[0] = 0.0
    c_lo = []; c_hi = []
    for a, b in zip(nodes[:-1], nodes[1:]):
        c = b.sin() - a.sin()
        c_lo.append(arb_lo(c)); c_hi.append(arb_hi(c))
    c_lo = np.array(c_lo); c_hi = np.array(c_hi)
    M1 = g['M1']
    # sign of cos is fixed on each cell (pi/2 is a node): force the enclosures to respect it
    c_lo[:M1] = np.maximum(c_lo[:M1], 0.0); c_hi[M1:] = np.minimum(c_hi[M1:], 0.0)
    phi_hi = np.array([arb_hi(x) for x in nodes])
    return s_lo, s_hi, c_lo, c_hi, phi_hi


def gfun_lo(A, D):
    """lower bound of A/8 + D^2/(8A) for floats A > 0, D >= 0"""
    return dn(dn(A/8.0) + dn(dn(D*D)/up(8.0*A)))


def gfun_hi(A, D):
    return up(up(A/8.0) + up(up(D*D)/dn(8.0*A)))


def table(g, ipart=0, nparts=1, verbose=True):
    re, ze = np.array(g['rho']), np.array(g['z'])       # edges; z edges symmetric, 0 an edge
    s_lo, s_hi, c_lo, c_hi, phi_hi = phi_tables(g)
    M = len(c_lo)
    nr, nz = len(re)-1, len(ze)-1
    # y-cells
    Rlo = np.repeat(re[:-1], nz); Rhi = np.repeat(re[1:], nz)
    Zlo = np.tile(ze[:-1], nr); Zhi = np.tile(ze[1:], nr)
    Zalo = np.minimum(np.abs(Zlo), np.abs(Zhi)); Zahi = np.maximum(np.abs(Zlo), np.abs(Zhi))
    r2y_lo = dn(dn(Rlo*Rlo) + dn(Zalo*Zalo)); r2y_hi = up(up(Rhi*Rhi) + up(Zahi*Zahi))
    tau = g['taufac']*(Rhi - Rlo); tau2 = tau*tau
    # x-boxes: z >= 0 only
    xsel = np.where(Zlo >= 0)[0]
    xs = xsel[ipart::nparts]
    Abar = np.zeros((len(xs), nr*nz)); mnear = np.zeros((len(xs), nr*nz), dtype=np.uint8)
    t0 = time.time()
    CH = g.get('chunk', 64)
    for c0 in range(0, len(xs), CH):
        ii = xs[c0:c0+CH]
        xRlo = Rlo[ii][:, None]; xRhi = Rhi[ii][:, None]; xZlo = Zlo[ii][:, None]; xZhi = Zhi[ii][:, None]
        xr2lo = r2y_lo[ii][:, None]; xr2hi = r2y_hi[ii][:, None]
        yRlo = Rlo[None, :]; yRhi = Rhi[None, :]; yZlo = Zlo[None, :]; yZhi = Zhi[None, :]
        drlo = np.maximum(0.0, np.maximum(dn(xRlo - yRhi), dn(yRlo - xRhi)))
        drhi = up(np.maximum(xRhi - yRlo, yRhi - xRlo))
        dzlo = np.maximum(0.0, np.maximum(dn(xZlo - yZhi), dn(yZlo - xZhi)))
        dzhi = up(np.maximum(xZhi - yZlo, yZhi - xZlo))
        D2lo = np.maximum(dn(dn(drlo*drlo) + dn(dzlo*dzlo)), 0.0)
        D2hi = up(up(drhi*drhi) + up(dzhi*dzhi))
        P4lo = np.maximum(dn(4.0*xRlo*yRlo), 0.0); P4hi = up(4.0*xRhi*yRhi)     # 4 rho rho'
        Dlo = np.maximum(0.0, np.maximum(dn(xr2lo - r2y_hi[None, :]), dn(r2y_lo[None, :] - xr2hi)))
        Dhi = up(np.maximum(xr2hi - r2y_lo[None, :], r2y_hi[None, :] - xr2lo))
        e1hi = exp_neg(np.maximum(dn(dn(xr2lo + r2y_lo[None, :])/4.0), 0.0))[1]   # upper bound of exp(-(r^2+r'^2)/4)
        e1low = exp_neg(up(up(xr2hi + r2y_hi[None, :])/4.0))[0]
        hi = np.zeros(D2lo.shape); lo = np.zeros(D2lo.shape); mn = np.zeros(D2lo.shape, dtype=np.uint8)
        for m in range(M):
            A = np.maximum(dn(D2lo + dn(P4lo*s_lo[m])), 0.0)          # lower bound of u^2 on the 5-d box
            B = up(D2hi + up(P4hi*s_hi[m+1]))                          # upper bound of u^2
            near = A < tau2[None, :]
            mn += near
            As = np.where(A > 0, A, 1.0)
            # upper bound of k2: exp(-min g) / sqrt(A), g(t, Delta) = t/8 + Delta^2/(8t) on t in [A, B], Delta >= Dlo
            Emin = np.where(A >= Dlo, np.where(A > 0, gfun_lo(As, Dlo), 0.0),
                            np.where(B <= Dlo, gfun_lo(B, Dlo), dn(Dlo/4.0)))
            Emin = np.maximum(Emin, 0.0)
            k2hi = up(up(C2hi*exp_neg(Emin)[1])/dn(np.sqrt(As)))
            k2hi = np.where(A > 0, k2hi, INF)
            # lower bound of k2: exp(-max g) / sqrt(B), max of g over the rectangle at Delta = Dhi, t in {A, B}
            Emax = np.where(A > 0, np.maximum(gfun_hi(As, Dhi), gfun_hi(B, Dhi)), INF)
            k2lo = np.maximum(dn(dn(C2lo*exp_neg(Emax)[0])/up(np.sqrt(B))), 0.0)
            k1hi = up(up(C1hi*up(np.sqrt(B)))*e1hi)
            k1lo = np.maximum(dn(dn(C1lo*dn(np.sqrt(A)))*e1low), 0.0)
            ghi = np.where(near, -k1lo, up(k2hi - k1lo))
            glo = np.where(near, -k1hi, dn(k2lo - k1hi))
            cl, ch = c_lo[m], c_hi[m]
            if cl >= 0:      # cos >= 0 on the cell
                hi = up(hi + np.maximum(up(ghi*ch), up(ghi*cl)))
                lo = dn(lo + np.minimum(dn(glo*cl), dn(glo*ch)))
            else:            # cos <= 0 on the cell
                hi = up(hi + np.maximum(up(glo*cl), up(glo*ch)))
                lo = dn(lo + np.minimum(dn(ghi*cl), dn(ghi*ch)))
        Abar[c0:c0+CH] = up(2.0*np.maximum(hi, -lo))
        mnear[c0:c0+CH] = mn
        if verbose and (c0//CH) % 5 == 0:
            print('  rows %d/%d  %.1fs' % (c0+len(ii), len(xs), time.time()-t0), flush=True)
    assert np.all(np.isfinite(Abar)) and np.all(Abar >= 0)
    return xs, Abar, mnear, phi_hi


if __name__ == '__main__':
    name = sys.argv[1]; ipart = int(sys.argv[2]); nparts = int(sys.argv[3])
    g = GRIDS[name]
    xs, Abar, mnear, phi_hi = table(g, ipart, nparts)
    A32 = np.nextafter(Abar.astype(np.float32), np.float32(np.inf))      # float32 rounded up (still an upper bound)
    assert np.all(A32.astype(np.float64) >= Abar)
    np.savez('tab_%s_%d_%d.npz' % (name, ipart, nparts), xs=xs, Abar=A32, mnear=mnear, phi_hi=phi_hi)
    print('saved', Abar.shape)
