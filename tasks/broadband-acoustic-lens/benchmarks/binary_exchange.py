"""Fixed-area direct binary exchange baseline, adapted from binary-search holography.
Each accepted move exchanges one open and one closed reflection group. This is
not a new physical law or a global optimizer. Bounded to 100 exchanges/seed.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import numpy as np,json,time,hashlib
from explore import cells,kernel,SCAN_X,SCAN_Y,R
ROOT=Path(__file__).resolve().parent

def run():
 start=time.monotonic();p,h,m=cells(128);sources=np.array([(x,y) for x in np.linspace(0,SCAN_X,9) for y in np.linspace(0,SCAN_Y,3)])
 K=np.concatenate([kernel(f,sources,p,h,3) for f in np.linspace(360000,440000,7)])
 seeds=['multifocus_hologram_rank','cylindrical_elliptic_rank','sequential_phase_lp_from_cylindrical_strip_rank'];results=[];masks=[]
 for name in seeds:
  a=np.load(ROOT/('128-'+name+'.npz'))['mask'].copy();S=np.sum(K*a[None,:],axis=1);trace=[]
  for it in range(100):
   gains=np.abs(S)**2;current=float(gains.min());active=int(gains.argmin());gradient=2*np.real(S[active].conjugate()*K[active])
   opened=np.flatnonzero(a);closed=np.flatnonzero(1-a)
   oi=opened[np.argsort(gradient[opened])[:24]];ci=closed[np.argsort(gradient[closed])[-24:]]
   delta=(K[:,ci][:,:,None]-K[:,oi][:,None,:]).reshape(len(K),-1)
   vals=np.min(np.abs(S[:,None]+delta)**2,axis=0);best=int(vals.argmax());v=float(vals[best])
   if v<=current+1e-9:break
   ic,io=divmod(best,len(oi));a[ci[ic]]=1;a[oi[io]]=0;S+=delta[:,best]
   trace.append(v)
  masks.append(a);results.append({'seed':name,'accepted_exchanges':len(trace),'training_min_gain':float((np.abs(S)**2).min()),'trace':trace})
 grid=np.array([(x,y) for x in np.linspace(0,SCAN_X,41) for y in np.linspace(0,SCAN_Y,7)])
 minima=[float('inf')]*len(masks)
 for f in np.linspace(360000,440000,33):
  C=kernel(f,grid,p,h,5)
  for j,a in enumerate(masks):minima[j]=min(minima[j],float((np.abs(np.sum(C*a[None,:],axis=1))**2).min()))
 for j,a in enumerate(masks):
  results[j]['validation_sampled_min_gain']=minima[j];np.savez_compressed(ROOT/('exchange-'+str(j)+'.npz'),centres=p,mask=a,h=h)
 result={'status':'numerical_binary_exchange_only','max_exchanges_per_seed':100,'swaps_probed_per_iteration':576,'results':results,'elapsed_seconds':time.monotonic()-start,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'continuous_domain_certified':False,'global_optimality_verified':False}
 (ROOT/'binary-exchange.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
