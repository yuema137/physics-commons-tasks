"""Rational Hermite projection and residual for the tagged hard sphere."""
from fractions import Fraction as F
from math import factorial as fac, comb
from functools import lru_cache


def moment(n):
    return F(0) if n % 2 else F(1, n+1)


def beta(n, k):
    return sum((-1)**i * comb(k, i) * moment(n+2*i) for i in range(k+1))


@lru_cache(None)
def angle(q, r, p):
    return sum(comb(p+1, 2*i)*F(comb(2*i, i), 4**i)
               * beta(q+p+1-2*i, i) * beta(r+p+1-2*i, i)
               for i in range((p+1)//2+1))


def coeff(q, r):
    j = (q+r)//2
    return F((-1)**(j+1)*comb(2*j, r), (2*j-1)*4**j*fac(j))


def entry(i, j, major=False):
    m, l = 2*i+1, 2*j+1
    total = F(0)
    for p in range(min(m,l)+1):
        q, r = m-p, l-p
        terms = [coeff(q, r)]
        for k in range(min(q,r)+1):
            terms.append(-(-1)**r*coeff(q-k, r-k)/fac(k))
        total += (sum(map(abs, terms)) if major else
                  angle(q,r,p)*sum(terms))/fac(p)
    return total*F(3,2)*fac(l)*(l+2)


def norm(i):
    return F(fac(2*i+1)*(2*i+3), 3)


def check():
    if not __debug__:
        raise RuntimeError("assertions required")
    n = 7
    mat = [[entry(i,j) for j in range(n)]+[F(i==0)] for i in range(n)]
    assert mat[0][:2] == [1,F(1,2)] and mat[1][1] == F(59,40)
    for i in range(n):
        for j in range(n):
            assert norm(i)*mat[i][j] == norm(j)*mat[j][i]
    for i in range(n):
        mat[i] = [x/mat[i][i] for x in mat[i]]
        for j in range(n):
            if i != j:
                mat[j] = [x-mat[j][i]*y for x,y in zip(mat[j],mat[i])]
    b = [row[-1] for row in mat]
    def row(i, major=False):
        return norm(i)*sum((abs(x) if major else x)*entry(i,j,major)
                           for j,x in enumerate(b))**2
    residual = sum(row(i) for i in range(n,80))+5*row(80, True)
    print(b)
    print('residual squared',float(residual))
    err = F(1,200)
    assert residual < (err*F(1,3))**2
    assert sum(x*x*norm(i) for i,x in enumerate(b)) < F(11,10)**2
    assert 2*b[0]+6*b[1] > 3*err
    lower = (2*b[0]+6*b[1]-3*err)**2*F(5,14)
    upper = (b[0]+err)*(sum(x*x*norm(i) for i,x in enumerate(b))
                         +2*err*F(11,10)+err**2)
    print(float(lower), float(upper), float(lower-upper))
    assert lower-upper > F(1,25)


if __name__ == '__main__':
    check()
