"""Exact low-bias ((9,108,2)) exclusion certificate; Python 3.9+, standard library."""
from fractions import Fraction
from itertools import combinations_with_replacement, permutations
from math import comb, gcd, prod
from pathlib import Path
import json

K, D = 108, 512
types = [(a,b,c,d) for a,b,c in combinations_with_replacement(range(10),3)
         for d in range(0,10-a-b-c,2)]
n = len(types)
assert n == 109
ordered = []
for m,(x,y,z,d) in enumerate(types):
    for a,b,c in set(permutations((x,y,z))):
        ordered.append((m,a,b,c,d,9-a-b-c-d,b+c+d,a+c+d,a+b+d))

def ui(j):
    return types.index((0,0,j,0))

def row():
    return [0]*n

eq = []
for m,(a,b,c,d) in enumerate(types):
    if 1 in (b+c+d,a+c+d,a+b+d):
        z=row()
        z[m]=1
        eq.append(z)
for t in range(10):
    p,q,r=row(),row(),row()
    p[ui(t)] = -D
    for m,a,b,c,d,e,i,j,k in ordered:
        if k==t:
            p[m]+=K
            q[m]+=k-2*d
            r[m]+=3*(9-k)-4*c
    eq.extend([p,q,r])
kl=row()
for t in range(10):
    kl[ui(t)]=27-4*t
eq.append(kl)

def fall(x,k):
    return prod(range(x-k+1,x+1))

def gram(tag,w,shift=False):
    if tag=='u8':
        # The first (unflipped) weight-one complement row, not the variable u_8.
        v=row()
        v[0]=9*24*(256-2*K)**2
        for t in range(1,9):
            v[ui(t)]=4*K*K*(9-t)*(24-4*t)
        return v
    assert len(w)==10 and all(isinstance(x,int) for x in w)
    if tag<60:
        h,l=[(h,l) for h in range(4) for l in range(4-h)][tag//6]
        assert h+l<=3 and tag%6<3
        mode=tag%6
    else:
        assert tag in (60,62,64,66,68,70)
        h,l=[(0,0),(1,0),(2,0),(0,1),(1,1),(0,2)][(tag-60)//2]
        mode=3
    v=row()
    for m,a,b,c,d,e,i,j,k in ordered:
        omitted=int(mode==3)
        if c+d<h or e<omitted:
            continue
        colors=sum(comb(c,h-r)*2**(h-r)*comb(d,r)*(-1)**r for r in range(h+1))
        diff=sum(comb(l,r)*fall(c+d-h,r)*fall(e-omitted,r)*
                 fall(a,l-r)*fall(b,l-r)*(-1)**(l-r) for r in range(l+1))
        delta=D*int(k==0)
        factor=[K,delta-K,9*delta-4*(9-k)*K,e*(delta-4*K)][mode]
        if shift:
            factor=[0,0,9*delta,e*delta][mode]
        v[m]+=w[i]*w[j]*colors*diff*factor
    return v

def insert(basis,v):
    v=v.copy()
    for i in range(len(v)):
        if not v[i]:
            continue
        if i not in basis:
            basis[i]=v
            return True
        b=basis[i]
        v=[b[i]*x-v[i]*y for x,y in zip(v,b)]
        g=gcd(*v)
        if g>1:
            v=[x//g for x in v]
    return False

rays=json.loads(Path(__file__).with_name('rays108.json').read_text())
positive=[gram(tag,w) for tag,w in rays]
base={}
rows=[v for v in eq if insert(base,v)]
assert len(rows)==33 and len(positive)==75
rows+=positive
target=row()
for i in (2,3,5,6,7):
    target[ui(i)]=-1
# Solve rows^T lambda = target over Q and verify the exact identity.
basis={}
for col in zip(*rows,target):
    insert(basis,list(col))
assert set(basis)==set(range(n-1))
lam=[Fraction(0)]*(n-1)
for i in reversed(range(n-1)):
    b=basis[i]
    lam[i]=(Fraction(b[-1])-sum(b[j]*lam[j] for j in range(i+1,n-1)))/b[i]
assert all(x>0 for x in lam[33:])
assert all(sum(a*b for a,b in zip(col,lam))==t for col,t in zip(zip(*rows),target))
print('rank 108; all 75 inequality multipliers strictly positive')
values={(0,0,0,0):729,(0,0,0,4):-20,(0,0,0,8):-420,(0,0,1,8):2240,
        (0,0,4,0):54,(0,0,4,4):-140,(0,0,5,4):128,(0,0,8,0):945,
        (0,0,9,0):1728,(0,4,4,0):-70,(1,1,1,2):40,(1,1,1,6):560,
        (1,1,5,2):280}
point=[values.get(t,0) for t in types]
assert all(sum(x*y for x,y in zip(v,point))==0 for v in eq+positive)
print('unique normalized point: 729 u4 = 54, 729 z0004 = -20, complement row = 0')
assert 9*point[types.index((0,0,0,4))]+point[ui(4)]<0
print('contradiction: 729 (9 z0004 + u4) = -126')

# Perturbation bounds for arbitrary, possibly impure codes.
cost=[1000]*33+[30000000]
for tag,w in rays[1:]:
    cost.append(5*max(map(abs,gram(tag,w,True))))
budget=sum(abs(a)*b for a,b in zip(lam,cost))
def expansion(t):
    mat={}
    for col in zip(*rows,[int(i==0) for i in range(n)],t):
        insert(mat,list(col))
    assert len(mat)==n
    x=[Fraction(0)]*n
    for i in reversed(range(n)):
        b=mat[i]
        x[i]=(Fraction(b[-1])-sum(b[j]*x[j] for j in range(i+1,n)))/b[i]
    assert all(sum(a*b for a,b in zip(col,x))==y for col,y in
               zip(zip(*rows,[int(i==0) for i in range(n)]),t))
    return x
def bound(x):
    return sum(abs(a)*b for a,b in zip(x,cost))+budget*max(abs(a/b) for a,b in zip(x[33:],lam[33:]))
t=row()
t[types.index((0,0,0,4))]=9
t[ui(4)]=1
x=expansion(t)
assert x[-1]==Fraction(-126,729)
assert budget<57000 and bound(x)<3*10**9 and budget/lam[33]<5*10**10
print('exact bounds: budget < 57000, W error < 3e9 r, complement upper bound < 5e10 r')
