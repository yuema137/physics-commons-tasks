from itertools import product, permutations
from math import factorial as fac, prod, comb
from collections import Counter
from functools import lru_cache


def quotient(a,b):
    d,r = divmod(a,b)
    if r:
        raise ArithmeticError("inexact elimination")
    return d


def gram(m):
    q = sum(m)
    rows = list(product(*(range(u+1) for u in m)))
    N = len(rows)
    counts = [[[0]*q for j in rows] for i in rows]
    for w in set(permutations(sum(([i]*u for i,u in enumerate(m)), []))):
        data = []
        for bits in product(range(2), repeat=q):
            i = rows.index(tuple(sum(b for b,c in zip(bits,w) if c==l) for l in range(len(m))))
            data.append((i,sum(j*b for j,b in enumerate(bits))))
        for i,r in data:
            for j,s in data:
                counts[i][j][(r-s)%q] += 1
    def val(c):
        if q==4:
            assert c[1]==c[3]
            return c[0]-c[2]
        assert len(set(c[1:]))==1
        return c[0]-c[1]
    G = [[val(c) for c in line] for line in counts]
    H = [r.copy() for r in G]
    piv = []
    old = 1
    for i in range(N):
        d = H[i][i]
        if not d:
            assert not any(H[i][i:])
            continue
        assert d>0
        piv.append(i)
        for j in range(i+1,N):
            for l in range(i+1,N):
                H[j][l] = quotient(d*H[j][l]-H[j][i]*H[i][l],old)
        old = d
    assert piv[0]==0 and all(0<sum(rows[i])<q for i in piv[1:])
    return rows, [[r[i] for i in piv] for r in G], [[G[i][j] for j in piv] for i in piv]


def coefficients(m, data, sign, small):
    rows,K,J = data
    q = sum(m)
    pairs = [(i,j) for i in range(len(J)) for j in range(i+1)]
    # Second index 0,1,2 multiplies b^2, ab, a^2 respectively.
    P = [[[0]*len(pairs) for _ in range(3)] for _ in range(2*q+1)]
    for h,(i,j) in enumerate(pairs):
        c = fac(q)*J[i][j]
        P[0][0][h] = P[2*q][2][h] = c
        P[0][2][h] = P[2*q][0][h] = (q+1)*c
    for l,r in enumerate(rows):
        d = sum(r)
        f = prod(fac(u-v)*fac(v) for u,v in zip(m,r))
        for h,(i,j) in enumerate(pairs):
            c = f*K[l][i]*K[l][j]
            P[2*d][0][h] -= (1+r[0])*c
            P[2*d][2][h] -= (1+m[0]-r[0])*c
        if r[0]<m[0]:
            v = rows.index((r[0]+1,)+r[1:])
            c = f*(r[0]+1)*(sign if d==q-1 else 1)
            for h,(i,j) in enumerate(pairs):
                P[2*d+1][1][h] -= c*(K[l][i]*K[v][j]+K[v][i]*K[l][j])
    if small:
        for d,M in enumerate(P):
            assert M[0][0]==(fac(q)*J[0][0]*(q-m[0]) if d==2*q else 0)
            M[0][0] = 0
            for h,(i,j) in enumerate(pairs):
                times = (i==0)+(j==0)
                if times:
                    z = [r[h] for r in M]
                    assert not any(z[:times])
                    for u in range(3):
                        M[u][h] = sum(comb(times,u-v)*z[v+times]
                                      for v in range(3-times) if 0<=u-v<=times)
    return P


@lru_cache(None)
def weights(n,l,r):
    # (l0+l1*z)^j (r0+r1*z)^(n-j), indexed by z power then j
    return [[sum(comb(j,h)*comb(n-j,i-h)*l[0]**(j-h)*l[1]**h*
                 r[0]**(n-j-i+h)*r[1]**(i-h)
                 for h in range(max(0,i+j-n),min(i,j)+1)) for j in range(n+1)]
            for i in range(n+1)]


def positive(v):
    A = []
    while v:
        i = len(A)+1
        A.append(v[:i])
        v = v[i:]
    old = 1
    for i,row in enumerate(A):
        d = row[i]
        if d<=0:
            return False
        for j in range(i+1,len(A)):
            b = A[j]
            for k in range(i+1,j+1):
                b[k] = quotient(d*b[k]-b[i]*A[k][i],old)
        old = d
    return True


def combine(w,V):
    return [sum(a*b for a,b in zip(w,c)) for c in zip(*V)]


def verify(P,x0,x1,den):
    c = Counter()
    def visit(x0,x1,dx,y0,y1,dy,depth):
        if depth>24:
            raise ValueError(x0/dx,x1/dx,y0/dy,y1/dy)
        for wx in weights(len(P)-1,(x0,x1),(dx,dx)):
            V = [combine(wx,L) for L in zip(*P)]
            for wy in weights(2,(y0,y1),(dy-y0,dy-y1)):
                if not positive(combine(wy,V)):
                    if depth%2==0:
                        for a,b in [(2*x0,x0+x1),(x0+x1,2*x1)]:
                            visit(a,b,2*dx,y0,y1,dy,depth+1)
                    else:
                        for a,b in [(2*y0,y0+y1),(y0+y1,2*y1)]:
                            visit(x0,x1,dx,a,b,2*dy,depth+1)
                    return
        c[depth]+=1
    visit(x0,x1,den,0,1,1,0)
    return sum(c.values()),max(c)


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("run without -O")
    for q in (4,5):
        leaves = 0
        for k in range(1,q+1):
            for h in range(k//2+1):
                m = (q-k,k-h,h)
                data = gram(m)
                for sign in (1,-1):
                    low = verify(coefficients(m,data,sign,True),0,1,2)
                    high = verify(coefficients(m,data,sign,False),1,2,2)
                    leaves += low[0]+high[0]
                    print(m,len(data[2]),sign,low,high)
        print(q,leaves,'leaves',leaves*3*(2*q+1),'matrix tests')
