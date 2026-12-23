"""Minimise the maximal represented plaquette defect of SU(2) fields on 2^4 with odd overlap index in the j=3/2 rep and kernel gap >= g0.
SLP: maximise s, s <= Re tr U_p/2 for all plaquettes, sign pattern of H fixed (odd number of negative eigenvalues), |eigenvalues| >= g0.  slp.py seed seconds g0"""
import numpy as np,sys,time,itertools
from scipy.optimize import linprog
from scipy.linalg import eigh,expm
sites=list(itertools.product(range(2),repeat=4));ix={s:i for i,s in enumerate(sites)};up=np.array([[ix[tuple((s[k]+(k==m))%2 for k in range(4))] for m in range(4)] for s in sites])
sg=np.array([[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]]);I2=np.eye(2)
gam=[np.kron(sg[0],I2)]+[np.kron(sg[1],s) for s in sg];g5=gam[0]@gam[1]@gam[2]@gam[3];assert np.allclose(g5@g5,np.eye(4)) and np.allclose(g5,g5.conj().T)
m=np.array([1.5,.5,-.5,-1.5]);Jp=np.diag(np.sqrt(3.75-m[1:]*(m[1:]+1)),1);J=np.array([(Jp+Jp.T)/2,(Jp-Jp.T)/2j,np.diag(m)])
P=[g5@(np.eye(4)-g) for g in gam]
def e2(a):t=np.linalg.norm(a);return np.eye(2)*np.cos(t/2)+1j*np.sinc(t/2/np.pi)/2*np.einsum("a,aij->ij",a,sg)
def e4(a):w,v=np.linalg.eigh(np.einsum("a,aij->ij",a,J));return (v*np.exp(1j*w))@v.conj().T
def H(R):
    h=np.zeros((16,4,4,16,4,4),complex)
    for x in range(16):
        h[x,:,:,x,:,:]+=3*np.einsum("ab,ij->aibj",g5,np.eye(4))
        for mu in range(4):
            y=up[x,mu];b=-.5*np.einsum("ab,ij->aibj",P[mu],R[x,mu]);h[x,:,:,y,:,:]+=b;h[y,:,:,x,:,:]+=np.einsum("aibj->bjai",b).conj()
    return h.reshape(256,256)
def eigs(R,lo=112,hi=143):return eigh(H(R),subset_by_index=[lo,hi])
def dlam(R,v):
    v=v.reshape(16,4,4,-1);G=np.empty((v.shape[-1],16,4,3))
    for x in range(16):
        for mu in range(4):
            r=np.einsum("ij,bjk->bik",R[x,mu],v[up[x,mu]]);r=np.einsum("ab,bik->aik",P[mu],r)
            for a in range(3):G[:,x,mu,a]=-np.real(np.einsum("aik,ij,ajk->k",v[x].conj(),1j*J[a],r))
    return G.reshape(v.shape[-1],-1)
PL=[(x,a,b) for x in range(16) for a in range(4) for b in range(a)]
def plaq(U,grad=True):
    c=np.empty(len(PL));G=np.zeros((len(PL),16,4,3))
    for n,(x,a,b) in enumerate(PL):
        A,B,C,D=U[x,a],U[up[x,a],b],U[up[x,b],a].conj().T,U[x,b].conj().T;c[n]=np.trace(A@B@C@D).real/2
        if grad:
            T=1j*sg/2;Q=A@B@C@D
            for k in range(3):
                G[n,x,a,k]+=np.trace(T[k]@Q).real/2;G[n,up[x,a],b,k]+=np.trace(A@T[k]@B@C@D).real/2
                G[n,up[x,b],a,k]-=np.trace(A@B@C@T[k]@D).real/2;G[n,x,b,k]-=np.trace(Q@T[k]).real/2
    return c,G.reshape(len(PL),-1)
def defect(c):th=np.arccos(np.clip(c.min(),-1,1));return max(2*np.sin(min(1.5*th,np.pi/2)),2*np.sin(th/2)) if th<np.pi/3 else 2.
def move(U,R,s):
    U2,R2=U.copy(),R.copy();s=s.reshape(16,4,3)
    for x in range(16):
        for mu in range(4):U2[x,mu]=e2(s[x,mu])@U[x,mu];R2[x,mu]=e4(s[x,mu])@R[x,mu]
    return U2,R2
def run(rng,g0,tend,amp,U=None,R=None,verbose=False):
    if U is None:
        U,R=move(np.broadcast_to(np.eye(2,dtype=complex),(16,4,2,2)).copy(),np.broadcast_to(np.eye(4,dtype=complex),(16,4,4,4)).copy(),rng.normal(size=192)*amp)
    w,v=eigs(R);k=112+(w<0).sum()
    if k%2==0:
        # demand the smallest eigenvalue to change sign
        k=k-1 if -w[w<0].max(initial=-9)<w[w>0].min(initial=9) else k+1
    n=k-112;tr=.15;c,Gp=plaq(U);s=c.min();viol=lambda w:max(0,w[n-1]+g0,g0-w[n]);f=s-20*viol(w);it=0
    while time.time()<tend and tr>1e-6 and it<3000:
        Gl=dlam(R,v);it+=1;neg=np.arange(32)<n
        A=[np.c_[-Gp,np.ones(len(c)),np.zeros(len(c))],np.c_[np.where(neg[:,None],Gl,-Gl),np.zeros(32),-np.ones(32)]];b=np.r_[c,np.where(neg,-g0-w,w-g0)]
        r=linprog(np.r_[np.zeros(192),-1,20],A_ub=np.vstack(A),b_ub=b,bounds=[(-tr,tr)]*192+[(-1,1),(0,None)],method="highs")
        if r.status!=0:break
        pred=-r.fun-f
        if pred<1e-9:break
        while True:
            U2,R2=move(U,R,r.x[:192]);w2,v2=eigs(R2);c2=plaq(U2,False)[0];f2=c2.min()-20*viol(w2)
            if f2>f+.05*pred:break
            r.x[:192]*=.35;tr*=.35;pred*=.35
            if tr<1e-6:return U,R,c.min(),viol(w),k,it,w
        rat=(f2-f)/pred;U,R,w,v=U2,R2,w2,v2;c,Gp=plaq(U);f=f2
        if rat>.7:tr=min(tr*1.8,.5)
        if rat<.3:tr*=.5
        if verbose and it%10==0:print(it,"defect %.6f viol %.2e tr %.1e"%(defect(c),viol(w),tr),flush=True)
    return U,R,c.min(),viol(w),k,it,w
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1]));t0=time.time();T=float(sys.argv[2]);g0=float(sys.argv[3]);best=2;n=0
    while time.time()-t0<T:
        amp=rng.choice([.3,.45,.6,.8,1]);U,R,c,vi,k,it,w=run(rng,g0,t0+T,amp);n+=1;d=defect(np.array([c]))
        print(n,"amp",amp,"neg",k,"it",it,"defect %.6f viol %.1e t %.0f"%(d,vi,time.time()-t0),flush=True)
        if vi<1e-7 and d<best:best=d;np.savez("PC-90019/best_%s_%s.npz"%(sys.argv[1],sys.argv[3]),U=U,R=R,k=k)
    print("best",best)
