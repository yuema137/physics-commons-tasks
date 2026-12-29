from collections import defaultdict
from fractions import Fraction as F
from math import isqrt

scale = 10**22
zero = (0,)*5


def shift(v, j, s=1):
    return v[:j] + (v[j]+s,) + v[j+1:]


def norm2(v):
    return sum(x*x for x in v)


def adjacency(x):
    y = defaultdict(int)
    for v, a in x.items():
        for j in range(1, 5):
            for s in (-1, 1):
                y[shift(shift(v, 0, s), j, -s)] += a
    return y


def solve(U, cutoff=52, steps=34):
    p, q = U.numerator, U.denominator
    g = {zero: scale}
    for _ in range(steps):
        a = adjacency(g)
        e = -a[zero]
        g = {v: q*scale*x//(p*scale*norm2(v)-q*e)
             for v, x in a.items() if v != zero and norm2(v) <= cutoff}
        g[zero] = scale
    b = {shift(v, 0): x for v, x in g.items()}
    y = {}
    for _ in range(steps):
        a = adjacency(y)
        for v, x in b.items():
            a[v] += 2*x
        y = {v: q*scale*x//(p*scale*norm2(v)-q*e)
             for v, x in a.items() if norm2(v) <= cutoff}

    def residual(x, rhs):
        a = adjacency(x)
        for v, t in rhs.items():
            a[v] += 2*t
        r = sum(((p*scale*norm2(v)-q*e)*x.get(v, 0) - q*scale*a.get(v, 0))**2
                for v in a.keys() | x.keys())
        return F(isqrt(r)+1, 2*q*scale**2)

    rg, ry = residual(g, {}), residual(y, b)
    z = F(sum(t*y.get(shift(v, 1), 0) for v, t in g.items()), norm2(g.values()))
    k = F(sum(t*g.get(shift(shift(v, 0), 1, -1), 0) for v, t in g.items()),
          norm2(g.values()))
    if e >= 0 or max(rg, ry) >= F(1, 10**7) or 12*z >= F(99993, 100000) or k <= F(1401, 10000):
        raise ArithmeticError("certificate failed")
    print("U, 12z, ground residual, response residual, energy, bond (display only)")
    print(U, float(12*z), float(rg), float(ry), float(F(e, 2*scale)), float(k))


if __name__ == "__main__":
    solve(F(57, 8))
