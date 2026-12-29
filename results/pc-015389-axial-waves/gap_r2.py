from fractions import Fraction as F
from math import factorial, isqrt

assert sum(F(4**j, factorial(j)) for j in range(9)) > 50
a = F(1, 100)


def symbol(m, n):
    r2 = m*m + n*n
    j = isqrt(r2 * 10**12 + 10**8)
    b = F(j, 10**6)
    h = 50**isqrt(r2)
    factor = F(m*m, r2)
    return (factor*(a+b),
            factor*(a+(b+F(1, 10**6))*F(h+1, h-1)))


k, l = symbol(3, 1), symbol(4, 1)
s = (l[0]-k[1])/7, (l[1]-k[0])/7
g = k[0]-10*s[1], k[1]-10*s[0]
assert s[0] > F(14, 100) and g[0] > 1
print('g,s', *[tuple(map(float, pair)) for pair in (g, s)])
gaps = []
for m in range(9):
    for n in range(9):
        r2 = m*m+n*n
        if r2 == 0 or r2 >= 81 or (m, n) in {(3, 1), (4, 1)}:
            continue
        lo, hi = symbol(m, n)
        gap = max(lo-g[1]-s[1]*r2, g[0]+s[0]*r2-hi)
        assert gap > F(1, 25)
        gaps.append((gap, m, n))
print(len(gaps), min(gaps))
