from fractions import Fraction as Q
from math import isqrt

class I:
    def __init__(self, a, b=None):
        self.l, self.h = Q(a), Q(a if b is None else b)
    def __add__(x, y):
        y = box(y)
        return I(x.l+y.l, x.h+y.h)
    __radd__ = __add__
    def __neg__(x):
        return I(-x.h, -x.l)
    def __sub__(x, y):
        return x+(-y)
    def __rsub__(x, y):
        return y+(-x)
    def __mul__(x, y):
        y = box(y)
        p = [a*b for a in (x.l,x.h) for b in (y.l,y.h)]
        return I(min(p), max(p))
    __rmul__ = __mul__
    def inv(x):
        assert x.l > 0
        return I(1/x.h, 1/x.l)
    def root(x):
        N = 10**9
        return I(Q(isqrt(int(x.l*N*N)),N), Q(isqrt(int(x.h*N*N))+1,N))

def box(x):
    return x if isinstance(x,I) else I(x)

def check(s, r, R, row):
    a,b,h,c,d = (Q(i,1000) for i in row)
    X,Y = a+c*(4*s-3), b+d*(4*s-1)
    D = (s*X*X+(1-s)*Y*Y).root()
    t,l = Q(5,46)*D, Q(5,46)*D.inv()
    A = t+l*s*X*X
    B = t+h*(s+2*(1-r)*(1-s))+l*(1-s)*Y*Y
    o = h*(2*r-1)-2*l*X*Y
    u,v = 1-a-c*(4*s-1), 1-b+h*R-d*(4*s-3)
    det = A*B-Q(1,4)*o*o*s*(1-s)
    gap = 4*(Q(999,1000)-Q(23,20)*Q(519,500)*D)*det
    gap = gap-B*(1-s)*u*u-A*s*v*v+o*u*v*s*(1-s)
    return det.l > 0 and gap.l > 0

for i,j,row in [(0,2,(735,570,760,-55,-132)),(2,3,(648,498,1040,-84,-90))]:
    for r,R in [(Q(i,4),Q(i*i,16)),(Q(i+j,8),Q(i*j,16)),(Q(j,4),Q(j*j,16))]:
        for m in range(1024):
            assert check(I(Q(m,1024),Q(m+1,1024)),r,R,row), (r,R,m)
        print(r,R,'OK')
