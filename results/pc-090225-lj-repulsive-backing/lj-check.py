from math import acos, pi, factorial
from fractions import Fraction as F
from pathlib import Path

H = 100 * 2**16
D = (88*H//100)**2
M = 256
Q = 10**10
L = 10**6 * D * Q

def sine(j):
    t = F(min(j,M-j),M)
    return int(Q*sum((-1)**i * F(9869604+i%2,10**6)**i *
                     t**(2*i+1)/factorial(2*i+1) for i in range(8)))

S = [sine(j) for j in range(M+1)]
rings = []
cost = 0
for row in Path(__file__).with_name('lj-rings.txt').read_text().splitlines():
    a,b,w = map(int,row.split())
    assert min(a,b,w) >= 0
    a,b = a*H//100,b*H//100
    c = D-2*(a*a+b*b)
    cost += w*(D-max(0,c)-max(0,c+4*b*H-2*H*H))
    rings.append((a,b,c,w))
assert cost < 984000*D, cost/D

def cover(x,y,h,items):
    X,Y = x+h,y+h
    s,t = x*x+y*y,X*X+Y*Y
    if s>16*H**2 or t**3<=2*H**6 or X*X+max((y-H)**2,(Y-H)**2)<D:
        return 0
    if 2*t**3<7*H**6:
        p=t
    elif 2*s**3>7*H**6:
        p=s
    else:
        p=0
    if p:
        num,den = Y*(p**3-2*H**6)*H**7,p**7
    else:
        num,den = 81*Y,1000*H
    A=B=C=E=0
    keep=[]
    r,z=x+h//2,y+h//2
    for a,b,c,w in items:
        if 2*(max(x-a,a-X,0)**2+max(y-b,b-Y,0)**2)>=D:
            continue
        keep.append((a,b,c,w))
        u,v = c-2*(r*r+z*z)+4*b*z,4*a*r
        j = 0 if u<=-v else M if u>=v else round(M*acos(-u/v)/pi)
        assert 0<=j<=M
        k=w*j*(Q//M)
        A+=k*c
        B+=4*a*w*S[j]
        C+=4*b*k
        E+=2*k
    low=A+min(B*x-E*x*x,B*X-E*X*X)+min(C*y-E*y*y,C*Y-E*Y*Y)
    if low*den>=num*L:
        return 1
    assert h%2==0,(x/H,y/H,low/L,num/den)
    m=h//2
    return sum(cover(i,j,m,keep) for i in (x,x+m) for j in (y,y+m))

print(cost/D,cover(0,0,4*H,rings))
