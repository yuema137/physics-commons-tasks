"""Rational upper bounds for the log-period calculation, Python 3.8+."""
from fractions import Fraction as Q
from math import comb, factorial, isqrt


def floor_phi(b):
    if not b:
        return 0
    t = (abs(b) + isqrt(5*b*b)) // 2
    return t if b > 0 else -1-t


N = 50000
scale = 10**16
for k, limit in [(2, Q('1.16168')), (4, Q('1.005844'))]:
    total = 0
    for b in range(-N, N+1):
        m = 1-floor_phi(b)
        if m + floor_phi(b-1) < 0:
            d = abs(m*m+m*b-b*b)**k
            total += (scale+d-1)//d
    bound = Q(total, scale)+Q(2, 2**k*(k-1)*N**(k-1))
    print(k, bound)
    assert bound < limit


def series(x):
    # Successive ratios decrease to x/4.
    r = Q(41*x, 162)
    return sum(Q(x**j, comb(2*j, j)) for j in range(1, 40)) + Q(
        x**40, comb(80, 40))/(1-r)


assert series(1) < Q('.736400')
assert 6*series(3) < 62
angle = Q('.95')
assert 3*(1-angle**2/2+angle**4/24-angle**6/720)**2 > 1
t = 4*Q('3.14159')*angle/Q('.96243')
assert sum(t**j/factorial(j) for j in range(40)) > 240001
u = Q(10**15, isqrt(5*10**30)+1)
v = Q(10**15, isqrt(5*10**30))


def log_sum(x):
    return 2*sum(x**(2*j+1)/(2*j+1) for j in range(12))


assert log_sum(u) > Q('.962423')
assert log_sum(v)+2*v**25/(1-v*v) < Q('.96243')
B = Q('.291718')
assert 5*Q('.075563')/(2*Q('.64757')) < B
L = Q('.962423')
beta = Q('1.491548')
V = B**2*Q('1.005844')/(2*L)+(B*Q('1.16168')/L)**2*(
    Q('.736400')+Q(62, 240000))/3
print('variance bound', V)
assert V < Q('.074915')
assert 2*beta*V/3 < Q('.074493')
assert 6*beta**2*V < 1
