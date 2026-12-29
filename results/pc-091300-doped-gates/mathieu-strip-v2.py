"""Rational enclosures for the one-dimensional first Bloch band."""
from fractions import Fraction as F


def check(condition):
    if not condition:
        raise ArithmeticError("enclosure failed")


def atan_bounds(n):
    s = sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(12))
    return s, s + F(1, 25*n**25)


a, b = atan_bounds(5)
c, d = atan_bounds(239)
alo, ahi = F(124349, 10000), F(124350, 10000)
check(alo**3 < 2*(16*a-4*d)**6 < 2*(16*b-4*c)**6 < ahi**3)


def ratios(t, energy, alpha, tail):
    values = []
    for sign in (-1, 1):
        r = tail
        branch = []
        for n in (3, 2, 1):
            denom = alpha*(n+sign*t)**2 - energy - 2*r
            check(denom > 0)
            r = 2/denom
            branch.append(r)
        values.append(branch[::-1])
    return values


def root(t, alpha, tail):
    def residual(e):
        left, right = ratios(t, e, alpha, tail)
        return alpha*t*t - e - 2*(left[0]+right[0])
    lo, hi = F(-4), F(11, 10)
    check(residual(lo) > 0 > residual(hi))
    for _ in range(16):
        mid = (lo+hi)/2
        if residual(mid) > 0:
            lo = mid
        else:
            hi = mid
    return lo, hi


tail = F(1, 50)
check(2/(alo*F(7, 2)**2-4-F(11, 10)) < tail)
check(root(F(0), alo, tail)[0] > F(-62, 100))
check(root(F(1, 2), ahi, 0)[1] < F(97, 100))
check(alo/4+2-F(489, 100) > 4/(alo*F(9, 4)-4-F(489, 100)))

count = 256
scale = 10**8
lower = upper = 0
for i in range(count):
    l, h = F(i, 2*count), F(i+1, 2*count)
    e = root(h, ahi, 0)[1]
    left = ratios(h, e, alo, tail)[0]
    right = ratios(l, e, alo, tail)[1]
    masses = [r*(1+s*(1+t/(1-tail))) for r, s, t in (left, right)]
    mass = sum(masses)
    norm2 = 1 + sum(z*z for z in masses)
    lower += (scale * max(0, 1-mass)**2 / norm2) // 1
    upper += 1 + (scale * (1+mass)**2) // 1
print(F(lower, scale*count), F(upper, scale*count))
check(F(lower, scale*count) > F(1, 4))
check(F(upper, scale*count)**3 < 16)
