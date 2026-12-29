from fractions import Fraction as F
from math import isqrt


def mul(a,b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j] += x*y
    return out


def series(x):
    c = [F(1)]
    for k in range(1,13):
        c.append(-c[-1]*x/(2*k*(2*k+3)))
    return c


def derivative(c):
    return sum((2*j+1)*v for j,v in enumerate(c))


def moments():
    a,b = F(4332958,10**6), F(4332960,10**6)
    assert derivative(series(a)[:-1]) > 0 > derivative(series(b))
    for _ in range(14):
        c = series((a+b)/2)
        if derivative(c[:-1]) > 0:
            a = (a+b)/2
        else:
            assert derivative(c) < 0
            b = (a+b)/2
    p = series((a+b)/2)
    assert abs(p[-1]) < F(1,10**12)
    assert sum(j*abs(v) for j,v in enumerate(series(b))) < 1
    p2 = mul(p,p)
    u = [F(1)]
    raw = []
    for k in range(1,8):
        u = mul(u,p2)
        w = sum(3*v/(2*k+2*j+3) for j,v in enumerate(u))/(2*k+1)
        raw.append((w-F(1,10**10),w+F(1,10**10)))
    m = [(x/raw[0][1]**k,y/raw[0][0]**k)
         for k,(x,y) in enumerate(raw,1)]
    m[0] = (F(1),F(1))

    def expr(start,cs):
        return (sum(c*m[start+j-1][int(c<0)] for j,c in enumerate(cs)),
                sum(c*m[start+j-1][int(c>0)] for j,c in enumerate(cs)))

    lo,hi = expr(1,[1,F(-1,10)])
    d = [1,F(-1,10)]
    d2 = mul(d,d)
    N = expr(1,d2)[1]/lo**2
    A = expr(2,d2)
    B = expr(2,[x/(2*j+3) for j,x in enumerate(d2)])[1]/lo**2
    L = (expr(3,mul(d2,d2))[1]/lo**4
         -2*expr(2,mul(d,d2))[0]/hi**3+N-(A[0]/hi**2-1)**2)
    assert A[0] > hi**2
    assert N-1 < F(117,1000)**2
    assert max(A[1]/lo**2-1,B) < F(749,1000)
    assert L < F(68,100)**2
    assert F(40,27)/lo**2 < F(1511,1000)**2


S = 2**18


def bound(t,z,h,w):
    # Lower box corner, side w; coordinates in units 1/S.
    X = 1000*S*S-1849*z*z-1000*h*h
    if X <= 0:
        return True
    T,Z,H = t+w,z+w,h+w
    # A <= (r^2+1.046-1.545*t^2+t*H*sqrt(.53+4*r^2*1.30^2/2.84))/(2r)
    n = 100*S
    for i in (10,9,8,7,6,5,4,3,2,1):
        c = isqrt(S*S*(53*7100+169*i*i*100)//710000)+1
        v = ((10*i*i+1046)*S*S-1545*t*t+1000*T*H*c//S+1)
        n = min(n,v//(200*i*S)+1)
    if n <= 0:
        return True
    # X/(a+bX) is increasing for a positive.
    Y = S**4+t*t*z*z
    V = 749*S*S+1360*Z*S+2284*Z*Z
    lhs = (F(X*n*n*1374,1000*(1374*Y+t*t*X))
           +F(X*T*T*V,1000*S*S*(374*Y+t*t*X)))
    return lhs*4671*10**6*S*S < 5329*(1000*S-117*Z)**2


def certify(t,z,h,w):
    if bound(t,z,h,w):
        return 1
    assert w>1, (t,z,h)
    k = w//2
    return sum(certify(t+i,z+j,h+l,k) for i in (0,k)
               for j in (0,k) for l in (0,k))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('assertions required')
    moments()
    print('certified boxes:',certify(0,0,0,S))
