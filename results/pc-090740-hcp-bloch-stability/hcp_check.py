from fractions import Fraction as F
from itertools import product
from math import ceil, factorial
import numpy as np

U, T = 10**6, 10**9
lo, hi = F(2,3)-F(1,4000), F(2,3)
rows = []
mom = [0]*5
for i,j,l,b in product(range(-11,12),range(-10,11),range(-6,7),range(2)):
    x,y,z = 2*i+j+b, 3*j+b, 2*l+b
    f = F(x*x,4)+F(y*y,12)+hi*z*z
    if not 0 < f <= 49:
        continue
    g = f-(hi-lo)*z*z
    q,r = F(943,1000)*g, F(944,1000)*f
    a = 12*(1/r**4-1/q**7)
    d = 168/r**7-96/q**4
    d /= f if d >= 0 else g
    p = [F(x,2),F(y,4),F(3*z,4)]
    G = [1,F(3,4),F(9,16)/(hi if a>=0 else lo)]
    K = [[(a*G[h] if h==k else 0)+d*p[h]*p[k] for k in range(3)] for h in range(3)]
    A = [int(U*K[h][k]//1)-2*(h==k) for h in range(3) for k in range(3)]
    m = max(sum(map(abs,A[t:t+3])) for t in (0,3,6))
    v = [3*x,2*y,3*z]
    for h in range(5):
        mom[h] += m*(sum(abs(w) for w in v)**h if h!=2 else sum(w*w for w in v))
    rows.append((v,b,A))
V = np.array([v for v,b,A in rows],dtype=np.int64)
W = np.array([A for v,b,A in rows],dtype=np.int64)
B = np.array([b for v,b,A in rows],dtype=np.int64)[:,None]
assert mom[0]*2*T < 2**63
print(len(rows),mom,flush=True)

def trig(n,h):
    # Steps h/6; round the sine and cosine of one step, then recur.
    P = 10**20
    c,s = [round(P*sum((-1)**j*(h/6)**(2*j+b)/factorial(2*j+b)
                       for j in range(9))) for b in (0,1)]
    a,b = P,0
    C,S = [],[]
    for _ in range(n+1):
        C.append(round(F(T*a,P)))
        S.append(round(F(T*b,P)))
        a,b = (c*a-s*b)//P,(s*a+c*b)//P
    return np.array(C+C[:0:-1]),np.array(S+[-v for v in S[:0:-1]])

def check(r,n,last):
    h = r/n
    N = int(abs(V).sum(1).max())*n
    assert N<10000 and h<=1
    C,S = trig(N,h)
    err = ceil(h*h*mom[2]/288 + F(2*mom[0],T))
    extra = [0,0]
    if last:
        cross = F(mom[3],6*6**3)
        extra = [ceil(r**4*(F(mom[4],24*6**4)+cross)),
                 ceil(r**2*(F(3*mom[2],2*36)+cross))]
    pts = np.array([p for p in product(range(n+1),repeat=3) if max(p)>=n//2],dtype=np.int64)
    assert n%2==0 and n<=100
    Z = np.concatenate([W,W*(1-2*B)],axis=1)
    base = W.sum(0)*T
    for start in range(0,len(pts),400):
        p = pts[start:start+400]
        j = p@V.T
        L = C[j]@Z
        D = S[j]@(W*B)
        def mat(x):
            return (x//T).reshape(-1,3,3)
        M = np.concatenate([np.concatenate([mat(base-L[:,:9]),mat(D)],2),
                            np.concatenate([mat(D),mat(base-L[:,9:])],2)],1)
        t = 3120000*h*h/24
        tail = -(-((p*p)@np.array([24,32,9]))*t.numerator//t.denominator) if r<=F(2,5) else 180000
        for k in range(6):
            M[:,k,k] -= err+6+extra[k//3]+(tail if k<3 else 180000)
        for k in range(6):
            assert np.max(np.abs(M))<3000000000
            d = M[:,0,0]
            if d.min()<=0:
                print('fail',r,n,err,k,p[d.argmin()],d.min(),flush=True)
                return False
            if k==5:
                break
            M = M[:,1:,1:]-(M[:,1:,:1]*M[:,:1,1:])//d[:,None,None]
            for t in range(5-k):
                M[:,t,t] -= 5-k
    print('ok',r,n,err,extra,len(pts),flush=True)
    return True

for j in range(9):
    assert check(F(16,5*2**j),16,j==8)
