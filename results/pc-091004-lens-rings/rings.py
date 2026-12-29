"""Exact boundary certificate for staggered rings. Standard library only."""
from fractions import Fraction as F
from functools import lru_cache
from math import factorial

L = F("5.46")
M = 10**6
scale = 10**14


def require(b):
    if not b:
        raise ArithmeticError("unproved inequality")


@lru_cache(None)
def bounds(x, kind="exp"):
    # Taylor through degree 40, rounded outward. All arguments have |x| <= 5.5.
    require(abs(x) <= F("5.5"))
    step, start = (1, 0) if kind == "exp" else (2, int(kind == "sin"))
    value = sum(x**j * (1 if step == 1 else (-1)**(j//2)) / factorial(j)
                for j in range(start, 41, step))
    error = 2*abs(x)**41/factorial(41)
    return F((value-error)*scale // 1, scale), -F((-value-error)*scale // 1, scale)


def exp(x):
    return bounds(F(x))[1]


q2 = exp(-L)
require(exp(-L/2+F("1.72")) < F(".37"))
require(F(".12")*exp(L/11+F("1.72")/M) < F(".1972"))
require(F("1.72")**2/M*exp(F("3.44")/M)
        + 2*L*(exp(2*L/M)-1)*F(37,63) < F(".0001"))
require(L*q2*exp(6*L/M)/(1-F(".37")*q2)/(1-q2*exp(2*L/M)) < F(".0235"))
require(F(".0235")*2*F(".37")*q2*exp(2*L/M) < F(".00008"))


def face(edge, side, l, r, h, lo=F(0), hi=F(1), depth=0):
    if side == "top":
        t0, t1 = l+(r-l)*lo, l+(r-l)*hi
        y0 = y1 = h
    else:
        t0 = t1 = l if side == "left" else r
        y0, y1 = h*lo, h*hi
    c0, c1 = bounds(y1, "cos")[0], bounds(y0, "cos")[1]
    s0 = bounds(y0, "sin")[0]
    a0, a1 = bounds(-L/2-t1)[0], exp(-L/2-t0)
    b0, b1 = bounds(-L/2+t0)[0], exp(-L/2+t1)

    def plus(x, c):
        return (x*c+x*x)/(1+2*x*c+x*x)

    def minus(x, c):
        return (x*c-x*x)/(1-2*x*c+x*x)

    if edge:
        low = t0+L*plus(a0, c0)
        high = t1+L*plus(a1, c1)
        angular = L*s0*a0/(1+2*a0*c1+a0*a0)
    else:
        require(c0*(1+a1*a1) > 2*a1)
        low = t0-L*(minus(a1, c1)+plus(b1, c1))
        high = t1-L*(minus(a0, c0)+plus(b0, c0))
        angular = L*s0*(b0/(1+2*b0*c1+b0*b0)-a1/(1-2*a1*c1+a1*a1))

    margin = F(".1975")
    if not edge and side == "right":
        ok = low > margin
    else:
        radial = max(low, -high, 0)
        sign = {"top": angular, "left": -high, "right": low}[side]
        ok = sign > 0 and radial**2+max(angular, 0)**2 > (margin+F(".0235")*(a1+b1))**2
    if ok:
        return 1
    require(depth < 22)
    mid = (lo+hi)/2
    return sum(face(edge, side, l, r, h, p, q, depth+1)
               for p, q in ((lo, mid), (mid, hi)))


for edge, box in enumerate([(".32", "1.72", ".71"), ("-1.5", "0", "1")]):
    print("edge" if edge else "interior",
          [face(edge, side, *map(F, box)) for side in ("left", "right", "top")])
