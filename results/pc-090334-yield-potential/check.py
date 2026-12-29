"""Exact Bernstein and entropy checks. Run without -O."""
from fractions import Fraction as F
from math import comb


def add(*ps):
    return [sum(p[i] for p in ps if i < len(p)) for i in range(max(map(len, ps)))]


def mul(*ps):
    out = [1]
    for p in ps:
        new = [0] * (len(out)+len(p)-1)
        for i, x in enumerate(out):
            for j, y in enumerate(p):
                new[i+j] += x*y
        out = new
    return out


def positive(p):
    assert p[0] == 0
    p = p[1:]
    n = len(p)-1
    for j in range(n+1):
        assert sum(p[i]*F(7, 10)**i*F(comb(j, i), comb(n, i))
                   for i in range(j+1)) > 0


l, u = F("0.249038"), F("0.249039")
def root(x):
    return 2*(1-x)**2-(1+x*x)**2


assert root(l) > 0 > root(u)
assert (4/(1+u*u))**8 > 2**15 and (4/(1+l*l))**16 < 2**31
A = [1, F("0.33162")]
B = [1, F("0.35219"), F("0.53100")]
C = [1, F("0.35220"), F("0.53102")]
assert l/(1-l) >= A[1] and u/(1-u) < B[1]
assert B[1] <= 2*l*(1-u)/(1+u*u) <= 2*u*(1-l)/(1+l*l) <= C[1]
assert B[2] <= (1-u)**2/(1+u*u) <= (1-l)**2/(1+l*l) <= C[2]
positive(add(mul(A,A,A,A,add(mul([9],B),mul([-1],A)),[1,0,-1]),
             mul([-8],C,C,C,C),mul([0,0,16],A,A,C,C)))
N = [F(2,3), F(1,3)]
P = add([1],mul([F(1,3),F(2,3)],[F(1,3),F(2,3)]))
positive(add(mul([2],N,N,N,[1,0,-1]),mul([F(-12,25)],P,P),
             mul([0,0,F(48,25)],N,N)))
h = F(7,10)
assert 2*h*(1-l+l*h)/(1+(l+(1-l)*h)**2) < F(81,100)
# Hashing at 3/4 equals 1 + (7 log2(7/8) - log2(24))/8.
assert (F(7,8)**7/24)**125 > F(2)**(-742)
assert 2**439 < 21**100 < 2**440
for h in [F(7,10), F(81,100)]:
    line = F("0.257")+F("2.2")*(h-F(3,4))
    assert line > F("0.27")*h**3*(1+3*h)/(4*(1-h*h))
assert F(12,25)*F("0.27") > F(1,8)
print("Certified Bell yield coefficient 1/8.")
