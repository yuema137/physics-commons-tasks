from fractions import Fraction as Q
from math import isqrt


def root(x):
    scale = 10**9
    n = isqrt(x.numerator * scale**2 // x.denominator)
    return Q(n, scale), Q(n+1, scale)


p = Q(6, 25)
u, v = root(Q(3, 4))
cosines = [(Q(1), Q(1)), (u, v), (Q(1, 2), Q(1, 2)), (Q(0), Q(0)),
           (Q(-1, 2), Q(-1, 2)), (-v, -u), (Q(-1), Q(-1))]
bounds = [563, 249, 32, 41, 66, 76, 78]
for j, (lo, hi) in enumerate(cosines):
    a = 1+3*p*p-2*p*hi
    A = 1+3*p*p-2*p*lo
    r = root(a*a-4*p*p)[0]
    R = root(A*A-4*p*p)[1]
    l, L = 2*p/(A+R), 2*p/(a+r)
    assert 0 < l <= L < Q(403, 1000) and L*L < p and a-p*p-p*L > 0
    if j == 0:
        assert (1-p*p)/r < Q(189, 100) and (1-p*p)*L/r < Q(76, 100)
    b, B = (1-p*p)/(A-p*p-p*l), (1-p*p)/(a-p*p-p*L)
    sqlo = 0 if l <= p <= L else min((l-p)**2, (L-p)**2)
    sqhi = max((l-p)**2, (L-p)**2)
    low = 1-(p*p*(2*(1+p*p-2*p*lo)+sqhi)+p*(1-p*l)**2)/(1-p*p)**2
    high = 1-(p*p*(2*(1+p*p-2*p*hi)+sqlo)+p*(1-p*L)**2)/(1-p*p)**2
    assert 0 < low <= high
    assert 1-Q(bounds[j],100) < b*b*low/(1-l*l/p)
    assert B*B*high/(1-L*L/p) < 1+Q(bounds[j],100)
total = sum(w*n*n for w,n in zip((1,2,2,2,2,2,1), bounds))
assert total < 4*12*10000
print("Upper bound:", Q(total, 12*10000))
