"""Outward-rounded float64 helpers (numpy) for the Schur-test certificate.

Rigor model.  IEEE-754 binary64 with round-to-nearest: each of +, -, *, /, sqrt returns the
floating-point number nearest to the exact result, so the exact result lies between the two
neighbours of the returned value.  `dn(x)` / `up(x)` step one float down / up (np.nextafter),
which turns every such operation into a rigorous lower / upper bound.  No libm function
(exp, sin, ...) is used on arrays: exp(-t) is bounded by a table of exp(-j/64) computed in
Arb ball arithmetic (python-flint) and an alternating Taylor polynomial evaluated with
outward rounding; trigonometric node values come from Arb as well.
"""
import numpy as np
from flint import arb, ctx

ctx.prec = 80
INF = np.inf


def dn(x):
    return np.nextafter(x, -INF)


def up(x):
    return np.nextafter(x, INF)


def arb_lo(x):
    """float lower bound of an arb ball"""
    x = arb(x)
    m = float(x.mid()); r = float(x.rad())
    return float(np.nextafter(m - 2*r - abs(m)*2.0**-52, -INF))


def arb_hi(x):
    x = arb(x)
    m = float(x.mid()); r = float(x.rad())
    return float(np.nextafter(m + 2*r + abs(m)*2.0**-52, INF))


def farb(x):
    """exact arb from a python/numpy float"""
    return arb(float(x))


TMAX = 740.0
_J = int(TMAX*64)
_U = np.empty(_J+1); _L = np.empty(_J+1)
for _j in range(_J+1):
    _e = (arb(-_j)/64).exp()
    _U[_j] = arb_hi(_e); _L[_j] = max(arb_lo(_e), 0.0)


def exp_neg(t):
    """(lo, hi) with lo <= exp(-t) <= hi for every entry of the float array t >= 0 (inf allowed).
    exp(-t) = exp(-j/64) * exp(-d), j = floor(64 t), d = t - j/64 in [0, 1/64) (both exact in
    binary64), and exp(-d) = 1 - d(1 - d/2 (1 - d/3 (1 - (d/4) Y))) with Y in (0, 1]."""
    t = np.asarray(t, dtype=float)
    # precondition t >= 0 (and not NaN).  A negative t would make the table index wrap around
    # (bug found by the partner's audit, 2026-12-22: t = -5e-324 gave exp(-740)); refuse it.
    if not np.all(t >= 0):
        raise ValueError('exp_neg: argument must be >= 0')
    big = t >= TMAX
    tc = np.where(big, TMAX, t)
    j = np.floor(tc*64.0)
    d = tc - j/64.0
    j = j.astype(np.int64)
    X3lo = dn(1.0 - up(d/4.0))
    X2hi = up(1.0 - dn(dn(d/3.0)*X3lo)); X2lo = dn(1.0 - up(d/3.0))
    X1lo = dn(1.0 - up((d/2.0)*X2hi)); X1hi = up(1.0 - dn((d/2.0)*X2lo))
    Phi = up(1.0 - dn(d*X1lo)); Plo = dn(1.0 - up(d*X1hi))
    hi = up(_U[j]*Phi); lo = dn(_L[j]*Plo)
    lo = np.where(big, 0.0, np.maximum(lo, 0.0))
    return lo, hi


def selftest():
    rng = np.random.default_rng(1)
    t = np.concatenate([rng.uniform(0, 50, 2000), rng.uniform(0, 739, 2000), [0.0, 1/64, 739.99]])
    lo, hi = exp_neg(t)
    worst = 0.0
    for ti, l, h in zip(t, lo, hi):
        e = (-farb(ti)).exp()
        assert farb(l) <= e and e <= farb(h), (ti, l, h)
        if l > 0:
            worst = max(worst, (h-l)/l)
    print('exp_neg selftest ok, worst relative width %.2e' % worst)


if __name__ == '__main__':
    selftest()
