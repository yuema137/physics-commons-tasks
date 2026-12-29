from itertools import combinations
from math import prod, factorial
from functools import lru_cache

M=1000

@lru_cache(None)
def vertices(R):
    moments=[M**4,R*M**3,(R**2+R*M)*M**2,(R**3+3*R**2*M+R*M**2)*M,
             R**4+6*R**3*M+7*R**2*M**2+R*M**3]
    vs=[]
    for S in combinations(range(18),5):
        v=[0]*18
        for k in S:
            c=[1]
            for j in S:
                if j!=k:
                    c=[x-j*y for x,y in zip([0]+c,c+[0])]
            n=sum(a*b for a,b in zip(c,moments))*factorial(17)
            den=prod(k-j for j in S if j!=k)
            assert n%den==0
            v[17-k]=n//den
            if v[17-k]<0:break
        else:
            assert v[0]>0
            vs.append(v)
    assert vs
    return vs

def add(*terms):
    out={}
    for k,t in terms:
        for j,v in t.items():out[j]=out.get(j,0)+k*v
    return {j:v for j,v in out.items() if v}

class Model:
    def var(self,cap):
        self.box.append(cap)
        return {len(self.box)-1:1}
    def le(self,*args):
        self.rows.append(add(*args))
    def eq(self,*args):
        self.le(*args)
        self.le(*[(-k,v) for k,v in args])
    def __init__(self,R):
        vs=vertices(R)
        def bound(fn):return max(-(-M*fn(v)//v[0]) for v in vs)
        C=[bound(lambda v:v[j]) for j in range(18)]
        self.U=[bound(lambda v:sum(v[1:i+1])) for i in range(17)]
        self.B=[bound(lambda v:sum(max(0,s*(j-7))*v[j] for j in range(1,17))) for s in [-1,1]]
        self.box=[]
        self.rows=[]
        self.C=C
        p=[self.var((c+M-1)//M) for c in C]
        one=p[0]
        self.one=one
        tot=add(*[(1,x) for x in p])
        for t in range(1,5):
            self.eq((R**t,tot),*[( -M**t*prod(17-j-u for u in range(t)),x) for j,x in enumerate(p)])
        z={(i,d,e):self.var(4) for i in range(17) for d in range(i+1) for e in range(17-i)}
        for j in range(17):
            for x in range(17-j):
                self.eq((-1,p[j]),*[(1,z[x+d,d,j-d]) for d in range(j+1)])
        self.T=[{}]
        self.data={}
        V=[];YV=[];WV=[]
        for i in range(1,17):
            F=[z[i,d,0] for d in range(i+1)]
            T=add(*[(1,x) for x in F[1:]])
            self.T.append(T)
            for d in range(1,i):self.le((1,z[i-1,d,0]),(-1,F[d]))
            for e in range(1,17-i):self.le((1,z[i,0,e]),(-1,z[i-1,0,e]))
            for e in range(17-i):
                Z=[z[i,d,e] for d in range(i+1)]
                g=Z[0]
                N=add(*[(1,x) for x in Z[1:]])
                S,A,D=[add(*[(d**k,x) for d,x in enumerate(Z)]) for k in range(3)]
                v=self.var(300);w=self.var(4800)
                V.append((1,v));YV.append((16-i-e,v));WV.extend([(i,v),(-1,w)])
                if e==0:
                    v0=v
                    y=[self.var(64) for x in F]
                    q=[self.var(1024) for x in F]
                    self.eq((-1,A),*[(1,x) for x in y])
                    self.eq((1,v),(-1,D),*[(d,x) for d,x in enumerate(y)])
                    self.eq(*[(1,x) for x in q],*[(-d,x) for d,x in enumerate(y)])
                    self.eq((1,w),*[(-d*d,x) for d,x in enumerate(y)],*[(d,x) for d,x in enumerate(q)])
                    for d in range(i+1):
                        for t in range(7):
                            self.le((2*t,y[d]),(-t*t,F[d]),(-1,q[d]))
                else:
                    self.le((M,v),(-C[e],v0))
                    for d in range(1,i+1):
                        self.le((M,Z[d]),(-C[e],F[d]))
                        self.le((M,Z[d]),(-C[d],g))
                    for t in range(7):
                        self.le((1,v),(-1,D),(2*t,A),(-t*t,S))
                self.data[i,e]=(Z,N,S,A,D,v,w,y,q)
        self.eq((-R**2,tot),(2*M**2,add(*V)))
        self.eq((-R**3,tot),(6*M**3,add(*YV)))
        self.eq((-R**3,tot),(3*M**3,add(*WV)))
        self.base=len(self.rows)
        self.L=[0]*17

    def update(self):
        for (i,e),(Z,N,S,A,D,v,w,y,q) in self.data.items():
            L,U=self.L[i],self.U[i]
            l=max(0,(7*L-self.B[0])*M//(M+L))
            h=min(i*M,-(-(7*U+self.B[1])*M//(M+U)))
            g=Z[0];T=self.T[i];c=self.C[e]
            self.le((M,N),(-U,g))
            self.le((-M,N),(L,g))
            self.le((M,w),(-h,v))
            self.le((-M,w),(l,v))
            if not e:
                for d,x in enumerate(Z):
                    self.le((M*M,q[d]),(-(l+h)*M,y[d]),(l*h,x))
                    if d:
                        self.le((M*M,y[d]),(-l*M,x),(-M*self.C[d],y[0]),(self.C[d]*l,self.one))
                        self.le((-M*M,y[d]),(h*M,x),(M*self.C[d],y[0]),(-self.C[d]*h,self.one))
                if i>1:
                    prev=self.data[i-1,0]
                    dist=[max(0,l-M*d,M*d-h)**2 for d in range(i+1)]
                    self.le((M*M,prev[5]),(-M*M,v),*[(dist[d],x) for d,x in enumerate(Z)],*[(-dist[d],x) for d,x in enumerate(prev[0])])
            else:
                self.le((M*M,N),(-L*M,g),(-c*M,T),(c*L,self.one))
                self.le((-M*M,N),(U*M,g),(c*M,T),(-c*U,self.one))
                self.le((M,A),(-h,S))
                self.le((-M,A),(l,S))
                self.le((M*M,D),(-(l+h)*M,A),(l*h,S),(-M*M,v))
                for k in (-6,-2,1,4,6):
                    ts=[max(2*l,min(2*h,M*(d+k))) for d in range(i+1)]
                    self.le((4*M*M,w),(-4*M*M*k,v),*[(-d*(ts[d]-2*M*k)*(2*M*d-ts[d]),x) for d,x in enumerate(Z)])
            for b in (0,49):
                self.le((-(M+L)*(M+U),v),(b*M*M,N),(b*L*U,g),
                        *[((d*d-b)*M*(M+ (L if d*d>=b else U)),Z[d]) for d in range(1,i+1)])

    def children(self,i,s):
        assert 1<=i<=16 and self.L[i]<s<self.U[i]
        L,U=self.L,self.U
        self.U=[min(x,s) if j<=i else x for j,x in enumerate(U)]
        yield
        self.U=U
        self.L=[max(x,s) if j>=i else x for j,x in enumerate(L)]
        yield
        self.L=L
