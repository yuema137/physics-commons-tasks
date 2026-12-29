"""Exact transverse recursion. Run with Python 3, assertions enabled."""
from fractions import Fraction as F
import json
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")


def product(z, w):
    x, y = z
    u, v = w
    return x*u - y*v, x*v + y*u


def blend(z, w, t):
    """Weighted sum (1-t)z + tw of Gaussian integer quotients."""
    p, q = t.numerator, t.denominator
    assert 0 <= p <= q
    if p == 0:
        return z
    if p == q:
        return w
    a, b = product(z[0], w[1])
    c, d = product(w[0], z[1])
    den = product(z[1], w[1])
    return ((q-p)*a+p*c, (q-p)*b+p*d), (q*den[0], q*den[1])


def components(z):
    (x, y), (u, v) = z
    return F(x*u+y*v, u*u+v*v), F(y*u-x*v, u*u+v*v)


A = ((-4, 1), (1, 0))
B = ((4, 3), (1, 0))
target = F(2, 5)


def add_b(f, x, y, t):
    return f*(1-t), blend(x, B, t), blend(y[::-1], B[::-1], t)[::-1]


def weight(value):
    assert type(value) is int and 0 <= value <= 100000
    return F(value, 100000)


def evaluate(node, root=False):
    frac, *steps = node
    f, x, y = add_b(F(1), A, A, 1-weight(frac))
    for i, (r, t, child) in enumerate(steps):
        r = weight(r)
        if r:
            g, u, v = evaluate(child)
            f = (1-r)*f + r*g
            x, y = blend(x, v, r), blend(y, u, r)
        else:
            assert child is None
        if root and i == len(steps)-1:
            assert t is None and target < f < 1
            t = 1-target/f
            assert F(".05227") < t < F(".05228")
        else:
            t = weight(t)
        f, x, y = add_b(f, x, y, t)
    return f, x, y


tree = json.loads(Path(__file__).with_name("tree.json").read_text())
f, x, y = evaluate(tree, True)
assert f == target
zx, zy = components(blend(x, y, F(1, 2)))
mx, my = F(-22, 13), F(46, 13)
cx, cy = F(244, 485), F(3071, 485)
dx, dy = cx-mx, cy-my
h = ((zy-my)*dx - (zx-mx)*dy)/(dx*dx+dy*dy)
for name, value, lo in (("Re z", zx, -1297268144434),
                        ("Im z", zy, 5503510722645),
                        ("H", h, 254331280964)):
    assert lo < value*10**12 < lo+1
    print(name, "strictly between", lo, "and", lo+1, "in units of 10^-12")
assert h > F("0.254331280964") > F("0.254140543")
