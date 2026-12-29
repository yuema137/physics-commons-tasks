"""Rational certificate for the Fourier majorant and peak estimates."""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run without -O")


def atan_sum(n, terms):
    return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


pi_lo = 16*atan_sum(5, 16) - 4*atan_sum(239, 17)
pi_hi = 16*atan_sum(5, 17) - 4*atan_sum(239, 16)
r_lo, r_hi = F("1.7320508075688772"), F("1.7320508075688773")
assert r_lo**2 < 3 < r_hi**2
lo, hi = r_lo/pi_hi, r_hi/pi_lo
assert F(".826") < 3*lo/2 < 3*hi/2 < F(".828")
assert (4-3*lo)/9 < F(".26067")
series = sum(F(1, 3**j*(2*j+1)) for j in range(40))
scale = 10**15
h = (4*series/(r_hi*pi_hi))*scale // 1
assert 4*(series+F(3, 2*3**40))/(r_lo*pi_lo)*scale < h+1


def kernel(n):
    if not n:
        return scale
    n = abs(n)
    return (0, -1, 1)[n % 3] * ((3*lo*scale) // (2*n))


assert 3*(hi-lo)*scale < 1
weights = (-202906, -232699, -55482)
minimum = scale
for n in range(5001):
    if n:
        h = (1, 0, -1)[(n-1) % 3] * (2*lo*scale // (2*n-1)) - h
    bound = 2*3461 + (2 if n % 3 == 0 else -1)*6620
    bound += 2*107171*(n == 0) - 2*16880*(n == 2)
    rhs = bound*scale + sum(w*(kernel(n-j)+kernel(n+j)) for j, w in enumerate(weights))
    minimum = min(minimum, (rhs-200000*h)//200000)
assert minimum > 40000 + scale//25000
assert F(1, 5000)+F(5, 4998) < F(".00151")
print("Dual slack exceeds 0.00004 on lags 0 through 5000.")


def loss(x):
    return 2*x/3-2*x*x


c, a, b = F(1, 3), F(".826"), F(".828")
for s, d1, d2, t in [(F(".246"), F(".053"), F(".09"), F(".11")),
                      (F(".258"), F(".053"), F(".073"), F(".09"))]:
    assert d1+d2 < F(1, 6)
    assert min(3*loss(d1), 2*loss(d2), 2*loss(t), 3*loss(t/2)) > c-s
assert F(1, 9)-b/18-(c+b/2)*F(".087") > 0
assert loss(F(".087"))+loss(F(".1")) > c-F(".246")
assert F(".21")/3+F(".21")**2/3 < 2*F(".246")/(3*b)-F(1, 9)
assert a*(c-F("1.2")*F(".19")) > F(".053")
assert a*(c-F("1.2")*F(".153")) > F(".09")
for s, z, cap in [(F(".246"), 0, ".29825066"), (F(".26067"), (c-F(".1"))**2, ".295593"),
                  (F(".258"), (c-F(".09"))*a*(c-F("1.2")*F(".11")), ".297450"),
                  (F(".26067"), (c-F(".073"))*a*(c-F("1.2")*F(".09")), ".297615")]:
    bound = F(".03461")+F("1.07171")*s-F(".3376")*z
    assert bound <= F(cap) < F(".298251")
    print("Case upper bound:", bound)
