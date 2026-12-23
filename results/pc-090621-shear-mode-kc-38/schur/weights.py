"""Weights for the Schur test (Arb ball arithmetic, python-flint).

w_s(rho, z) = a/(a^2 + k^2 z^2), a = nu(r) - s, r^2 = rho^2 + z^2, for s in [sa, sb] subset [0, nu0].
For a sub-rectangle [rho1, rho2] x [z1, z2], 0 <= z1 < z2, with a in [alo, ahi] on it,
    sup_a a/(a^2 + b^2) = alo/(alo^2+b^2) (b <= alo),  1/(2b) (alo <= b <= ahi),  ahi/(ahi^2+b^2) (b >= ahi),
and 1/(2b) is an upper bound for every b, so integrating the three pieces between break points
zA <= alo/k and zB >= ahi/k gives an upper bound Omega of sup_{rho, s} int_{z1}^{z2} w_s dz.
For z1 = 0 there is the second bound U = (pi/4 + 1)/k + (nu0/6) z2/k^2, uniform in s < nu0 and rho
(Lemma W in SOLUTION.md); the smaller of the two is used.
"""
import numpy as np
from flint import arb, ctx
from ivl import arb_lo, arb_hi, up, dn

ctx.prec = 80
PI = arb.pi()
NU0 = 4*(2*PI).sqrt()


def nu(r):
    """nu(r) for an arb r >= 0 (exact zero allowed)"""
    if r == 0:
        return NU0
    return 2*PI*((2/PI).sqrt()*(-r*r/2).exp() + (r + 1/r)*(r/arb(2).sqrt()).erf())


_nucache = {}


def nu_bounds(rho, z):
    """(float lower bound, float upper bound) of nu(sqrt(rho^2+z^2)), rho, z floats"""
    key = (rho, z)
    if key not in _nucache:
        v = nu((arb(rho)**2 + arb(z)**2).sqrt())
        _nucache[key] = (arb_lo(v), arb_hi(v))
    return _nucache[key]


def omega_sub(k, sa, sb, nlo, nhi, z1, z2):
    """float upper bound of sup over s in [sa, sb] and rho of int_{z1}^{z2} w_s dz, given
    nlo <= nu <= nhi on the sub-rectangle (floats), 0 <= z1 < z2 (floats), k integer."""
    alo = arb(nlo) - arb(sb); ahi = arb(nhi) - arb(sa)
    env = None
    pos = alo > 0
    if pos or z1 > 0:
        tot = arb(0)
        zB = arb_hi(ahi/k)
        if pos:
            zA = max(arb_lo(alo/k), 0.0)
            e1 = min(z2, zA)
            if e1 > z1:
                tot += ((k*arb(e1)/alo).atan() - (k*arb(z1)/alo).atan())/k
            b2 = max(z1, zA)
        else:
            b2 = z1
        e2 = min(z2, zB)
        if e2 > b2:
            tot += (arb(e2)/arb(b2)).log()/(2*k)
        b3 = max(z1, zB)
        if z2 > b3:
            tot += ((k*arb(z2)/ahi).atan() - (k*arb(b3)/ahi).atan())/k
        env = arb_hi(tot)
    if z1 == 0:
        U = arb_hi((PI/4 + 1)/k + NU0/6*arb(z2)/(arb(k)**2))
        return U if env is None else min(env, U)
    return env


def cell_weights(g, k, sints, nsr=4, nsz=4, ngeo=8, verbose=False):
    """For every y-cell with z >= 0 (rho-index ir, z-index iz >= nz/2) and every s-interval:
       omega >= sup_s int_cell rho w_s drho dz,
       sigma = sum_n (f_(n) - f_(n+1)) sqrt(cumarea_(n))   (layer-cake data for the near part),
    returned as float arrays of shape (len(sints), nr, nzh)."""
    re = g['rho']; ze = g['z']; nr = len(re)-1; nz = len(ze)-1; nzh = nz//2
    zp = ze[nzh:]
    om = np.zeros((len(sints), nr, nzh)); sg = np.zeros((len(sints), nr, nzh))
    for ir in range(nr):
        rs = [re[ir] + (re[ir+1]-re[ir])*i/nsr for i in range(nsr)] + [re[ir+1]]
        areas = [arb_hi((arb(rs[i+1])**2 - arb(rs[i])**2)/2) for i in range(nsr)]
        for iz in range(nzh):
            z1, z2 = zp[iz], zp[iz+1]
            if z1 == 0:
                zs = [0.0] + [z2*2.0**(-n) for n in range(ngeo, -1, -1)]
            else:
                zs = [z1 + (z2-z1)*i/nsz for i in range(nsz)] + [z2]
            for n, (sa, sb) in enumerate(sints):
                f = []
                for i in range(nsr):
                    tot = 0.0
                    for jz in range(len(zs)-1):
                        nlo = nu_bounds(rs[i], zs[jz])[0]; nhi = nu_bounds(rs[i+1], zs[jz+1])[1]
                        tot = float(up(tot + omega_sub(k, sa, sb, nlo, nhi, zs[jz], zs[jz+1])))
                    f.append(tot)
                om[n, ir, iz] = sum_up([f[i]*areas[i] for i in range(nsr)])
                order = sorted(range(nsr), key=lambda i: -f[i])
                cum = 0.0; s = 0.0
                for q, i in enumerate(order):
                    cum = float(up(cum + areas[i]))
                    fn = f[order[q+1]] if q+1 < nsr else 0.0
                    s = float(up(s + up(up(f[i] - fn)*up(np.sqrt(cum)))))
                sg[n, ir, iz] = s
        if verbose:
            print('  weights: rho cell %d/%d' % (ir+1, nr), flush=True)
    return om, sg


def sum_up(xs):
    s = 0.0
    for x in xs:
        s = float(up(s + up(x)))
    return s
