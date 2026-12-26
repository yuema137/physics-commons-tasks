# Ward identities of the kappa->infinity limit, sector of total test charge v0.
# n>0: sum_{k!=0} k v_{k+n} d/dv_k N - (1/d) sum_{j=1}^{n-1} j(n-j) d_{v_-j} d_{v_-(n-j)} N = 0 ; n<0: mirror.
# Unknown: polynomial N in v_k (k!=0), pos level = neg level <= l. Exact rank mod a large prime.
import sys
from collections import defaultdict
P=(1<<61)-1
def parts(n,m=None):
    m=m or n
    if n==0: yield (); return
    for a in range(min(n,m),0,-1):
        for r in parts(n-a,a): yield (a,)+r
def rank(rows):
    piv={}
    for r in rows:
        r=dict(r)
        while r:
            c=min(r)
            if c in piv:
                f=r[c]
                for k,x in piv[c].items():
                    y=(r.get(k,0)-f*x)%P
                    if y: r[k]=y
                    else: r.pop(k,None)
            else:
                inv=pow(r[c],P-2,P); piv[c]={k:x*inv%P for k,x in r.items()}; break
    return len(piv)
def sol(dn,dd,v0,L):
    dinv=dd*pow(dn,P-2,P)%P
    un=[tuple(sorted([a for a in p]+[-b for b in q])) for l in range(L+1) for p in parts(l) for q in parts(l)]
    eq=defaultdict(lambda: defaultdict(int))
    def der(m,k):
        c=m.count(k)
        if not c: return 0,None
        l=list(m); l.remove(k); return c,tuple(l)
    for i,m in enumerate(un):
        for n in [x for x in range(-L,L+1) if x]:
            s=1 if n>0 else -1; N=abs(n)
            for k in set(m):           # k v_{k+n} d_k
                c,r=der(m,k); t=k+n
                f=c*k*s
                if t==0: out=r; f*=v0
                else: out=tuple(sorted(r+(t,)))
                eq[(n,out)][i]=(eq[(n,out)][i]+f)%P
            for j in range(1,N):
                c1,r=der(m,-s*j)
                if not c1: continue
                c2,r2=der(r,-s*(N-j))
                if not c2: continue
                eq[(n,r2)][i]=(eq[(n,r2)][i]-dinv*j*(N-j)*c1*c2)%P
    rows=[{k:x for k,x in e.items() if x} for (n,o),e in eq.items()
          if max(sum(a for a in o if a>0),-sum(a for a in o if a<0))<=L]
    return len(un),len(un)-rank(rows)
for v0 in (0,1,2):
    for d in ((1,3),(3,5),(3,4),(9,10),(1,1),(1,4),(4,1)):
        print("charge",v0,"d=%d/%d"%d,[sol(*d,v0,L) for L in range(1,6)],flush=True)
