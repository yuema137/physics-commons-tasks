"""PC-90469. Exact 11-pulse exclusion, Python 3.9+, standard library only."""
from itertools import product,combinations
from functools import lru_cache
from math import gcd
from collections import Counter
def candidates(w=''):
    if len(w)<11:
        for i in '12345':
            if not any(w[k]>=i and all(abs(int(x)-int(i))!=1 for x in w[k:])
                       for k in range(len(w))):
                yield from candidates(w+i)
        return
    a,b,c,d,e=map(w.count,'12345')
    if min(b,d)<2 or c<3 or e<1 or (e==1 and a<2) or (a==0 and c==3 and d<4):return
    for s in (w,w[::-1]):
        if a==1 and not sub('54321',s):return
        if e==1 and not sub('12345',s):return
        t=s[s.index('3'):s.rindex('3')+1]
        if '2' not in t or '4' not in t:return
        if not a and not sub('234',t):return
    yield w
def sub(t,s):
    it=iter(s)
    return all(x in it for x in t)
def cuts(w):
    for j in [3,4,5,6,2,7,1,8]:
        for r in (w,w[::-1]):
            for l in combinations(range(11),j):
                if any(abs(int(r[i])-int(r[k]))<=1 for k in l for i in range(k) if i not in l):continue
                yield ''.join(r[i] for i in l),''.join(r[i] for i in reversed(range(11)) if i not in l)
def swap(p,x):
    i=int(x)-1
    return p[:i]+p[i+1]+p[i]+p[i+2:]
@lru_cache(None)
def perms(w):
    if not w:return {'012345'}
    p=perms(w[:-1])
    return p|{swap(v,w[-1]) for v in p}
def code(l,g,q):
    if l==0:return (q==2+g)-(q==4+g)
    return [0,2,-1,0,-1,0,0,0][q] if g==0 else [0,0,0,1,0,1,-2,0][q]
@lru_cache(None)
def vec(p):
    out=[]
    for h in [1,0]:
        for bits in product([0,1],repeat=6):
            if sum(bits)!=2+h or any(2*sum(bits[:j])>j for j in range(1,7)):continue
            u=[bits[p.index(i)] for i in '012345']
            i,j=4*u[1]+2*u[2]+u[0],4*u[4]+2*u[3]+u[5]
            for a,b in product([0,1],repeat=2):
                out.append(code(a,0,i)*code(b,h,j)-h*code(a,1,i)*code(b,0,j))
    return out
def add(B,v):
    while any(v):
        i=next(j for j,x in enumerate(v) if x)
        if i not in B:
            B[i]=v
            return True
        u=B[i]
        a,b=u[i],v[i]
        v=[a*x-b*y for x,y in zip(v,u)]
        d=gcd(*v)
        if d>1:v=[x//d for x in v]
    return False
def reject(l,r):
    p='012345'
    for x in l:p=swap(p,x)
    if any(p in perms(l[:i]+l[i+1:]) for i in range(len(l))):return False
    B={}
    for q in sorted(perms(l)-{p}):
        if sum(i>j for i,j in combinations(q,2))%2==len(l)%2:
            v=vec(q)
            add(B,v+[0]*56)
            add(B,[0]*56+v)
    # Pairs (a,b) encode a + sqrt(3)b. Include multiplication by sqrt(3).
    w=l+r
    for q in sorted(perms(r)):
        v=vec(q)
        for s,t in ([(1,1)] if '1' not in w else [(-1,1)] if w.count('5')==1 else [(1,0),(0,1)]):
            x=[(s if i<20 else t)*a for i,a in enumerate(v)]
            a=[3*z if i%4<2 else 0 for i,z in enumerate(x)]
            b=[0 if i%4<2 else x[i^1]*(1 if i%4==2 else 3) for i in range(56)]
            add(B,a+b)
            add(B,[3*z for z in b]+a)
            if len(B)==112:return False
    return add(B,vec(p)+[0]*56)
if __name__=='__main__':
    stats=Counter()
    remaining=[]
    for i,w in enumerate(candidates()):
        for l,r in cuts(w):
            if reject(l,r):
                stats[len(l)]+=1
                break
        else:
            remaining.append(w)
            front,g,h,k,back=w.split('3')
            assert '1' not in w
            if w!='23543234325':
                assert g==k=='2' and h in ('4','54','454')
                if h=='454':assert '4' not in front or '4' not in back
    assert i+1==554 and stats=={3:441,4:68,5:22,6:10}
    assert len(remaining)==13 and '23543234325' in remaining
    print(i+1,stats,remaining)
