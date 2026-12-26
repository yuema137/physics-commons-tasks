# exact charge sums on Z/N, Villain sites Q^{m^2}, covariance 2d Cs
import numpy as np, itertools
rng=np.random.default_rng(1)
N=5;M=3
q=np.array([c for c in itertools.product(range(-M,M+1),repeat=N)]);tot=q.sum(1)
r=(np.arange(N)[:,None]-np.arange(N))%N
Cs=np.where(r==0,1.,-np.log(N/np.pi*np.sin(np.pi*np.where(r==0,1,r)/N)))
def E(C,Q,v,f=None):           # <e^{iv.X}>, v of integer total charge
    c=round(v.sum()); a=q[tot==-c]; b=q[tot==0]
    w=lambda s,u: np.log(Q)*(s**2).sum(1)-.5*np.einsum('ij,jk,ik->i',s+u,C,s+u)
    return np.exp(w(a,v)).sum()/np.exp(w(b,0*v)).sum()
bad=0;worst=9
for t in range(300):
    d=rng.uniform(.5,1);Q=rng.uniform(.03,.5);C=2*d*Cs
    g=rng.normal(size=N)*rng.uniform(.2,3)
    b=q[tot==0];w=np.exp(np.log(Q)*(b**2).sum(1)-.5*np.einsum('ij,jk,ik->i',b,C,b));w/=w.sum()
    y=np.einsum('ij,j->i',b,g); m=(w*np.cos(y)).sum()-np.exp(-.5*(w*y*y).sum()); assert np.isfinite(m); worst=min(worst,m); bad+=m<-1e-12
print("sub-Gaussian bound violations",bad,"min margin",worst)
bad=0
for t in range(300):   # charged tests: monotone in Q and under C -> C + psd, and positive
    d=rng.uniform(.5,1);Q=rng.uniform(.03,.4);C=2*d*Cs
    v=rng.normal(size=N)*.7;v+=(1-v.sum())/N
    B=rng.normal(size=(N,N))*.3;e0=E(C,Q,v)
    assert np.isfinite(e0); bad+=(e0<=0)+(E(C,min(.5,Q*1.3),v)<e0-1e-9)+(E(C+np.einsum('ij,kj->ik',B,B),Q,v)>e0+1e-9)
print("charged Ginibre violations",bad)
