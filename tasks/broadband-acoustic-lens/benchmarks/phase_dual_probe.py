"""Generalize the reviewer's phase/bathtub idea to two off-axis scenarios.
Only a numerical pixel-model upper probe; cell quadrature is not enclosed.
"""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np,json,time,hashlib
from pathlib import Path
from numpy.polynomial.legendre import leggauss
from explore import cells,finite_receiver,R,d,c,eps
ROOT=Path(__file__).resolve().parent

def full_field(f,s,p,h):
 z=2*np.pi*f*R*R/(c*d);D=abs(np.sinc(z*eps**2/(8*np.pi)))
 q,w=leggauss(3);out=np.zeros(len(p),complex)
 for i in range(3):
  for j in range(3):
   x=p[:,0]+q[i]*h/2;y=p[:,1]+q[j]*h/2;r=np.hypot(x,y)
   out+=h*h*w[i]*w[j]/4*z/(np.pi*D)*finite_receiver(z,r)*np.exp(1j*z*(r*r-s[0]*x-s[1]*y))
 return out

def run():
 start=time.monotonic();p,h,m=cells(128);p=np.concatenate([p*np.array([sx,sy]) for sx in(-1,1) for sy in(-1,1)]);M=4*m
 cases=[(360000.,(.15,1/60)),(440000.,(-.15,-1/60))]
 F=[full_field(f,s,p,h) for f,s in cases];nphase=128
 angles=2*np.pi*np.arange(nphase)/nphase;rot=[np.exp(-1j*angles[:,None])*v[None,:] for v in F]
 best=(-np.inf,None);weights=np.linspace(0,1,9)
 for i in range(nphase):
  for j in range(nphase):
   # min over tested multipliers is still an upper relaxation at this phase.
   ub=np.inf
   for lam in weights:
    value=(lam*rot[0][i]+(1-lam)*rot[1][j]).real
    top=np.partition(value,-M)[-M:].sum()
    ub=min(ub,top)
   if ub>best[0]:best=(float(ub),(i,j))
 C=max((2*np.pi*f*R*R/(c*d))/np.pi/abs(np.sinc((2*np.pi*f*R*R/(c*d))*eps**2/(8*np.pi))) for f,s in cases)
 phase_error=2*np.sin(np.pi/(2*nphase))*C
 # For each unknown pair of phases choose nearest grid pair. The support
 # differs by at most phase_error because the mask area is exactly one.
 result={'status':'numeric_pixel_phase_dual_upper_probe','two_scenarios':cases,'phase_grid_per_axis':nphase,'multiplier_grid':weights.tolist(),'grid_phase_amplitude_upper':best[0],'phase_cover_amplitude_error':float(phase_error),'pixel_gain_upper_probe':float((best[0]+phase_error)**2),'elapsed_seconds':time.monotonic()-start,'scope':'All binary selections on this finite square grid, WITHOUT reflection symmetry. Not a certified upper for all continuum apertures: spatial quadrature and out-of-grid geometry are not enclosed.','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (ROOT/'phase-dual-probe.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
