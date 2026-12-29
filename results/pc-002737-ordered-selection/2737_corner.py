from fractions import Fraction as F
from pathlib import Path
from flint import arb, ctx
import importlib
import sys

ctx.prec = 112
ell = importlib.import_module("2737_ellipse")
clenshaw = importlib.import_module("2737_diag").clenshaw
ctx.prec = 112
coeff = [list(map(int, line.split())) for line in
         Path(__file__).with_name("2737_surface44.dat").read_text().splitlines()]


def slope_check():
    r = F(29, 25)
    bound = F(0)
    for row in coeff:
        h = ell.transform([F(c, 2**46) for c in row])[1]
        bound += sum(abs(c)*(r**i+r**(-i))/2 for i, c in enumerate(ell.derivative(h)))
    if bound >= F(21, 10):
        raise ArithmeticError(bound)


def check(start, stop):
    slope_check()
    pi = arb.pi()
    rule = []
    for i in range(92):
        x, w = arb.legendre_p_root(92, i, weight=True)
        rule.append(((1+x)/2, w/2))
    grid = []
    for i in range(2401):
        c = (arb(i)/60).cosh()
        a = 2/c
        grid.append((a, a*a/2, 6/(3+c.log())-1, 120 if i == 0 else 60))
    worst = arb(0)
    for j in range(start, stop):
        x = (arb(j)/192).cos_pi()
        s = (x+1)/2
        lam = 5*s/(1+4*s)
        p = [clenshaw(row, x)/2**46 for row in zip(*coeff)]
        val = arb(0)
        for a, d, y, divisor in grid:
            b = a*(1+(y+1)*clenshaw(p, y)/6)
            inner = arb(0)
            for tau, weight in rule:
                z = tau*b
                sh, ch = (z/2).sinh_cosh()
                inner += weight*(-lam*z).exp()*(1+2*sh*ch/(d+2*sh*sh))
            val += a*b*inner/divisor
        residual = lam*val/(4*pi)-arb(1)/8-clenshaw(p, arb(-1))/(2*pi)
        if not abs(residual) < arb(2)/10**12:
            raise ArithmeticError((j, residual))
        worst = worst.max(abs(residual))
    print(start, stop, worst)


if __name__ == "__main__":
    check(*map(int, sys.argv[1:]))
