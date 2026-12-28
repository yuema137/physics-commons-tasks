"""Exact certificate for square and triangular edge-orbit reconstruction."""
from itertools import combinations, product
from collections import Counter
from functools import lru_cache
from fractions import Fraction

I=(1,0,0,1)
def mul(a,b):
    x,y,z,w=a
    p,q,r,s=b
    return (x*p+y*r,x*q+y*s,z*p+w*r,z*q+w*s)
def group(n):
    R=(0,-1,1,int(n==6))
    A=I
    G=[]
    for _ in range(n):
        G.extend((A,mul(A,(0,1,1,0))))
        A=mul(A,R)
    return G
def sub(a,b):
    return tuple(x-y for x,y in zip(a,b))
def block(a,b):
    return (a[:2]+b[:2],a[2:]+b[2:])
def hnf(rows):
    # Unimodular row Euclidean reductions, including zero pivots.
    rows=list(rows)
    i=0
    for j in range(4):
        for k in range(i,len(rows)):
            while rows[k][j]:
                if k==i: break
                q=rows[i][j]//rows[k][j]
                rows[i],rows[k]=rows[k],tuple(x-q*y for x,y in zip(rows[i],rows[k]))
        if i==len(rows) or not rows[i][j]: continue
        if rows[i][j]<0: rows[i]=tuple(-x for x in rows[i])
        for k in range(i):
            q=rows[k][j]//rows[i][j]
            rows[k]=tuple(x-q*y for x,y in zip(rows[k],rows[i]))
        i+=1
    return tuple(rows[:i])
Z=(0,)*4
def run(n,m):
    G=group(n)
    pairs={(i,j):[block(sub(k,I),Z)+block(Z,sub(mul(k,i),j)) for k in G]
           for i,j in combinations(G,2)}
    @lru_cache(None)
    def same(H,i,j):
        return any(hnf(H+rows)==H for rows in pairs[i,j])
    stats=Counter()
    leaves=set()
    def extend(H,L,start):
        if len(L)==m:
            stats[len(H)]+=1
            leaves.add((H,L))
            return
        for ix in range(start,len(G)-m+len(L)+1):
            g=G[ix]
            for K in {hnf(H+block(sub(I,h),sub(g,h))) for h in G}:
                if not any(same(K,i,j) for i,j in combinations(L+(g,),2)):
                    extend(K,L+(g,),ix+1)
    extend((),(I,),1)
    print(n,m,stats,len(leaves))
    return leaves
def points(H,v=()):
    if len(v)==4:
        yield v
        return
    r=H[3-len(v)]
    a=r[3-len(v)]
    t=sum(x*y for x,y in zip(r[4-len(v):],v))
    for j in range(a):
        yield from points(H,((Fraction(j)-t)/a % 1,)+v)
def act(g,v):
    x,y,z,w=g
    a,b=v
    return ((x*a+y*b)%1,(z*a+w*b)%1)
def key(G,a,b):
    P=((0,0),a,tuple((x+y)%1 for x,y in zip(a,b)))
    return min(tuple(sorted(act(g,sub(p,q)) for p in P)) for q in P for g in G)
def examples(n,d,a,bs):
    G=group(n)
    def scaled(v):
        return tuple(Fraction(x,d) for x in v)
    a=scaled(a)
    signatures=set()
    keys=set()
    for b in map(scaled,bs):
        assert len({(0,0),a,b})==3
        assert any(act((3,0,0,3),v)!=(0,0) for v in (a,b))
        edges=(a,b,sub(b,a))
        signatures.add(tuple(sorted(min(act(g,e) for g in G) for e in edges)))
        keys.add(key(G,a,sub(b,a)))
    assert len(signatures)==1 and len(keys)==len(bs)
    print('examples',n,len(keys))

def shells(n):
    # In a reciprocal basis at 90 or 60 degrees.
    t=int(n==6)
    N=27 if t else 18
    G=group(n)
    orbits={}
    for x,y in product(range(-8,9),repeat=2):
        q=x*x+t*x*y+y*y
        if q<=N:
            rep=min((a*x+b*y,c*x+d*y) for a,b,c,d in G)
            assert orbits.setdefault(q,rep)==rep
    print('shells',n,sorted(orbits))

if __name__=='__main__':
    examples(4,6,(0,2),[(1,4),(2,1)])
    examples(6,9,(1,2),[(3,5),(4,3),(4,6)])
    for n,m in ((4,3),(6,4)):
        shells(n)
        leaves=run(n,m)
        G=group(n)
        c=Counter()
        for H,L in leaves:
            assert len(H)==4
            for v in points(H):
                assert all(sum(x*y for x,y in zip(r,v))%1==0 for r in H)
                k=len({key(G,v[:2],act(g,v[2:])) for g in L})
                c[k]+=1
                assert k<m
        print(c)
