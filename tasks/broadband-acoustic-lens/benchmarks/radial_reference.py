"""Stronger annular reference: 512 independent radial-area bins, LP phase search.
Numerical quadrature only; not a radial global optimum certificate.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np,json,time,hashlib,math
from pathlib import Path
from scipy.special import j0
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
from explore import finite_receiver,R,d,c,eps
ROOT=Path(__file__).resolve().parent
N=512;RHO=np.hypot(.0045/R,.0005/R)

def Kf(f,rhos,a,b,q=6):
 z=2*np.pi*f*R*R/(c*d);D=abs(np.sinc(z*eps**2/(8*np.pi)))
 t,w=leggauss(q);ts=(a[:,None]+b[:,None])/2+(b-a)[:,None]*t[None,:]/2
 r=np.sqrt(ts);H=finite_receiver(z,r.ravel()).reshape(r.shape);E=np.exp(1j*z*ts)*H
 return z/D*np.sum((b-a)[None,:,None]/2*w[None,None,:]*E[None,:,:]*j0(z*rhos[:,None,None]*r[None,:,:]),axis=2)

def field(K,a):return np.sum(K*a[None,:],axis=1)
def run():
 start=time.monotonic();a=np.arange(N)/N;b=(np.arange(N)+1)/N
 freqs=np.linspace(360000,440000,9);rhos=np.linspace(0,RHO,31)
 K=np.concatenate([Kf(f,rhos,a,b) for f in freqs]);z0=2*np.pi*400000*R*R/(c*d)
 traces=[];best=(-1,None,None)
 for phase in (0.,1.0471975511965976,3.141592653589793):
  seed=(np.cos(z0*(a+b)/2-phase)>0).astype(float)
  if seed.sum()==0:seed[:N//3]=1
  seed*=N/(np.pi*seed.sum());seed=np.minimum(seed,1)
  seed+=max(0,N/np.pi-seed.sum())*(1-seed)/max(1e-15,(1-seed).sum())
  trace=[]
  for it in range(20):
   angles=np.angle(field(K,seed));B=np.real(np.exp(-1j*angles)[:,None]*K)
   obj=np.zeros(N+1);obj[-1]=-1
   sol=linprog(obj,A_ub=np.c_[-B,np.ones(len(K))],b_ub=np.zeros(len(K)),A_eq=[np.r_[np.ones(N),0]],b_eq=[N/np.pi],bounds=[(0,1)]*N+[(None,None)],method='highs',options={'time_limit':5})
   if not sol.success:trace.append({'failure':sol.message});break
   seed=sol.x[:-1];v=float((np.abs(field(K,seed))**2).min());trace.append(v)
   if v>best[0]:best=(v,seed.copy(),phase)
  traces.append({'phase':phase,'minimum_training_gain':trace})
 # Convert each radial density bin to a real open subannulus with same area.
 ends=a+best[1]/N
 dense_r=np.linspace(0,RHO,161);minimum=np.inf;arg=None;relaxedmin=np.inf
 for f in np.linspace(360000,440000,65):
  kr=Kf(f,dense_r,a,b,q=8);relaxedmin=min(relaxedmin,float((np.abs(field(kr,best[1]))**2).min()))
  kb=Kf(f,dense_r,a,ends,q=8);v=np.abs(kb.sum(1))**2;ix=int(v.argmin())
  if v[ix]<minimum:minimum=float(v[ix]);arg=[float(f),float(dense_r[ix]*R*1000)]
 np.savez_compressed(ROOT/'radial-512.npz',inner_t=a,outer_t=ends,density=best[1])
 result={'status':'numerical_reference_only','radial_bins':N,'training_scenarios':len(K),'validation_scenarios':65*len(dense_r),'best_training_relaxed_gain':best[0],'validation_relaxed_gain':relaxedmin,'validation_actual_subannuli_gain':minimum,'minimum_at_Hz_radial_mm':arg,'actual_area_quadrature':float(np.pi*(ends-a).sum()),'fractional_bins':int(((best[1]>1e-8)&(best[1]<1-1e-8)).sum()),'traces':traces,'elapsed_seconds':time.monotonic()-start,'global_radial_optimality_verified':False,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (ROOT/'radial-reference.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
