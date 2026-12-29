from flint import arb, ctx
from pathlib import Path
import sys

ctx.prec = 144
pi = arb.pi()
eps = arb(1)/10**6
data = [list(map(int, s.split())) for s in
        Path(__file__).with_name("2737_surface44.dat").read_text().splitlines()]


def clenshaw(row, x):
    a = b = arb(0)
    for c in row[:0:-1]:
        a, b = c+2*x*a-b, a
    return row[0]+x*a-b


def points(h):
    out = []
    for i in range(27*h+1):
        u = pi*(-arb(i)/h).exp()
        sine, cosine = u.sin_cos()
        y = (u/2).sin()
        q = 3/(3-y.log())
        out.append((u, sine, cosine, y, q))
    return out


def heights(grid, s):
    coeff = [clenshaw(row, 2*s-1)/2**46 for row in zip(*data)]
    return [2*y*(1+q*clenshaw(coeff, 2*q-1)/3) for _, _, _, y, q in grid]


def layers(grid, left, right, lo, hi):
    out = []
    for i, (v, sn, cs, _, _) in enumerate(grid[:-1]):
        v0, sn0, cs0, _, _ = grid[i+1]
        b0, b1 = left[i+1]-eps*v, right[i]+eps*v
        if not b0 > 0:
            raise ArithmeticError(i)
        sw, cw = b0.sinh_cosh()
        d0, d1 = cw-cs0, b1.cosh()-cs
        out.append((v0, v, sn.min(sn0), cs, cs0, b0, b1, sw, cw, d0, d1,
                    (v-v0)*(-hi*b1).exp(), (v-v0)*(-lo*b0).exp()))
    return out


def row(i, h, cells, lo, hi):
    u0, u, sn, cs, cs0, z0, z1 = cells[i][:7]
    sh0, ch0 = z0.sinh_cosh()
    sh1, ch1 = z1.sinh_cosh()
    e0, e1 = (-z0).exp(), (-z1).exp()
    total = arb(0)
    for v0, _, sv, cv0, cv, w0, w1, sw, cw, d0, d1, mass0, mass1 in cells[:i+1+10*h]:
        num = ((ch0-1)*cw-sh0*sw).max((ch1-1)*cw-sh1*sw)
        num += (cv*(1-cs)).max(cv*(1-cs0))
        ratio = 1+(num/d0).max(num/d1)
        beta = sn.max(0)*sv.max(0)/d1
        prod = (ratio-beta)*(ratio+beta)
        if not prod > 0:
            raise ArithmeticError((i, prod))
        j = 2*z0-prod.log()
        if v0 < 4*u:
            cc = (cs*cv0).min(cs*cv).min(cs0*cv0).min(cs0*cv)
            r0 = e0*((z0-w0).cosh().max((z0-w1).cosh())-cc)
            r1 = e1*((z1-w0).cosh().max((z1-w1).cosh())-cc)
            r = r0.max(r1)/d0
            j = j.max(-((r-e1*beta)*(r+e1*beta)).log())
        total += (j*mass0).min(j*mass1)
    # v below the smallest layer: v/u <= exp(-10).
    total -= u*arb(3)/1000
    ell = 1+arb(i)/h
    return total*(lo*z0).exp()/(4*pi*u*ell)


def run(h, n, start, stop):
    grid = points(h)
    left = heights(grid, arb(start)/n)
    for k in range(start, stop):
        lo, hi = arb(5*k)/(n+4*k), arb(5*(k+1))/(n+4*(k+1))
        right = heights(grid, arb(k+1)/n)
        cells = layers(grid, left, right, lo, hi)
        bounds = [row(i, h, cells, lo, hi) for i in range(17*h)]
        j = min(range(len(bounds)), key=lambda i: float(bounds[i]))
        print(k, j, bounds[j], flush=True)
        if not all(b > arb(1)/100 for b in bounds):
            raise ArithmeticError(k)
        left = right


if __name__ == "__main__":
    run(*map(int, sys.argv[1:]))
