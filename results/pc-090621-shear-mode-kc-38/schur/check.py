"""Schur-test check for criterion B in the sector S at wavenumber k.

For every s-interval a positive vector q (piecewise constant on the cells, constant qE outside
the grid domain) is constructed in floating point, and then the inequalities
    sum_j A_ij q_j + T_i qE <= theta q_i     (all x-boxes i),
    exterior row <= theta qE
are verified with rigorous upper bounds.  See SOLUTION.md for the statement proved.

usage: python check.py <grid> <k> <nparts> [ns]
output: check_<grid>_k<k>.json (theta per s-interval), cert_<grid>_k<k>.npz (the vectors q, qE and the weights)
"""
import sys, time, json
import numpy as np
from flint import arb, ctx
from ivl import dn, up, arb_lo, arb_hi
from grids import GRIDS
import weights as W

ctx.prec = 80
PI = arb.pi()
C2 = 4/(2*PI).sqrt(); C1 = 1/(2*PI).sqrt()
SLACK = 1.0 + 1e-9        # covers the rounding of the float matrix entries and dot products (n < 1e5 nonnegative terms)


def s_intervals(ns):
    """cover [0, nu0]: ns equal intervals on [0, nu0 - 1/2], then geometric refinement towards nu0;
    the last interval ends at a float upper bound of nu0"""
    nu0 = arb_hi(W.NU0)
    top = nu0 - 0.5
    pts = [top*i/ns for i in range(ns+1)] + [nu0 - 0.5*2.0**(-i) for i in range(1, 7)] + [nu0]
    return list(zip(pts[:-1], pts[1:]))


def load(name, nparts):
    parts = [np.load('tab_%s_%d_%d.npz' % (name, p, nparts)) for p in range(nparts)]
    xs = np.concatenate([p['xs'] for p in parts]); o = np.argsort(xs)
    Abar = np.concatenate([p['Abar'] for p in parts])[o]; mnear = np.concatenate([p['mnear'] for p in parts])[o]
    return xs[o], Abar, mnear, parts[0]['phi_hi']


