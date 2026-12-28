"""Exact scalar checks and enumeration for seven.cpp. Standard Python 3."""
from fractions import Fraction as F
from itertools import product, permutations
from collections import Counter

if not __debug__:
    raise RuntimeError("Run with assertions")

def atan_bounds(d):
    a=sum(F((-1)**k,(2*k+1)*d**(2*k+1)) for k in range(20))
    return a,a+F(1,41*d**41)

a,b=atan_bounds(5)
c,d=atan_bounds(239)
P=F(0x1921fb54442d18,2**51)
assert P-F(1,10**15)<16*a-4*d<16*b-4*c<P+F(1,10**15)
assert F(2771,100)**2<16**2*3
assert (F(4)+4*F('5.51'))/512<F('0.051')
assert F(5,4)**3/8<F('.245')
assert F(82,100)**2>F(2,3)
assert F(1,2)*(F(82,100)+F(82,100)**3)<F('.7')
assert F('1.18')**2>F('5.5')/4

# Absolute size and absolute roundoff on the computed Taylor coefficients.
grid=10**38
def up(x):
    return F(-(-x*grid//1),grid)

class Bound:
    def __init__(self,m=0,e=0):
        self.m,self.e=up(F(m)),up(F(e))
    @staticmethod
    def op(m,e):
        return Bound(m,e+F(1,2**53)*(m+e)+F(1,grid))
    def __add__(x,y):
        return Bound.op(x.m+y.m,x.e+y.e)
    def __mul__(x,y):
        return Bound.op(x.m*y.m,x.e*(y.m+y.e)+x.m*y.e)
    def __truediv__(x,d):
        return Bound.op(x.m/d,x.e/d)

def add(x,y):
    return x[0]+y[0],x[1]+y[1]

def scale(n,x):
    return Bound(n)*x[0],Bound(n)*x[1]

def div(x,n):
    return x[0]/n,x[1]/n

def mul(x,y):
    return x[0]*y[0],x[0]*y[1]+x[1]*y[0]

def zero():
    return Bound(),Bound()

# One common bound for x and y, for either variation, and for any argument.
X=[(Bound(12),Bound(1)),div((Bound(5),Bound(2)),8)]
SC=[]
W=[None]
for k in range(17):
    z=add(X[k],X[k])
    if k==0:
        g=Bound(1,F(1,10**13)+z[0].e)
        SC.append((g,g*z[1]))
    else:
        W.append(scale(k,z))
        u=zero()
        for j in range(1,k+1):
            u=add(u,mul(W[j],SC[k-j]))
        SC.append(div(u,k))
    a=add(SC[k],SC[k])
    xx=add(a,scale(2,SC[k]))
    yy=scale(3,a)
    assert all(t.m<=w.m and t.e<=w.e for t,w in zip(xx,yy))
    X.append(div(yy,128*(k+1)*(k+2)))
pos,vel=zero(),zero()
for k in reversed(range(19)):
    pos=add(pos,X[k])
    vel=add(vel,scale(8*k,X[k]))
print("roundoff pos,vel", [float(x.e) for x in pos+vel])
assert max(x.e for x in pos+vel)<F(1,10**10)

# Supremum of scaled Taylor derivatives along the exact flow.
A=[0,F(5,8)]
B=[F(1)]
D=[F(7,6),F(1,4)]
for k in range(18):
    if k:
        B.append(sum(j*A[j]*B[k-j] for j in range(1,k+1))/k)
    E=sum(D[j]*B[k-j] for j in range(k+1))
    A.append(B[k]/(16*(k+1)*(k+2)))
    D.append(E/(16*(k+1)*(k+2)))
assert F(8*19)*max(A[19],D[19])<F(6,10**11)
assert F(3)*F('2.5')*(F(1,10**10)+F(6,10**11))<F('1.3e-9')

def bits(w):
    return ''.join(str(int(w[j-1]!=w[(j+1)%len(w)])) for j in range(len(w)))

def classify(w):
    if any(w[j-1]==w[j] for j in range(7)):
        return "old no"
    b=bits(w)*3
    if any(p in b for p in ('11111','111100','001111','0011100')):
        return "old no"
    if '111' not in b:
        return "yes"
    assert '10101111' in b
    return "new no"

words=[''.join(w) for w in product('123',repeat=7)]
counts=Counter(map(classify,words))
assert counts=={'old no':2103,'yes':42,'new no':42}
seed='3132132'
assert {w for w in words if classify(w)=='new no'}=={
    (seed[j:]+seed[:j]).translate(str.maketrans('123',''.join(p)))
    for p in permutations('123') for j in range(7)}
print(counts)
events={0:3,1:1}
for j in range(2,7):
    events[j]=events[j-2] if j==2 else 6-events[j-1]-events[j-2]
for j in range(1,4):
    events[-j]=3-events[j] if events[j]!=3 else 3
block=''.join(str(events[j]) for j in range(-3,7))
assert bits(block)[1:-1]=='10101111'
print('excluded example',block)
for n in (8,9,10):
    before={''.join(t) for t in product('01',repeat=n-2)
            if not any(p in ''.join(t) for p in ('11111','111100','001111','0011100'))}
    after={s for s in before if '10101111' not in s and '11110101' not in s}
    print('finite length',n,'old and new upper bounds',6*len(before),6*len(after))
