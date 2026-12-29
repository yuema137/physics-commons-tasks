import importlib
from pathlib import Path
from flint import arb

diag = importlib.import_module("2737_diag")
sign = importlib.import_module("2737_sign")


def shape():
    rows = Path(__file__).with_name("2737_surface44.dat").read_text().splitlines()
    p = sign.convert([list(map(int, row.split())) for row in rows], sign.cheb_power)
    h = [[0]+row for row in p]
    h[0][0] = 3*2**46
    d = [[3*row[0]]+[3*v+i*u for i, (u, v) in enumerate(zip(row, row[1:]+[0]))]
         for row in h]
    for a, n, num, den, low, high in [(h, 3, 3, 20, 95, 110),
                                       (d, 9, 3, 20, 95, 110),
                                       (p, 1, 3, 10, -95, 250),
                                       (p, 1, 3, 20, -95, 190)]:
        m = len(a[0])-1
        sign.check([[v*num**i*den**(m-i) for i, v in enumerate(row)] for row in a],
                   n*2**46*den**m, low, high)


def moments(k, n, h, grid, left, right):
    lo = arb(5*k)/(n+4*k)
    hi = arb(5*(k+1))/(n+4*(k+1))
    layers = diag.layers(grid, left, right, lo, hi)
    i0 = c0 = d = arb(0)
    for i, (_, v, _, cv0, cv1, _, w, sw, cw, d0, d1, mass0, mass1) in enumerate(layers):
        ell = 1+arb(i)/h
        i0 += mass0*(1+sw/d1)
        c0 += hi*mass1*(1+w.sinh()/d0)*v/ell
        d += mass1*v/ell*abs(1-cv0.union(cv1)*cw.union(w.cosh())).upper()/d0**2
    return i0, c0, d


def verify(n=20, h=60):
    grid = diag.points(h)[:8*h+1]
    left = diag.heights(grid, arb(0))
    for k in range(n):
        right = diag.heights(grid, arb(k+1)/n)
        i, c, d = moments(k, n, h, grid, left, right)
        left = right
        m = ((arb('1.898')*(i+arb('.96')*(16-arb(4).log()))-arb('.5'))/25).min(arb('1.82'))
        alpha = (c+arb('.16')*d+arb('.001'))/m
        print(k, float(m), float(alpha))
        if not m > arb('1.45') or not alpha < arb('1.4'):
            raise ArithmeticError(k)
        if k >= 16 and not alpha < arb('.8'):
            raise ArithmeticError(k)


if __name__ == "__main__":
    shape()
    verify()
