from fractions import Fraction as F
from collections import defaultdict


def spectral(n):
    # z = (6 - 2 gamma)/13; P_n majorizes sqrt(1-z).
    steps = [(1,0),(0,1),(1,-1),(-1,0),(0,-1),(-1,1)]
    power = {(0,0):1}
    poly = defaultdict(F)
    coef = F(1)
    for k in range(n+1):
        for r, v in power.items():
            poly[r] += coef*v/13**k
        nxt = defaultdict(int)
        for (i,j),v in power.items():
            nxt[i,j] += 6*v
            for u,w in steps:
                nxt[i+u,j+w] -= v
        power = nxt
        coef *= F(2*k-1,2*k+2)
    err = abs(coef)*F(9,13)**(n+1)*F(13,4)
    corr = sum(v*v*(1 if (2*i+j)%3==0 else F(-1,2))
               for (i,j),v in poly.items())
    return F(13,2)*(corr-2*err)


def check():
    lower = spectral(16)
    assert lower > F(335,100)
    s = F(22,100)
    c2 = 1-s*s
    product = F(9557,10000)
    assert product**2 < c2*F(24,25)
    upper = F(3,8)*(-c2**5-s**4*c2**3+F(2,5)*s*s*c2**4-3*s*product*c2**2)
    assert upper < -F(501,1000)
    m = F(491,1000)
    p = F(4908,10000)
    assert (3*p-1)**2 < 3*m*m-F(1,2)
    floor = -F(21,8)+2*m*m+F(335,100)*p-F(15,100)**2*(1-2*p)**2/26
    assert floor>upper
    print('spectral lower, trial upper, exclusion lower (rounded):',
          float(lower),float(upper),float(floor))


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check()
