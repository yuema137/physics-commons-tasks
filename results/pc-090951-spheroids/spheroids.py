"""Python 3 with python-flint 0.6.0. All comparisons are ball comparisons."""
from flint import arb, ctx, fmpq

ctx.prec = 100


def degree(r):
    if r == 1:
        return 0
    x = (r+1)/abs(r-1)
    prev, cur, m = arb(1), x, 1
    while not cur > 500:
        prev, cur, m = cur, 2*x*cur-prev, m+1
    return m-1


def integral(r, l):
    nt = (7*l+4)//2
    ny = (4*l+5)//2
    np = (4*l+3)//2
    ts = [arb.legendre_p_root(2*nt, i, weight=True) for i in range(nt)]
    ys = [arb.legendre_p_root(ny, i, weight=True) for i in range(ny)]
    ps = [arb.cos_pi_fmpq(fmpq(2*i+1, 4*np))**2 for i in range(np)]
    total = arb(0)
    for t, wt in ts:
        T = t*t
        inner = arb(0)
        for node, weight in ys:
            y = (1+node)/2
            B = y*T
            v0 = (1-y)*(1-T)
            row = arb(0)
            for p in ps:
                V = v0*p
                product = (1+(r-1)*(B+V))**2 - 4*(r-1)**2*B*V
                row += B*V/product**2
            inner += weight*y*row/4
        total += wt*inner/(1+(1/r-1)*T)**3
    return total/(np*r.sqrt())


for j in range(-14, 11):
    r = (arb(5)/4)**j
    if j == 0:
        S, F = arb(1), arb(2)/45
    else:
        a = abs(r-1).sqrt()
        J = (a.asin() if j < 0 else a.asinh())/a
        S = (r.sqrt()+J)/2
        F = 2*(S*J-1)/(r-1)**2
        if j in (-14, 10) and not 9*(S*J-1)/8 > arb(3)/28:
            raise ArithmeticError("tail", j)
    l = degree(r)
    ratio = 64*S*integral(r, l)/F
    if not ratio < arb(41)/10:
        raise ArithmeticError("mesh", j, ratio)
    print(j, l, ratio)

bound = arb(41)/10*(arb(501)/499)**7*(arb(11)/32*(arb(5)/4).log()**2).exp()
if not bound < arb(13)/3:
    raise ArithmeticError("interpolation", bound)
print("uniform central bound", bound)
