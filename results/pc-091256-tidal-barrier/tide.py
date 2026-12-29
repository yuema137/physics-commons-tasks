"""Exact polynomial checks for the split tidal barrier. Python 3 + SymPy."""
from math import comb, lcm
from sympy import Poly, Rational as R, symbols

a, x, b, u, z, y = symbols("a x b u z y")
A, E, T = R(13401, 10000), R(21, 25), R(26, 25)
Q0 = R(10, 141)


def split(rows):
    left, right = [], []
    for row in rows:
        lo, hi = [], []
        while row:
            lo.append(row[0] << (len(row)-1))
            hi.append(row[-1] << (len(row)-1))
            row = [i+j for i, j in zip(row, row[1:])]
        left.append(lo)
        right.append(hi[::-1])
    return left, right


def certify(rows, depth=0):
    if min(map(min, rows)) > 0:
        return 1
    if depth > 22 or min(rows[i][j] for i in (0, -1) for j in (0, -1)) <= 0:
        raise ValueError("positivity not certified", depth)
    return sum(certify(q, depth+1) for p in split(rows) for q in split(list(zip(*p))))


def check(name, f, s, lo, hi, t=y, bot=0, top=1):
    p = Poly(f, s, t, domain="QQ")
    p = Poly(p.as_expr().subs({s: lo+(hi-lo)*s, t: bot+(top-bot)*t}), s, t, domain="QQ")
    n, m = p.degree_list()
    c = [[sum(v*R(comb(i, k), comb(n, k))*R(comb(j, l), comb(m, l))
              for (k, l), v in p.terms() if k <= i and l <= j)
          for j in range(m+1)] for i in range(n+1)]
    d = lcm(*(int(v.q) for row in c for v in row))
    print(name, certify([[int(d*v) for v in row] for row in c]), flush=True)


# Independently replay Sun's compactness comparison, issue 12137, Theorem 1.
coeff = [(-5580,2358,466), (9304,-9773,-856), (-10751,16333,1004),
         (7682,-13899,-783), (-2571,5172,99)]
H = 5*b+sum(b**i*(c+d*x+e*x*x)/500 for i,(c,d,e) in enumerate(coeff,2))
Hb, Hx = H.diff(b), H.diff(x)
F = Hx*(1+2*x)*(H*x-b*(1-x))-H*((1+H)*(1+2*x)+(1-2*x-2*H)*(1+b))
res = Poly(F+Hb*(H+(2*H-3)*b)*(1+b), b, x)
check("Hb", Hb, b, 0, E, x)
check("inward", res.exquo(Poly(b*b,b,x)).as_expr(), b, 0, E, x)
check("clip", F.subs(b,E), x, 0, 1)
check("tail", (H*(2*H+2*x-1)-Hx*(1+2*x)*(1-x)).subs(b,E), x, 0, 1)
check("field", A-H.subs(b,E), x, 0, 1)

rows = [(4000884,-4032213,15000000), (6096337,11006255,-10179013),
        (-3674346,-15000000,-9845637), (232937,5604549,6712471)]
P = sum(a**i*(c+d*(1-x)+e*(1-x)**2)/10**6 for i,(c,d,e) in enumerate(rows))
check("center", P.subs(a,0)-1, x, R(1,4), 1)
for name, h in (("soft",2*(1-x)), ("dense",1+2*x)):
    fa = a*((1+a)*h+1-2*x-2*a)
    fx = h*(a*x+1-x)-(1+2*x)*(1-x)
    L = -3-2*a*x+(h+2*(1-x))*(2-a)
    check(name, P.diff(a)*fa+P.diff(x)*fx+P**2+L*P-4-8*a*x, a, 0, A, x, R(1,4), 1)

N = 30
J = sum(comb(i+2,2)*2**i*u**(i+5)/(i+5) for i in range(N+1))
D = 1-2*u
S = D**2*(Q0+J)
m2 = 5-4*u+(2-A)*D
c0 = 4*u+4*(1-u)*(2-A)*D
check("low1", m2*S-2*u**5, u, 0, T/(1+2*T))
check("low2", u**10-m2*S*u**5+c0*S**2, u, 0, T/(1+2*T))

K = 1+2*z
scaled = Q0*K**(N+5)+sum(comb(i+2,2)*2**i*z**(i+5)*K**(N-i)/(i+5) for i in range(N+1))
gap = (a**2*(4+4*z-P.subs(x,z/a))).cancel()
high = gap*scaled-a**2*z**5*K**(N+3)
check("high", high.subs(a,z+(A-z)*y), z, T, A)
