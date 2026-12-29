from fractions import Fraction as F
from pathlib import Path
from math import comb


def multiply_x(row):
    out = [F(0)]*(len(row)+1)
    for j, v in enumerate(row):
        out[abs(j-1)] += v/2
        out[j+1] += v/2
    return out


def add(a, b):
    return [x+y for x, y in zip(a+[0]*(len(b)-len(a)), b+[0]*(len(a)-len(b)))]


def derivative(row):
    out = [F(0)]*(len(row)-1)
    for j, v in enumerate(row):
        for k in range(j-1, -1, -2):
            out[k] += j*v*(1 if k == 0 else 2)
    return out


def transform(row):
    h = [v/6 for v in add(row, multiply_x(row))]
    a = derivative(h)
    b = add(a, multiply_x(a))
    d = add(h, [v/6 for v in add(b, multiply_x(b))])
    return row, h, d


def check():
    rows = Path(__file__).with_name("2737_surface44.dat").read_text().splitlines()
    coeff = [transform([F(int(x), 2**46) for x in s.split()]) for s in rows]
    rho = F(4, 3)
    for j, limits in enumerate([(550, 150, 45), (120, 32, 9), (150, 36, 11)]):
        v = [sum(map(abs, row[j])) for row in coeff]
        re = sum(a*(rho**i+rho**(-i))/2 for i, a in enumerate(v))
        im = sum(a*(rho**i-rho**(-i))/2 for i, a in enumerate(v))
        for a, limit in zip((re, im, re-sum(v)), limits):
            print(j, float(a), limit)
            if 100*a >= limit:
                raise ArithmeticError(j)
    n = 240
    r = 1/rho
    factor = 2*10**16*r**(n+1)
    tail = factor/(1-r)
    slope = 2*factor*((n+1)**2/(1-r)+2*(n+1)*r/(1-r)**2+r*(1+r)/(1-r)**3)
    print(float(tail), float(slope))
    if 2*n*n*(F(11, 10**11)+tail)+slope >= F(5, 10**5):
        raise ArithmeticError("derivative")


if __name__ == "__main__":
    check()
