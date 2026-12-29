"""PC-90229. Run with python3 -I -B odd.py (assertions required)."""
import json
from fractions import Fraction as Q
from math import isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

H = [1000,1569,2042,2462,2847,3205,3543,3864,4171,4467,4752,5029,5297,
     5559,5814,6063,6307,6545,6779,7009,7235,7457,7676,7891,8103,8313,
     8519,8723,8924,9123,9319,9514]
weights = [Q(i,1000) for i in H+[290*j+234 for j in range(33,65)]]
M = Q(185955292,10**9)
k = Q(4098,10000)
assert M*Q(9503,10000)**2 < k*k
f4 = (14+200*Q(6000,6023)**24+1074*Q(6000,6231)**24)/1000
assert f4 > Q(63,100)
assert M*Q(1288,2000)**2 > (17*Q(16,1000))**2
assert M*Q(1918,2000)**2 > (6*Q(68,1000))**2
N = 30
grid = 10**12
cube = sum(grid//(i*i+j*j+l*l)**2+1
           for i in range(-N,N+1) for j in range(-N,N+1)
           for l in range(-N,N+1) if i or j or l)
assert Q(cube,grid)+Q(24,N)+Q(2,3*N**3) < 17
s = Q(244,100)
assert 1-s*k>0 and 4*(1-s*k)*s*Q(16,1000) > (Q(9,1000)/s)**2

def bounds(y):
    a = isqrt(int(y*grid**2))
    return Q(a,grid), Q(a+1,grid)

def verify(size,ratio,rows):
    s,b = Q(size,1000),Q(ratio,100)
    x,y = Q(1),Q(1)
    for i,(slope,index,en,cn) in enumerate(rows):
        assert all(type(j) is int for j in (slope,index,en,cn))
        assert (slope==-1)==(i==len(rows)-1) and slope>=-1
        if slope==0:
            assert x==1
            y+=Q(1,500)
            continue
        assert 0<=index<42 and en>0 and cn>0
        r=int(slope>0)
        m=Q(slope,10000) if r else Q(1)
        u=Q(index%21,20)
        if index<21:
            loss,gain=Q(16,1000)*u*u,Q(32,1000)*u
        else:
            loss,gain=Q(68,1000)*u*(u+2),Q(272,1000)*u
        lo=bounds(y)[0]
        hi=bounds(y+Q(r,500))[1]
        heat=1-s*(k+loss)*hi
        bonus=s*gain*lo
        eps,c=Q(en,10**9),Q(cn,10**9)
        cap=c*y-b*b/(4*eps)
        assert heat>0 and cap>0
        for j,h in enumerate(weights,1):
            val=eps*((r+m*h)/j)**2-r*j-m*h*(heat*j+bonus)+c*h
            assert x*val<cap,(size,i,j)
        assert Q(29,100)*(c-m*bonus)<=r+m*heat*Q(234+290*129,1000)
        if r:
            x-=m/500
            y+=Q(1,500)
            assert x>0
    assert rows and rows[-1][0]==-1
    print(size,ratio,len(rows),"PASS")

data=json.loads(Path(__file__).with_name("odd.json").read_text())
assert [(s,b) for s,b,_ in data]==[(2045,100),(2085,90),(2126,80),
    (2166,70),(2246,50),(2346,25),(2405,10)]
for entry in data:
    verify(*entry)
