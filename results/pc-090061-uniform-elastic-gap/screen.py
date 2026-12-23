"""Numerical screen of clipped-cube-in-cube designs (octant symmetry). Assembly and element formulas adapted from Bo Chen's search.py
(github.com/bochencs/pc90051-elastic-band-gap-certified, pinned fe30426), generalised: free knots, chamfers, arbitrary materials."""
import os
for v in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS"):os.environ[v]="1"
import json,sys,time
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh
def mat(r,e,na,nb):
    f=lambda y,n,d:[2*(y/(2*(1+n)))*n/(1-2*n),y/(2*(1+n)),d]
    A,B=f(F(1),F(na),F(1)),f(F(e),F(nb),F(r));return np.array([[x/y for x,y in zip(M,(A[1],A[1],F(1)))] for M in(A,B)],float)
EPOXY=mat(F(13800,1180),F("387.5559")/F("4.3438"),"0.3679","0.3459")
def grid(core,side,layers,cut,parity=0,cut3=None,knots=None):
    """cut: chamfer of edges (sum of two largest <= 2core-cut); cut3: corner chamfer (sum of three <= 3core-cut3)"""
    if knots is None:
        w=F(side).limit_denominator(1000);knots=[w*s/core for s in range(core)]+[w+(1-w)*s/layers for s in range(layers+1)]
    n=len(knots);co=np.indices((n,)*3).reshape(3,-1).T;cr=np.indices((2,)*3).reshape(3,-1).T;ce=np.indices((n-1,)*3).reshape(3,-1).T;tm=[]
    for c in range(2):
        ev=np.where(cr.sum(1)%2==c)[0];tm.append([ev.tolist()]+[[i,i^1,i^2,i^4] for i in range(8) if i not in ev])
    ix=ce[:,None,None,:]+cr[np.array(tm)[(ce.sum(1)+parity)%2]];tets=(ix@np.array([n*n,n,1])).reshape(-1,4);p=co[tets]
    s=np.sort(p,axis=2);hard=(p.max((1,2))<=core)&(s[:,:,1:].sum(2).max(1)<=2*core-cut)
    if cut3:hard&=p.sum(2).max(1)<=3*core-cut3
    return knots,co,tets,hard.astype(int)
def forms(V,tets,lab,m,cr):
    P=V[tets];ed=P[:,1:]-P[:,:1];vol=abs(np.linalg.det(ed))/6;g=np.linalg.inv(ed).transpose(0,2,1);g=np.concatenate([-g.sum(1,keepdims=True),g],1)
    if cr:
        fa,nd=np.unique(np.sort(tets[:,np.where(~np.eye(4,dtype=bool))[1].reshape(4,3)],axis=2).reshape(-1,3),axis=0,return_inverse=True);nd=nd.reshape(-1,4);cen=V[fa].mean(1);g=-3*g
    else:cen,nd=V,tets
    lam,mu,rho=m[lab].T;sh=min(m[:,1]) if cr else 0;I=np.eye(3)
    K=np.einsum('t,tia,tja,bc->tibjc',mu*vol,g,g,I)+np.einsum('t,tib,tjc->tibjc',(lam+sh)*vol,g,g)+np.einsum('t,tic,tjb->tibjc',(mu-sh)*vol,g,g)
    M=np.einsum('t,ij,bc->tibjc',rho*vol,(9*np.eye(4)-1 if cr else np.eye(4)+1)/20,I)
    d=(3*nd[:,:,None]+np.arange(3)).reshape(-1,12);pt=(np.repeat(d,12,1).ravel(),np.tile(d,(1,12)).ravel());out=[coo_matrix((a.ravel(),pt),shape=(3*len(cen),)*2).tocsc() for a in(K,M)]
    for a in out:a.eliminate_zeros()
    d2=((P[:,:,None]-P[:,None])**2).sum(3).max((1,2));return out[0],out[1],cen,.11*max(rho*d2)/min(m[:,1])
def spec(geo,m,cr):
    knots,co,tets,lab=geo;V=np.array(knots,float)[co]/2;K,M,cen,c2=forms(V,tets,lab,m,cr);vals=[]
    for odd,mu in enumerate((1,3,3,1)):
        anti=(np.arange(3)<odd)^np.eye(3,dtype=bool);keep=~((cen[:,None,:]==0)&anti).any(2)
        if not cr:keep[cen.max(1)==.5]=False
        s=np.flatnonzero(keep);r=eigsh(K[s][:,s],k=3,M=M[s][:,s],sigma=-.01,tol=1e-7,v0=np.random.default_rng(71).normal(size=len(s)),return_eigenvectors=False);vals+=r.tolist()*mu
    s=np.maximum(0,np.sort(vals));return np.sqrt(s/(1+c2*s) if cr else s),c2
def eva(geo,mlo,mhi=None):
    """a = sixth zero-trace frequency at mhi (upper material), b = certified seventh lower bound at mlo"""
    a=spec(geo,mlo if mhi is None else mhi,False)[0][5];b,c2=spec(geo,mlo,True);return a,b[6],c2
if __name__=="__main__":
    lo,hi=mat(10,72,"0.34","0.32"),mat(14,109,"0.39","0.37")
    for ln in open(sys.argv[1]):
        core,side,la,cut=ln.split();t=time.time();G=grid(int(core),side,int(la),int(cut));a,b,c=eva(G,EPOXY);g1=2*(b-a)/(b+a);a2,b2,_=eva(G,lo,hi);q=b2/a2*(10/14)**.5
        print(core,side,la,cut,"epoxy a %.4f b %.4f c2 %.5f gap %.4f | M: a %.4f b %.4f gap %.4f"%(a,b,c,g1,a2,b2,2*(q-1)/(q+1)),"%.0fs"%(time.time()-t),flush=True)
