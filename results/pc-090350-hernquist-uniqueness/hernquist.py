"""Rational positivity certificate for the two-scale Hernquist advance."""
from fractions import Fraction as Q
from math import isqrt
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Use assertions")

S = 10**12

def root(x):
    m = isqrt(x.numerator*S*S//x.denominator)
    return Q(m,S)

@lru_cache(None)
def gamma(z):
    return 1/(1+max(Q(1,5),root(z/(8+z))+Q(1,S)))

def floor_rhs(b,l,r,p,g):
    D = 1-(1-p)/(1+l)**2
    G = g*p*(2*l+3)*D*root(D)/(4*r*(1+r)*(l+3))
    A = 1+G
    w = (l+b)/(1+l)
    h = root(b*A)
    return 2*h+(A*w+b/w if A*w*w>=b else 2*h)

# Ascending coefficients in the positive variable v for y=(l+rv)/(1+v).
def mul(a,b):
    c=[Q(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

@lru_cache(None)
def powers(l,r):
    out=[]
    for i in range(5):
        row=[Q(1)]
        for _ in range(i):
            row=mul(row,[l,r])
        for _ in range(4-i):
            row=mul(row,[1,1])
        out.append(row)
    return list(zip(*out))

def certify(b,l,r,p,q):
    g=gamma(q)
    H=floor_rhs(b,l,r,p,g)
    K=(1-b)**2
    for a0,a1,a2,a3,a4 in powers(l,r):
        # Coefficients of H * denominator - numerator, as a polynomial in z.
        d0=H*(a4+2*(1+b)*a3+4*b*a2)-2*K*a3
        d1=H*((1+b*b)*a2+2*b*(1+b)*a1)-K*((2-g)*(1+b)*a2+2*(1-g)*b*a1)
        d2=H*b*b*a0
        if min(d0+p*(d1+p*d2),d0+(p+q)*d1/2+p*q*d2,d0+q*(d1+q*d2))<0:
            return False
    return True

def run(n,lower=None,upper=None):
    b=Q(1,n)
    assert 4/Q(8)<4*root(b)
    def visit(l,r,p,q,d):
        if (lower and l>lower*q) and (not upper or r<upper*p):
            return (0,1,d)
        if certify(b,l,r,p,q):
            return (1,0,d)
        if d>=32:
            raise ArithmeticError((n,l,r,p,q))
        if r-l>q-p:
            m=(l+r)/2
            x=visit(l,m,p,q,d+1)
            y=visit(m,r,p,q,d+1)
        else:
            m=(p+q)/2
            x=visit(l,r,p,m,d+1)
            y=visit(l,r,m,q,d+1)
        return x[0]+y[0],x[1]+y[1],max(x[2],y[2])
    print(n,lower,upper,visit(Q(0),Q(8),Q(0),Q(1),0),flush=True)

run(31)
run(32,Q(2,5),Q(6,5))
run(35,Q(1,4))
run(40,Q(1,6))
