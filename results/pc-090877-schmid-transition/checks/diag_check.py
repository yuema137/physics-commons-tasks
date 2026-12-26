# (6.1) with its diagonal term, and the K-error telescoped over ALL levels
import numpy as np
pi=np.pi; rng=np.random.default_rng(3)
def Lam(x): return -np.log(abs(2*np.sin(pi*x)))
def setup(s,n,Np):
    x=np.arange(Np)/Np; th=2*pi*x; f=x+s*np.cos(n*th)/(2*pi); a=np.log(1-s*n*np.sin(n*th))
    X=x[:,None]-x[None,:]; F=f[:,None]-f[None,:]; np.fill_diagonal(X,.5); np.fill_diagonal(F,.5)
    L=Lam(X); LF=Lam(F); K=LF-L+a[:,None]/2+a[None,:]/2
    for M in (L,LF,K): np.fill_diagonal(M,0)
    return a,L,LF,K
q=lambda u,M: np.einsum('i,ij,j',u,M,u)
print("s, defect of (6.1) with diagonal term, defect/s without it")
for s in (1e-1,1e-2,1e-3):
    a,L,LF,K=setup(s,2,64); u=rng.normal(size=64); u-=u.mean()
    lhs=q(u,LF); r=q(u,L+K); print(s,abs(lhs-r-(u*u*a).sum()),abs(lhs-r)/s)
print("K-error over n levels / sum over all levels of |q^(j)|_i|_*^2, worst of random and aligned q; b=4,N=4")
b=4;N=4
def star(Q):  # Q: cells x b, positions (y+.5)/b
    Uu=np.cumsum(Q[:,::-1],1)[:,::-1]; w=np.full(b,1/b); w[0]=.5/b
    return (Uu[:,0]**2+(Uu**2*w).sum(1)).sum()
def kern(M): x=np.arange(M)/M; return np.cos(2*pi*x),np.sin(2*pi*x)
for n in (1,2,3,4,5,6):
    M0=N*b**n; idx=np.arange(M0); ok=np.ones(M0,bool); t=idx.copy()
    for j in range(n): ok&=np.isin(t%b,(1,2)); t//=b
    best=0
    for trial in range(400):
        u=np.where(ok,rng.normal(size=M0) if trial%2 else np.sign(np.cos(2*pi*(idx/M0)+trial))*(1+rng.random()*(idx%b)),0.)
        c,s=kern(M0); fine=(u*c).sum()**2-(u*s).sum()**2; den=0; v=u
        for j in range(n): Q=v.reshape(-1,b); den+=star(Q); v=Q.sum(1)
        c,s=kern(N); best=max(best,abs(fine-((v*c).sum()**2-(v*s).sum()**2))/den)
    print(n,round(best,3))
