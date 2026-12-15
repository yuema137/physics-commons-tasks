"""Bounded, single-thread numerical screening; NOT a continuum certificate.

Equal rational square cells, fourfold-reflection benchmark subset. Quadrature
integrates each cell and the finite coherent circular receiver. LPs use SciPy
HiGHS; phases are alternately fixed. No claim of global optimality.
"""
import os
for key in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):
 os.environ[key]='1'
from pathlib import Path
import json,time,hashlib,sys
import numpy as np
from scipy.special import j0
from scipy.optimize import linprog
from numpy.polynomial.legendre import leggauss
ROOT=Path(__file__).resolve().parent
R=.03; d=.133; c=345.; eps=1/12
SCAN_X=.0045/R; SCAN_Y=.0005/R

def cells(n=128):
 h=2/n
 x,y=np.meshgrid((np.arange(n//2)+.5)*h,(np.arange(n//2)+.5)*h,indexing='ij')
 p=np.stack([x.ravel(),y.ravel()],axis=1)
 p=p[((p[:,0]+h/2)**2+(p[:,1]+h/2)**2<=1)]
 return p,h,int(round(1/(4*h*h)))

def finite_receiver(z,r,n=20):
 t,w=leggauss(n);t=(t+1)/2;w=w/2
 return np.sum(j0(z*eps*r[:,None]*np.sqrt(t)[None,:])*np.exp(1j*z*eps**2*t/2)[None,:]*w[None,:],axis=1)

def kernel(f,sources,p,h,q=2):
 """Group integral over four reflected physical squares, with on-axis P0(f)."""
 z=2*np.pi*f*R*R/(c*d)
 D=np.exp(1j*z*eps**2/8)*np.sinc(z*eps**2/(8*np.pi))
 u,w=leggauss(q);u=u*h/2;w=w/2
 out=np.zeros((len(sources),len(p)),complex)
 for i in range(q):
  for j in range(q):
   x=p[:,0]+u[i];y=p[:,1]+u[j];r=np.hypot(x,y)
   H=finite_receiver(z,r)
   E=np.exp(1j*z*r*r)*H
   out+=(4*h*h*w[i]*w[j]*z/(np.pi*abs(D)))*E[None,:]*np.cos(z*sources[:,0,None]*x[None,:])*np.cos(z*sources[:,1,None]*y[None,:])
 return out

def top(a,m):
 idx=np.argpartition(a,-m)[-m:];v=np.zeros(len(a));v[idx]=1;return v

def score(K,a):
 g=np.abs(np.sum(K*a[None,:],axis=1))**2;return float(g.min())

def run(n=128):
 start=time.monotonic();p,h,m=cells(n)
 freqs=np.linspace(360000,440000,7)
 sources=np.array([(x,y) for x in np.linspace(0,SCAN_X,9) for y in np.linspace(0,SCAN_Y,3)])
 K=np.concatenate([kernel(f,sources,p,h,3) for f in freqs])
 z0=2*np.pi*400000*R*R/(c*d);r2=(p*p).sum(1)
 candidates=[]
 def add(name,a,meta=None):
  candidates.append((name,a.copy(),{'training_sampled_min_gain':score(K,a),**(meta or {})}))
 # Phase scanning of radial rings, with area chosen by rank.
 best=(-1,None,None)
 for ph in np.linspace(0,2*np.pi,48,endpoint=False):
  a=top(np.cos(z0*r2-ph),m);s=score(K,a)
  if s>best[0]:best=(s,a,ph)
 add('optimized_radial_phase_rank',best[1],{'phase':best[2]})
 best=(-1,None,None)
 for gamma in np.linspace(.05,1.8,25):
  for ph in np.linspace(0,2*np.pi,16,endpoint=False):
   a=top(np.cos(z0*(gamma*p[:,0]**2+p[:,1]**2)-ph),m);s=score(K,a)
   if s>best[0]:best=(s,a,(gamma,ph))
 add('cylindrical_elliptic_rank',best[1],{'gamma_phase':best[2]})
 # Sum time-reversed fields at central frequency and distributed source foci.
 inds=[i for i,s in enumerate(sources) if s[1]==0]
 middle=K[len(sources)*3:len(sources)*4]
 best=(-1,None,None)
 for focus_count in (2,3,5,9):
  ids=np.linspace(0,len(inds)-1,focus_count).astype(int)
  field=middle[np.array(inds)[ids]].conj().sum(0)
  for ph in np.linspace(0,2*np.pi,32,endpoint=False):
   a=top(np.real(np.exp(-1j*ph)*field),m);s=score(K,a)
   if s>best[0]:best=(s,a,(focus_count,ph))
 add('multifocus_hologram_rank',best[1],{'count_phase':best[2]})
 # Cylinder-strip limiting case, preserving area and finite circular support.
 best=(-1,None,None)
 for ph in np.linspace(0,2*np.pi,32,endpoint=False):
  a=top(np.cos(z0*p[:,1]**2-ph),m);s=score(K,a)
  if s>best[0]:best=(s,a,ph)
 add('cylindrical_strip_rank',best[1],{'phase':best[2]})
 # Two bounded sequential-phase LP attempts, 10 steps each.
 traces=[]
 order=np.argsort([-x[2]['training_sampled_min_gain'] for x in candidates])[:2]
 for seed in order:
  a=candidates[seed][1].copy();trace=[];best=(-1,None)
  for it in range(10):
   phase=np.angle(np.sum(K*a[None,:],axis=1))
   B=np.real(np.exp(-1j*phase)[:,None]*K)
   C=np.zeros(len(p)+1);C[-1]=-1
   A=np.c_[-B,np.ones(len(K))]
   eq=np.zeros((1,len(p)+1));eq[0,:-1]=1
   lp=linprog(C,A_ub=A,b_ub=np.zeros(len(K)),A_eq=eq,b_eq=[m],bounds=[(0,1)]*len(p)+[(None,None)],method='highs',options={'time_limit':8})
   if not lp.success:
    trace.append({'iteration':it,'status':lp.message});break
   relaxed=lp.x[:-1];binary=top(relaxed,m);s=score(K,binary)
   trace.append({'iteration':it,'relaxed_gain':score(K,relaxed),'binary_gain':s,'fractional_cells':int(((relaxed>1e-8)&(relaxed<1-1e-8)).sum())})
   if s>best[0]:best=(s,binary)
   a=relaxed
  if best[1] is not None:add('sequential_phase_lp_from_'+candidates[seed][0],best[1])
  traces.append({'seed':candidates[seed][0],'iterations':trace})
 # Independent denser continuous-parameter sampling, per-frequency batches.
 dense_sources=np.array([(x,y) for x in np.linspace(0,SCAN_X,41) for y in np.linspace(0,SCAN_Y,7)])
 outputs=[]
 masks=np.stack([a for name,a,meta in candidates],axis=1)
 minima=np.full(len(candidates),np.inf); locations=[None]*len(candidates)
 for f in np.linspace(360000,440000,33):
  k=kernel(f,dense_sources,p,h,5);v=np.abs(np.einsum("ij,jk->ik",k,masks,optimize=False))**2
  for j in range(len(candidates)):
   ij=int(v[:,j].argmin())
   if v[ij,j]<minima[j]:minima[j]=v[ij,j];locations[j]=(float(f),*map(float,dense_sources[ij]*R*1000))
 for j,(name,a,meta) in enumerate(candidates):
  np.savez_compressed(ROOT/(str(n)+'-'+name+'.npz'),centres=p,mask=a,h=h)
  outputs.append({'name':name,**meta,'validation_sampled_min_gain':float(minima[j]),'sampled_min_at_Hz_mm':locations[j],'actual_open_area_dimensionless':float(4*h*h*a.sum()),'quadrature_order':5})
 result={'status':'numerical_screening_only','grid_n':n,'reflection_group_count':len(p),'open_groups':m,'source_rectangle_mm':[[-4.5,4.5],[-.5,.5]],'frequency_band_Hz':[360000,440000],'training_scenarios':len(K),'validation_scenarios':len(dense_sources)*33,'candidates':outputs,'lp_traces':traces,'elapsed_seconds':time.monotonic()-start,'space_frequency_continuum_certified':False,'global_optimality_certified':False,'file_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (ROOT/('screening-'+str(n)+'.json')).write_text(json.dumps(result,indent=2)+'\n')
 print(json.dumps(result,indent=2))
if __name__=='__main__':run(int(sys.argv[1]) if len(sys.argv)>1 else 128)
