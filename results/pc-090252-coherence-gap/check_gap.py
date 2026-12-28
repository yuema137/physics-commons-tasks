from fractions import Fraction as F
from itertools import product
from math import comb, factorial as fac


def twice_roots(d):
    return {tuple((i == k) + (j == k) - (s == k) - (t == k)
                  for k in range(d))
            for i, j, s, t in product(range(d + 1), repeat=4)}


def moment(n):
    # Integral of 5 r^4 (1-r/2)^n after changing variables to a.
    return 160 * sum((-1)**i * comb(4, i) * F(2**k - 1, k * 2**k)
                     for i in range(5) for k in [n + i + 1])


assert (len(twice_roots(5)), len(twice_roots(4))) == (271, 131)
B = moment(37) + 32 * sum(
    (-1)**i * comb(21, i) * 2**(21-i) * (moment(21-i)-moment(37))/(16+i)
    for i in range(22))
T = F(fac(48), fac(31)*fac(16)) * sum(
    (-1)**i * comb(16, i) * moment(37+i)/(32+i) for i in range(17))
assert B == F(16585587387930531542567, 125447513438279861387919360)
assert T == F(1856884809386084751463, 56691447217328624762880)
V2 = F(fac(42)*2**42*70**8*252**2, fac(16)**2*fac(5)**2)*B
V3 = F(fac(58)*4**48*2**10*70**12*252**2, fac(48)*fac(5)**2)*T
for g, V, D, bits, N in [(2, V2, 12, 20, 443*10**45),
                         (3, V3, 16, 22, 181*10**66)]:
    n = 16*g + 10
    pairs = 25*comb(g, 2) + (10 if g == 2 else 0)
    assert 4*g*2160**2 + 6*g*2520**2 + pairs*26100**2 < 2**36
    H = (4*g*24**2 + 6*g*30**2 + comb(g, 2)*(16*270**2 + 8*70**2 + 30**2)
         + (2*(4*70**2 + 30**2) if g == 2 else 0))
    J = 31**2 + 4*g*271*131
    assert 1+(1+D)*(2*H+J) < (n+1)*2**bits
    K = 8*24**g
    b = bits*(n+1)
    assert b*V + 38*K < 2*K*N
    print(g, H, J, K, b, V, (19+b*V/(2*K)).__ceil__())