def run(name, k, nparts, ns=6, Rc=None, verbose=True, maxit=400):
    g = GRIDS[name]
    re = np.array(g['rho']); ze = np.array(g['z']); nr = len(re)-1; nz = len(ze)-1; nzh = nz//2
    xs, Abar, mnear, phi_hi = load(name, nparts)
    Rlo = np.repeat(re[:-1], nz); Rhi = np.repeat(re[1:], nz); Zlo = np.tile(ze[:-1], nr); Zhi = np.tile(ze[1:], nr)
    assert np.array_equal(xs, np.where(Zlo >= 0)[0])
    R0 = g['R']
    assert R0 == re[-1] == ze[-1] == -ze[0]
    assert R0 >= 2.0          # Proposition 11 needs R >= sqrt(2)
    Rc = R0/2 if Rc is None else Rc
    # near-part factor  C2 * 2 sqrt(pi * 2 phi*)
    Sfac = np.array([arb_hi(C2*2*(2*PI*arb(float(p))).sqrt()) for p in phi_hi])
    sints = s_intervals(ns)
    t0 = time.time()
    om, sg = W.cell_weights(g, k, sints)
    assert np.all(np.isfinite(om)) and np.all(om > 0) and np.all(np.isfinite(sg)) and np.all(sg > 0)
    if verbose:
        print('weights done %.1fs' % (time.time()-t0), flush=True)
    # map (ir, iz>=nzh) -> all y cells by mirror symmetry in z
    izfull = np.tile(np.arange(nz), nr); irfull = np.repeat(np.arange(nr), nz)
    izh = np.where(izfull >= nzh, izfull - nzh, nzh - 1 - izfull)
    xmap = (irfull*nzh + izh)            # index of the mirror-equivalent x-box for every y-cell
    # geometry of the cells (Arb): bounds of |eta| on every y-cell (hence on every x-box)
    Zalo = np.minimum(np.abs(Zlo), np.abs(Zhi)); Zahi = np.maximum(np.abs(Zlo), np.abs(Zhi))
    yr_lo = np.array([max(arb_lo((arb(float(a))**2 + arb(float(b))**2).sqrt()), 0.0) for a, b in zip(Rlo, Zalo)])
    yr_hi = np.array([arb_hi((arb(float(a))**2 + arb(float(b))**2).sqrt()) for a, b in zip(Rhi, Zahi)])
    xr_lo = yr_lo[xs]; xr_hi = yr_hi[xs]
    # lower bound of dist(box, exterior), clamped at 0 (Lemma 10(a) needs d >= 0)
    d_i = np.maximum(np.minimum(dn(R0 - Rhi[xs]), dn(R0 - Zhi[xs])), 0.0)
    # exterior constants (Arb)
    nuR0 = W.nu(arb(R0)); WE = 1/(nuR0 - W.NU0)
    Cinf = 4*PI*(8*PI).sqrt()*C2
    I1 = 8*PI*(arb(R0)**2 + 4)*(-arb(R0)**2/4).exp(); I0 = I1/R0
    T = np.empty(len(xs))
    for i in range(len(xs)):
        b1 = 16*PI*C2*(-arb(float(d_i[i]))**2/8).exp()
        if xr_lo[i] > 0:
            b2 = Cinf/arb(float(xr_lo[i]))
            b1 = b1 if arb_hi(b1) < arb_hi(b2) else b2
        T[i] = arb_hi(WE*(b1 + C1*(arb(float(xr_hi[i]))*I0 + I1)))
    # core / outer split for the exterior row
    core = yr_lo < Rc
    Rcp = float(yr_hi[core].max())
    assert Rcp < R0
    WO = arb_hi(1/(W.nu(arb(Rc)) - W.NU0))
    kap1 = C1*(-arb(R0)**2/4).exp()*(R0*(4*PI)**1.5 + 32*PI)
    outfac = arb_hi(arb(WO)*(Cinf/R0 + kap1))
    gap = arb(R0) - arb(Rcp)
    corefac = arb_hi((C2*(-gap**2/4).exp()/gap + C1*(R0 + arb(Rcp))*(-arb(R0)**2/4).exp())*2*PI)
    res = []; qs = []; qEs = []
    for n, (sa, sb) in enumerate(sints):
        omy = om[n].reshape(-1)[xmap]; sgy = sg[n].reshape(-1)[xmap]
        A = np.empty(Abar.shape)                         # float64; rounding covered by SLACK
        for c0 in range(0, len(xs), 512):
            A[c0:c0+512] = Abar[c0:c0+512]*omy[None, :] + Sfac[mnear[c0:c0+512]]*sgy[None, :]
        assert np.all(np.isfinite(A)) and np.all(A >= 0)
        # --- floating-point construction of (q, qE) (not part of the proof): power iteration of the
        # monotone, degree-one homogeneous map G(q, qE) = (A q + T qE, qO outfac + corefac MC)
        outer_x = ~core[xs]
        if n == 0 or True:
            q = np.ones(len(xs)); qE = 1.0
        lam = 0.0
        for it in range(maxit):
            qy = q[xmap]
            g = A @ qy + T*qE
            gE = max(qE, q[outer_x].max())*outfac + corefac*float(np.sum(omy[core]*qy[core]))
            ratio = max((g/q).max(), gE/qE)
            nrm = max(g.max(), gE)
            qn = 0.5*q + 0.5*g/ratio; qEn = 0.5*qE + 0.5*gE/ratio       # damped
            nn = max(qn.max(), qEn)
            q = qn/nn; qE = qEn/nn
            if abs(ratio - lam) < 1e-7*ratio and it > 20:
                break
            lam = ratio
        # --- rigorous evaluation of the inequalities for this (q, qE)
        assert np.all(np.isfinite(q)) and np.all(q > 0) and np.isfinite(qE) and qE > 0
        qy = q[xmap]
        rows = (A @ qy + T*qE)*SLACK
        theta_int = float((rows/q).max())*SLACK
        qO = max(qE, float(q[outer_x].max()))
        MC = float(np.sum(omy[core]*qy[core]))*SLACK
        ext = (qO*outfac + corefac*MC)*SLACK
        theta_ext = ext/qE*SLACK
        res.append(dict(s=(sa, sb), theta_int=theta_int, theta_ext=theta_ext, qE=float(qE), qmax=float(q.max())))
        qs.append(q.copy()); qEs.append(qE)
        if verbose:
            print('k=%g s in [%.4f, %.4f]: theta_int %.4f  theta_ext %.4f  (iterations %d; qmax/qE %.1f)' % (k, sa, sb, theta_int, theta_ext, it+1, q.max()/qE), flush=True)
    np.savez('cert_%s_k%d.npz' % (name, k), sints=np.array(sints), q=np.array(qs), qE=np.array(qEs), om=om, sg=sg,
             theta=np.array([[r['theta_int'], r['theta_ext']] for r in res]))
    return res


if __name__ == '__main__':
    name = sys.argv[1]; k = int(sys.argv[2]); nparts = int(sys.argv[3]); ns = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    res = run(name, k, nparts, ns)
    th = max(max(r['theta_int'], r['theta_ext']) for r in res)
    print('RESULT grid=%s k=%d: max theta = %.4f  -> %s' % (name, k, th, 'CERTIFIED (theta < 1)' if th < 1 else 'not certified'))
    json.dump(res, open('check_%s_k%d.json' % (name, k), 'w'), indent=1)
