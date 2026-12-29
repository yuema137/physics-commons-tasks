import importlib
from fractions import Fraction as F
from flint import acb, arb, ctx

m = importlib.import_module("2737_corner")
ctx.prec = 160


def bound(rows, r):
    return sum(abs(c)*(r**i+r**(-i))/2 for row in rows for i,c in enumerate(row))


def coefficients():
    h,d = [],[]
    for row in m.coeff:
        _,a,b = m.ell.transform([F(c,2**46) for c in row])
        h.append(m.ell.derivative(a))
        d.append(b)
    tests = [(d,F(8,5),6),([m.ell.derivative(row) for row in d],F(5,4),F(459,100)),
             (h,F(5,4),F(234,100))]
    for rows,r,limit in tests:
        a = bound(rows,r)
        if not a < limit:
            raise ArithmeticError((r,a))
        print(r,float(a))
    d[0][0] += 1
    return [[arb(c.numerator)/c.denominator for c in row] for row in d]


def check():
    rows = coefficients()
    mag = imag = arb(0)
    for i in range(801):
        t = acb(arb(i)/100,arb(11)/25)
        x = 6/(3+t.cosh().log())-1
        p = t.tanh()
        a = [p*m.clenshaw(row,x) for row in rows]
        mag = mag.max(sum(map(abs,a)))
        imag = imag.max(sum(abs(z.imag) for z in a))
    print(mag,imag)
    if not mag < arb(19)/10 or not imag < arb(46)/100:
        raise ArithmeticError("strip")


if __name__ == "__main__":
    check()
