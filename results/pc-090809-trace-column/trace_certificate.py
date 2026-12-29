"""Integer Bernstein verification of the scalar inequalities, Python 3."""
from math import comb, factorial
from itertools import product
from fractions import Fraction as F


class Poly(dict):
    def __add__(self, other):
        a = Poly(self)
        for k, v in poly(other).items():
            a[k] = a.get(k, 0) + v
        return a

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.items()})

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return other + (-self)

    def __mul__(self, other):
        a = Poly()
        for i, x in self.items():
            for j, y in poly(other).items():
                k = tuple(u+v for u, v in zip(i, j))
                a[k] = a.get(k, 0) + x*y
        return a

    __rmul__ = __mul__


def poly(n):
    return n if isinstance(n, Poly) else Poly({(0, 0, 0): n})


def bernstein(p):
    degree = tuple(max(i) for i in zip(*p))
    shape = [range(n+1) for n in degree]
    scale = 1
    for x in p.values():
        scale *= x.denominator
    a = {k: int(v*scale) for k, v in p.items()}
    for axis, n in enumerate(degree):
        out = {}
        for i in product(*shape):
            out[i] = sum(a.get(i[:axis]+(j,)+i[axis+1:], 0)*comb(i[axis], j)
                         *factorial(j)*factorial(n-j) for j in range(i[axis]+1))
        a = out
    return a, degree


def check(a, degree, depth=0):
    if min(a.values()) >= 0:
        return 1
    if depth > 24:
        raise ArithmeticError("uncertified box")
    axis = depth % 3
    n = degree[axis]
    left, right = {}, {}
    for i in a:
        k = i[axis]
        def at(j):
            return a[i[:axis]+(j,)+i[axis+1:]]
        left[i] = sum(comb(k, j)*at(j) for j in range(k+1)) << (n-k)
        right[i] = sum(comb(n-k, j-k)*at(j) for j in range(k, n+1)) << k
    return check(left, degree, depth+1) + check(right, degree, depth+1)


u, z, v = (Poly({i: 1}) for i in [(1,0,0), (0,1,0), (0,0,1)])
eps = F(47,1000)
for lo, hi, tilt, cost, offset in [(0,30,0,1,1),(64,100,0,1,1),
                                    (30,64,135,1,1),(30,64,0,F(7,10),F(22,10)),
                                    (30,64,0,1,2)]:
    b = (lo+(hi-lo)*u)*F(1,100)
    lam = F(tilt,1000)
    d = 1+z
    y = d-z*v
    m = d*d+y*y
    p = z*y
    gden = (1-lam)*b*m+(lam*b+cost*eps)*d*d
    hden = (1-lam)*b*p+(lam*b+cost*eps)*d
    P = ((b+offset*eps)*d+b*b*v)*gden*hden-b*b*(m*d*hden+v*p*gden)
    print(lo, hi, tilt, cost, check(*bernstein(P)))
