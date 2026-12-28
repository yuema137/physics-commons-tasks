"""Small exact diagnostics for the cyclic support argument. Python 3 standard library."""
from itertools import combinations
from math import comb


def trim(a):
    while a and not a[-1]:
        a.pop()
    return a


def divide(a,b):
    a = a.copy()
    c = [0]*max(0,len(a)-len(b)+1)
    while len(a)>=len(b):
        i = len(a)-len(b)
        c[i] = a[-1]
        for j,v in enumerate(b):
            a[i+j] -= c[i]*v
        trim(a)
    return c,a


def cyclotomic(n):
    a = [-1]+[0]*(n-1)+[1]
    for d in range(1,n):
        if n%d==0:
            a,r = divide(a,cyclotomic(d))
            assert not r
    return a


def zeros(C,n,phi):
    # e_j evaluated as a sum of powers of a primitive root, then reduced.
    p = [[0]*n for _ in range(len(C)+1)]
    p[0][0] = 1
    for i,s in enumerate(C):
        for j in range(i+1,0,-1):
            for l,v in enumerate(p[j-1]):
                p[j][(l+s)%n] += v
    return [not divide(trim(a),phi)[1] for a in p]


def rank(A,p):
    r = 0
    for j in range(len(A[0])):
        for i in range(r,len(A)):
            if A[i][j]%p:
                break
        else:
            continue
        A[i],A[r] = A[r],A[i]
        for i in range(r+1,len(A)):
            A[i] = [(u*A[r][j]-v*A[i][j])%p for u,v in zip(A[i],A[r])]
        r += 1
    return r


def check(n):
    phi = cyclotomic(n)
    p = next(p for p in range(1001,5000) if (p-1)%n==0 and
             all(p%d for d in range(2,int(p**.5)+1)))
    w = next(w for w in range(2,p) if pow(w,n,p)==1 and
             all(pow(w,j,p)!=1 for j in range(1,n)))
    U = [pow(w,j,p) for j in range(n)]
    tested = exceptional = modular_skip = 0
    for t in range(2,n//2+2):
        m = n-t
        counts = [0]*t
        seen = set()
        for C in combinations(range(n),m):
            Z = zeros(C,n,phi)+[True]
            bad = False
            for j in range(2,t):
                if not (Z[j] and Z[j-1]):
                    continue
                bad = True
                l = min(j,m+1-j)
                if l!=j:
                    assert Z[l] and Z[l-1]
                    continue
                counts[j] += 1
                good = [a for a in C if not zeros(tuple(i for i in C if i!=a),n,phi)[j-2]]
                assert len(good)>=m-j+2
                for a,b in combinations(good,2):
                    key = (j,tuple(i for i in C if i not in (a,b)))
                    assert key not in seen
                    seen.add(key)
            if bad:
                exceptional += 1
                continue
            T = [i for i in range(n) if i not in C]
            h = [0]*n
            for i in T:
                d = U[i]
                for j in T:
                    if j!=i:
                        d = d*(U[i]-U[j])%p
                h[i] = pow(d,-1,p)
            # A good complex certificate can degenerate modulo a particular prime.
            for s in range(t+1):
                x = [(1+s*u)*v%p for u,v in zip(U,h)]
                A = [[x[(i-v)%n]+x[(i+v)%n] for i in T] for v in range(n//2+1)]
                if rank(A,p)==t:
                    tested += 1
                    break
            else:
                modular_skip += 1
        for j,c in enumerate(counts):
            if c:
                assert c*comb(m-j+2,2)<=comb(n,m-2)
    print(n,tested,exceptional,modular_skip)


if __name__=='__main__':
    print('N modular_full_rank adjacent_zero_exception modular_skip')
    for n in range(3,17):
        check(n)
