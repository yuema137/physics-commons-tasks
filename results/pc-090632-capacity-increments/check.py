"""Rational enclosures for the fixed-energy comparison in proof.md."""
from fractions import Fraction as F
from math import isqrt


def ln_unit(x):
    assert 1 <= x <= 2
    u = (x - 1) / (x + 1)
    a = 2 * sum(u**k / k for k in range(1, 40, 2))
    return a, a + 2 * u**41 / (41 * (1 - u*u))


ln2_lo, ln2_hi = ln_unit(F(2))


def log2(x):
    assert x > 0
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2)**k:
        k -= 1
    lo, hi = ln_unit(x / F(2)**k)
    return k + lo / ln2_hi, k + hi / ln2_lo


def entropy(*ps):
    assert sum(ps) == 1
    return tuple(-sum(p * log2(p)[i] for p in ps) for i in (1, 0))


def g(x):
    a, b = log2(1+x), log2(x)
    return tuple((1+x)*a[i] - x*b[1-i] for i in (0, 1))


def pure(t):
    a, b = g(t), g(1-t)
    return a[0] - b[1], a[1] - b[0]


t, s, q, x = F(21, 25), F(4, 5), F(1, 4), F(1, 2**14)
assert s == 1 / (1+q)
y = 1 - (1-t)*x
d = y*y - 4*t*(1-q)*x*(1-x)
scale = 10**30
root_lo = F(isqrt(d.numerator * scale**2 // d.denominator), scale)
z_hi = (y - root_lo) / 2
assert 0 < z_hi < y/2  # Entropy increases up to the equal split.
lower = entropy(t*x, 1-t*x)[0] - entropy(1-y, z_hi, y-z_hi)[1]
upper = pure(t)[1] - pure(s)[0]
assert lower > F("0.00000858")
assert upper < F("0.154640")
assert pure(t)[0] > 1
assert 1 - entropy(F(3, 4), F(1, 4))[1] > F("0.1887")
print("Certified comparison passed.")
