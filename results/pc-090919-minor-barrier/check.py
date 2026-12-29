"""Rational upper sum and comparison parameters; run with assertions enabled."""
from fractions import Fraction as F
from math import factorial


def atan(x, n):
    return sum((-1)**k * x**(2*k+1) / (2*k+1) for k in range(n))


def log_unit_upper(x):
    assert 1 <= x <= 2
    z = (x-1)/(x+1)
    return 2*(sum(z**k/k for k in range(1, 16, 2))
              + z**17/(17*(1-z*z)))


log2_upper = log_unit_upper(F(2))


def log_upper(x):
    k = x.numerator.bit_length() - x.denominator.bit_length()
    if x < 2**k:
        k -= 1
    return k*log2_upper + log_unit_upper(x/2**k)


lo, hi = F("3.14159"), F("3.14160")
assert lo < 16*atan(F(1, 5), 10) - 4*atan(F(1, 239), 5)
assert hi > 16*atan(F(1, 5), 11) - 4*atan(F(1, 239), 6)
G = F("0.915966")
assert sum(F((-1)**k, (2*k+1)**2) for k in range(2001)) < G
a, b, alpha = F("1.004"), F("1.000001"), F(1, 200000)
K, H, sigma, eps = 420000, 24100, F("0.0029"), F("0.000051")
assert (a-1)**2/2/(alpha + 1/(F("0.49")*K)) > 5/(2*lo)
assert K > 2/alpha and b*b/(K-2/alpha) < eps
assert H*H*sigma > 4*K

mesh, scale = 512, 10**10
total = 0
for i in range(10*mesh):
    x = lo*i/(2*mesh)
    ch = sum(x**k/factorial(k) for k in range(0, 34, 2))
    term = log_upper(2 + H*a*(i+1)/(2*mesh))/ch
    total += 1 + (term*scale).__floor__()
assert log_upper(2+5*H*a) < 20
exp15 = sum(F(15**k, factorial(k)) for k in range(40))
tail = 4*(F(20, 3)+F(4, 9))/exp15
J = F("8.64")
assert F(total, mesh*scale) + tail < J
bound = lo*sigma/(5/(2*lo))*(5/(2*hi)-eps-b*8*a*G/lo**2-sigma*(J+F(1, 4)))
assert bound > F("0.0002806")
print("Certified C_- > 0.0002806")
