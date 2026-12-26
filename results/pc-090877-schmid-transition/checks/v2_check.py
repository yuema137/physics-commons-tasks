# checks of formulas new in theorem-full-v2.md
import numpy as np
from itertools import product
pi=np.pi
print("1. T = sum c_n (n-|j|)_+ : max error, c_1, min c_n, least eig T")
for b in (4,8,16,64,256):
    t=np.zeros(b+2); t[0]=1+np.log(b); j=np.arange(1,b+1); t[1:b+1]=np.log(b/j)
    D=t[:-1]-t[1:]; c=D[:-1]-D[1:]            # c_n, n=1..b
    rec=[sum(c[n-1]*max(n-k,0) for n in range(1,b+1)) for k in range(b)]
    y=np.arange(b//2); T=t[abs(y[:,None]-y[None,:])]
    print(b,"%.1e"%abs(np.array(rec)-t[:b]).max(),round(c[0],4),"%.1e"%c.min(),round(np.linalg.eigvalsh(T)[0],4))
print("2. W_N edge times M_*: integer?",all(((2*N-1)*b**n)%4==0 for N in (4,6,8) for b in (4,8,12) for n in (1,2)))
print("3. S - log(w0 t), S=sum_{m<=M}(1-cos m th)/m, over L>=2t: min,max")
v=[]
for w0t in (pi,10,100,1000,1e4):
    for LL in (2,2.1,3,5,17,100,1000):
        M=int(w0t*LL/(2*pi)); m=np.arange(1,M+1); v.append(((1-np.cos(2*pi*m/LL))/m).sum()-np.log(w0t))
print(round(min(v),3),round(max(v),3))
print("4. V(y)+log y+gamma-(pi/2)y over y^2|log y|")
for y in (.3,.1,.03,.01):
    n=2000000; z=(np.arange(n)+.5)/n; p=z/(1-z)          # p in (0,inf)
    V=(p*np.exp(-y*p)/(1+p*p)/(1-z)**2).mean(); print(y,round((V+np.log(y)+np.euler_gamma-pi/2*y)/(y*y*abs(np.log(y))),3))
print("5. integer chain N=4: pinned variance <= raised + site noise (Villain) variance; duality")
def ring(cov,N): k=2*pi*np.arange(N)/N; i=np.arange(N); return np.array([[sum(cov[q]*np.cos(k[q]*(a-b)) for q in range(1,N))/N for b in i] for a in i])
N=4; Cr=-np.log(np.r_[np.exp(-1),N/pi*np.sin(pi*np.arange(1,N)/N)]); Ck=np.fft.fft(Cr).real
R=range(-6,7); qs=np.array([q for q in product(R,repeat=N) if sum(q)==0])
def var(cov,Q,v):
    C=ring(cov,N); W=np.exp(-.5*np.einsum('ai,ij,aj->a',qs,C,qs))*Q**((qs**2).sum(1)); g=np.einsum('ai,ij,j->a',qs,C,v); return v@C@v-(W*g*g).sum()/W.sum()
s=2*np.sin(pi*np.arange(N)/N); s[0]=1
for al in (1.2,1.5,2.5):
    inv=2*pi/al/s; kap=max((inv-2/al*Ck)[1:].max(),0)+1e-9; v=np.array([1.,.5,-.7,-.8])
    a=var(inv,1.,v); bb=var(2/al*Ck,np.exp(-kap/2),v)+0; print(al,round(kap,3),round(a,5),"<=",round(bb+kap*(v*v).sum(),5))
