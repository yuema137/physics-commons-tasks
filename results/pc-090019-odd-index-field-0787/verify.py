"""Certificate in ball arithmetic (python-flint, 128 bits).  python verify.py field.json 0.015
Links = integer quaternions / their norm, sites in lexicographic order on 2^4. Certifies the plaquette defect in the spin-3/2
representation, the number of negative eigenvalues of the full kernel, and a lower bound for its gap."""
import sys,json,itertools,numpy as np
from flint import arb,acb,acb_mat,ctx,fmpq
ctx.prec=128
q=np.array(json.load(open(sys.argv[1]))["links"],dtype=object)
# U = q0 + i(q1 s1+q2 s2+q3 s3)
sites=list(itertools.product(range(2),repeat=4));ix={s:i for i,s in enumerate(sites)};up=lambda x,m:ix[tuple((v+(k==m))%2 for k,v in enumerate(sites[x]))]
def unit(v):v=[int(a) for a in v];n=arb(sum(a*a for a in v)).sqrt();return [arb(a)/n for a in v]
q=[[unit(q[x,m]) for m in range(4)] for x in range(16)]
def qm(a,b):                   # product for q0+i q.s : (a0b0-a.b, a0 b+b0 a - a x b)
    return [a[0]*b[0]-a[1]*b[1]-a[2]*b[2]-a[3]*b[3]]+[a[0]*b[i]+b[0]*a[i]-(a[j]*b[k]-a[k]*b[j]) for i,j,k in((1,2,3),(2,3,1),(3,1,2))]
cj=lambda a:[a[0],-a[1],-a[2],-a[3]]
mx=arb(0)
for x in range(16):
    for m in range(4):
        for n in range(m):
            c=qm(qm(q[x][m],q[up(x,m)][n]),qm(cj(q[up(x,n)][m]),cj(q[x][n])))[0];mx=mx.max((2-2*c)).max(2-2*(4*c*c*c-3*c))
defect=mx.sqrt()
def rho(a):                    # Sym^3 on monomials x^(3-k) y^k with orthonormal weights
    A,B=acb(a[0],a[3]),acb(a[2],a[1]);C,E=-acb(a[2],-a[1]),acb(a[0],-a[3])      # U=[[A,B],[C,E]]
    bi=[1,3,3,1];M=[[acb(0)]*4 for _ in range(4)]
    for k in range(4):          # image of x^(3-k) y^k : (A x+C y)^(3-k) (B x+E y)^k
        p=[acb(1)]
        for f in [(A,C)]*(3-k)+[(B,E)]*k:p=[(p[i]*f[0] if i<len(p) else acb(0))+(p[i-1]*f[1] if i else acb(0)) for i in range(len(p)+1)]
        for l in range(4):M[l][k]=p[l]*(arb(bi[k])/arb(bi[l])).sqrt()
    return M
i_=acb(0,1);s=[[[0,1],[1,0]],[[0,-i_],[i_,0]],[[1,0],[0,-1]]];kr=lambda a,b:[[a[i//2][j//2]*b[i%2][j%2] for j in range(4)] for i in range(4)]
g=[acb_mat(kr(s[0],[[1,0],[0,1]]))]+[acb_mat(kr(s[1],t)) for t in s];g5=g[0]*g[1]*g[2]*g[3];one=acb_mat(4,4,[int(i==j) for i in range(4) for j in range(4)])
H=acb_mat(256,256)
for x in range(16):
    for a in range(4):
        for b in range(4):
            for c in range(4):H[16*x+4*a+c,16*x+4*b+c]+=3*g5[a,b]
    for m in range(4):
        y=up(x,m);R=rho(q[x][m]);P=g5*(one-g[m])
        for a in range(4):
            for b in range(4):
                for c in range(4):
                    for d in range(4):
                        v=P[a,b]*R[c][d]/2;H[16*x+4*a+c,16*y+4*b+d]-=v;H[16*y+4*b+d,16*x+4*a+c]-=v.conjugate()
Hf=np.array([[complex(H[i,j].mid()) for j in range(256)] for i in range(256)]);w,V=np.linalg.eigh((Hf+Hf.conj().T)/2)
Vm=acb_mat(256,256,[acb(float(v.real),float(v.imag)) for v in V.ravel()]);Vh=acb_mat(256,256,[acb(float(v.real),-float(v.imag)) for v in V.T.ravel()])
G=Vh*Vm;T=Vh*(H*Vm);fr=arb(0);ft=arb(0)
for i in range(256):
    for j in range(256):
        e=G[i,j]-(1 if i==j else 0);fr+=e.real*e.real+e.imag*e.imag
        if i!=j:ft+=T[i,j].real*T[i,j].real+T[i,j].imag*T[i,j].imag
print("raw",fr.str(5),ft.str(5),"H antiherm",abs(Hf-Hf.conj().T).max(),"low eig",sorted(abs(w))[:3],flush=True)
fr,ft=fr.sqrt(),ft.sqrt();dg=[T[i,i].real for i in range(256)];assert fr<arb(1)/2 and all(d>ft or d<-ft for d in dg)
neg=sum(bool(d<0) for d in dg);gap=min(float((abs(d)-ft).lower()) for d in dg);gap=(arb(gap)/(1+fr)).lower()      # Ostrowski: |lambda(H)|>=|lambda(T)|/(1+|G-1|)
print("defect",defect.str(20),"negative",neg,"of 256 -> index parity","odd" if (neg-128)%2 else "even","gap >",gap.str(12),"|V'V-1|_F",fr.str(3),"offdiag",ft.str(3))
assert gap>arb(sys.argv[2]);assert (neg-128)%2;print("CERTIFIED: odd index and gap >",sys.argv[2])
