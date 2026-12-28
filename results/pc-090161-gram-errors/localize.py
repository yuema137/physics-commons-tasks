"""Exact local trace charges for Zhang & Cui's pinned Gram data."""
import json
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import isqrt, ceil
from pathlib import Path
from functools import lru_cache

def tests():
    blocks = [[] for _ in range(6)]
    for n in range(1, 4):
        for w in product(range(-3, 4), repeat=n):
            neg = sum(x < 0 for x in w)
            single = len({abs(x) for x in w if x}) == 1
            if not neg or any(x == abs(y) for x,y in zip(w,w[1:])):
                continue
            if n == 3 and not single and not any(x == y < 0 for x,y in zip(w,w[1:])):
                continue
            blocks[2*(n%2)+neg%2].append((0,w))
            if n < 3 and single:
                blocks[6-n].extend((i,w) for i in (1,2,3))
    for b in blocks[4:]:
        b.sort(key=lambda t:t[0])
    return blocks

@lru_cache(None)
def expand(w):
    if sum(x<0 for x in w)%2:
        return ()
    assert sum(x<0 for x in w)>=2
    v=min(t[k:]+t[:k] for t in (w,w[::-1]) for k in range(len(w)))
    for k,x in enumerate(v):
        if x>=0 and v[(k+1)%len(v)]==x:
            rest=(v[k:]+v[:k])[2:]
            terms=expand(rest)
            if x:
                terms+=tuple((m,-s) for m,s in expand((-x,-x)+rest))
            return terms
    return ((v,1),)

def block(nodes,relations,arrays):
    coef=defaultdict(F)
    def add(w,c):
        for v,s in expand(w):
            coef[v]+=s*c
    for w,b in relations:
        assert w[0]>0 and w[0]==-w[1]
        add(tuple(w),F(b,2**50))
        add(tuple(w[1::-1]+w[2:]),F(b,2**50))
    assert len(arrays)==6
    d=[(isqrt(4*x)+1)//2 for x in nodes]
    for words,A in zip(tests(),arrays):
        assert all(len(row)==len(words) for row in A)
        for m,(i,u) in enumerate(words):
            for n,(j,v) in enumerate(words[:m+1]):
                c=F((1+(n!=m))*sum(row[m]*row[n] for row in A),2**76)
                if not i:
                    add(u[::-1]+v,c)
                else:
                    c*=F(2*d[i-1]*d[j-1],nodes[i-1]+nodes[j-1])
                    for z in ((0,i),(0,-i),(j,0),(-j,0)):
                        add(u[::-1]+z+v,c)
    pure=[[ceil(10**11*coef.pop((-i,)*(2*p))) for p in (1,2,3)] for i in (1,2,3)]
    charge=[F() for _ in nodes]
    for w,c in coef.items():
        ys=[-x-1 for x in w if x<0]
        for i in ys:
            charge[i]+=abs(c)/len(ys)
    return pure,charge

data=json.loads(Path(__file__).with_name('grams.json').read_text())
assert [x[0] for x in data]==[[3,5,9],[5,9,15],[7,13,21],[9,17,29],[11,21,35],[13,25,41],[1,2,4]]
total=F()
rows=[]
cost=defaultdict(F)
for nodes,relations,arrays in data:
    pure,charge=block(nodes,relations,arrays)
    rows.append((nodes,pure))
    print(nodes,pure,[float(x)*1e6 for x in charge])
    total+=sum(charge)
    for i,c in zip(nodes,charge):
        if nodes[0]==1:
            for r in range(1+14*i,65,2*i):
                cost[r]+=c
        else:
            cost[i]+=c
assert total==F(16299872361702203574575053183,592382783534578209611154676776960)
assert max(cost.values()) < F(40342,10**10)
print('max charge',max(cost,key=cost.get),max(cost.values()))
