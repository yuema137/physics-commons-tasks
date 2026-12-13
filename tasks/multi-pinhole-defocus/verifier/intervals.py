"""Outward-rounded binary64 intervals; no transcendental library is trusted.

Requires IEEE-754 round-to-nearest binary64 basic NumPy arithmetic, with
subnormals enabled. Each elementary operation is widened with nextafter.
"""
from fractions import Fraction
from math import factorial
import numpy as np


def down(x):
    return np.nextafter(x, -np.inf)


def up(x):
    return np.nextafter(x, np.inf)


def exact(x):
    a = np.asarray(x, dtype=np.float64)
    return a, a


def rational(x):
    q = Fraction(x)
    f = float(q)
    if not np.isfinite(f):
        raise ValueError("nonfinite rational conversion")
    p = Fraction.from_float(f)
    return np.asarray(down(f) if p > q else f), np.asarray(up(f) if p < q else f)


def add(a, b):
    return down(a[0] + b[0]), up(a[1] + b[1])


def neg(a):
    return -a[1], -a[0]


def sub(a, b):
    return add(a, neg(b))


def mul(a, b):
    p = np.broadcast_arrays(a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return down(np.minimum.reduce(p)), up(np.maximum.reduce(p))


def div(a, b):
    if np.any((b[0] <= 0) & (b[1] >= 0)):
        raise ValueError("interval division by zero")
    return mul(a, (down(1.0 / b[1]), up(1.0 / b[0])))


def square(a):
    lo = np.minimum(a[0] * a[0], a[1] * a[1])
    lo = np.where((a[0] <= 0) & (a[1] >= 0), 0.0, down(lo))
    return lo, up(np.maximum(a[0] * a[0], a[1] * a[1]))


def total(a, axis=-1):
    """Pairwise sum, widening every addition (no BLAS/reduction error assumption)."""
    lo, hi = (np.moveaxis(v, axis, -1) for v in a)
    while lo.shape[-1] > 1:
        n = lo.shape[-1]
        stop = n - n % 2
        ll = down(lo[..., :stop:2] + lo[..., 1:stop:2])
        hh = up(hi[..., :stop:2] + hi[..., 1:stop:2])
        if stop != n:
            ll = np.concatenate((ll, lo[..., -1:]), axis=-1)
            hh = np.concatenate((hh, hi[..., -1:]), axis=-1)
        lo, hi = ll, hh
    return lo[..., 0], hi[..., 0]


# Decimal truncation and its next decimal unit enclose pi.
_PI_DIGITS = "3.1415926535897932384626433832795028841971693993751058209749445923078164062862089986280348253421170679"
_p = Fraction(_PI_DIGITS)
PI = (rational(_p)[0], rational(_p + Fraction(1, 10**100))[1])
HALF_PI = mul(PI, rational("1/2"))


def sincos(a):
    """Interval sine and cosine using range reduction and degree-25/24 Taylor.

    Range-reduction indices are suggestions only; the reduced interval is checked.
    The Lagrange remainders below apply when its absolute value is at most one.
    """
    mid = (a[0] + a[1]) * 0.5
    k = np.rint(mid / float(HALF_PI[0])).astype(np.int64)
    z = sub(a, mul(exact(k), HALF_PI))
    if np.any(np.maximum(np.abs(z[0]), np.abs(z[1])) > 1):
        raise ValueError("trigonometric range reduction too wide")
    z2 = neg(square(z))
    st, ct = z, exact(np.ones_like(mid))
    ss, cc = st, ct
    for j in range(1, 13):
        st = div(mul(st, z2), exact((2*j)*(2*j+1)))
        ct = div(mul(ct, z2), exact((2*j-1)*(2*j)))
        ss, cc = add(ss, st), add(cc, ct)
    sr = rational(Fraction(1, factorial(27)))[1]
    cr = rational(Fraction(1, factorial(26)))[1]
    ss = down(ss[0]-sr), up(ss[1]+sr)
    cc = down(cc[0]-cr), up(cc[1]+cr)
    sl, sh, cl, ch = (np.empty_like(mid) for _ in range(4))
    for j, (s, c) in enumerate(((ss, cc), (cc, neg(ss)), (neg(ss), neg(cc)), (neg(cc), ss))):
        mask = k % 4 == j
        sl[mask], sh[mask] = s[0][mask], s[1][mask]
        cl[mask], ch[mask] = c[0][mask], c[1][mask]
    return (sl, sh), (cl, ch)
