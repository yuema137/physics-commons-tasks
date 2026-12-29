"""Run with Python 3, NumPy, SciPy, python-flint and findnodes.py."""
from flint import arb, ctx
from findnodes import calc
from math import sqrt

ctx.prec = 160
edges = [0, 12, 20, 26, *range(30, 71, 4), 76, 84, 100]


def certify(low, high, xint, integers):
    mu = arb(184)/100
    b, l = arb(low)/100, arb(high)/100
    a = 2*(mu-l)
    x = arb(xint)/10**6
    v = [arb(i)/10**10 for i in integers]
    w = a/(2*len(v))
    grid = [arb(0), *v, arb(1)]
    if not (x > 0 and all(i < j for i, j in zip(grid, grid[1:]))):
        raise ValueError("invalid nodes or scale")

    def slope(y):
        return (l+a)/(1+y)+l/(1-y)-2*w*y*sum(1/(y*y-u*u) for u in v)

    def cost(y, error):
        factors = (abs(y*y-u*u) if error else 1-y*y*u*u for u in v)
        return (l+a)*(1+y).log()-l*(1-y).log()-w*sum(z.log() for z in factors)

    signal = cost((x/2).tanh(), False)
    growth = arb.pi()/2*(1-b*b).sqrt()
    rate = mu*arb.pi()*(signal+growth)/x
    if not rate < arb(1202)/100:
        raise ArithmeticError("rate")

    def check(y):
        if not cost(y, True) > signal+growth+arb(1)/10000:
            raise ArithmeticError("gap")

    check(arb(0))
    for left, right in zip(v, grid[2:]):
        lo, hi = left, right
        for _ in range(32):
            mid = (lo+hi)/2
            d = slope(mid)
            if d < 0:
                lo = mid
            elif d > 0:
                hi = mid
            else:
                raise ArithmeticError("ambiguous derivative")
        if not (left < lo and hi < right and slope(lo) < 0 < slope(hi)):
            raise ArithmeticError("bracket")
        check(lo.union(hi))
    print(low, high, xint, rate.str(9), len(v)+1)


for low, high in zip(edges, edges[1:]):
    _, x, _, nodes = calc(1.84, high/100, sqrt(1-(low/100)**2))
    certify(low, high, round(x*10**6)-1500, [round(t*10**10) for t in nodes])
