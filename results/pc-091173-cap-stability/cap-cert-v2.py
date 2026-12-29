from fractions import Fraction as F
from math import isqrt

unit = 10**12


def down(x):
    return F(x * unit // 1, unit)


def up(x):
    return -down(-x)


def root(x):
    return F(isqrt(x * unit**2 // 1) + 1, unit)


def series(x):
    a, total = F(1), F(0)
    for k in range(41):
        total += a
        a *= x/(k+1)
    assert x <= 5
    return down(total-2*a), up(total+2*a)


def harmonic(s, t, j):
    # Split the positive and negative terms before interval evaluation.
    a = b = F(1)
    low = high = F(0)
    for k in range(41):
        m = F(2, k+2)
        for i in range(j):
            m *= F(2*i-k, k+4+2*i)
        low += min(a*m,b*m)
        high += max(a*m,b*m)
        a *= 2*s/(k+1)
        b *= 2*t/(k+1)
    return down(low-2*b), up(high+2*b)


def certify(i):
    s,t = F(i,1000), F(i+1,1000)
    l,L = harmonic(s,t,0)
    v,V = harmonic(s,t,2)
    assert v > 0 and harmonic(s,t,6)[1] < 0
    tau = 9*max(0,harmonic(s,t,4)[1])
    H = L+5*V+tau
    err = H-(1+series(2*s)[0])/2
    U = H+err
    assert U < 32
    low = l-5*V/2-err
    assert low > 0
    q0 = down(1/H)
    q = up(1/low)
    for _ in range(5):
        c = 1-q
        q = up(1/(l+5*v*(c*(1+c)/2)**2-err))
    c = 1-q
    w = 1-c*c
    assert c > F(94,100) and q0 > F(3,100)
    eps = F(1,100000)
    loss = up((5*V*(1-(c*(1+c)/2)**2)+tau+err+2*eps/q0)/(5*v))
    assert 0 < loss < F(1,2)
    delta = up((1-root(1-4*loss/3)+F(1,unit))/2)
    d = up(q*(delta*H/low-q0+q*q/3))
    assert d > 0
    r = F(1414213562373,10**12)
    assert r*r < 2 < (r+F(1,unit))**2
    b = down(s*((s*r-1)*series(s*r)[0]+1)/(2*(r+F(1,unit))))
    h = up(t/2*((series(2*t)[1]-1)/2-s))
    assert 0 <= h-b and 27*(h-b)**2 <= 64*s*s
    # acos(c) <= sqrt(2q)/sqrt(1-q/2)
    ratio = up(root(2*q0/(1-q0/2))/(2*q0-q0*q0))
    slope = down(b*(1-3*w/2)/2-t*ratio/2)
    X = up(U*U*(V*(45*d/4+15*(w*root(2/c)+root(d))**2/4)+tau*2/c))
    Y = up(V*(45*(q*w*w+d)/4+15*(q*w*w+2*d)/4)+tau*q)
    assert Y < 1
    gap = down(2*low*slope-X/(1-Y))
    return gap,q0,q


if __name__ == '__main__':
    vals = [certify(i) for i in range(1840,2040)]
    assert min(x[0] for x in vals) > 4
    assert vals[0][1] > F(48,1000) and vals[-1][2] < F(35,1000)
    assert harmonic(F(2014,1000),F(2014,1000),4)[1] < 0
    assert harmonic(F(2015,1000),F(2015,1000),4)[0] > 0
    print('minimum margin, first and last budget brackets:',
          float(min(x[0] for x in vals)), *map(float, vals[0][1:]+vals[-1][1:]))
