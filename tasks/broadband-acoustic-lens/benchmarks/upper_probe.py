"""Numerical continuum-domain L2 upper-bound probe, not a certified bound."""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
import numpy as np,json,time,hashlib
from pathlib import Path
from numpy.polynomial.legendre import leggauss
from scipy.optimize import minimize
from explore import finite_receiver,R,d,c,eps

def run():
 start=time.monotonic();t,w=leggauss(90);t=(t+1)/2;w=w/2
 theta=2*np.pi*(np.arange(192)+.5)/192
 u=np.stack([(np.sqrt(t)[:,None]*np.cos(theta)[None,:]).ravel(),(np.sqrt(t)[:,None]*np.sin(theta)[None,:]).ravel()],axis=1)
 weights=np.repeat(w*np.pi/192,192)
 freqs=np.array([360000.,380000.,400000.,420000.,440000.])
 positions=np.array([(sx*.0045/R,sy*.0005/R) for sx in (-1,1) for sy in(-1,1)])
 F=[]
 for f in freqs:
  z=2*np.pi*f*R*R/(c*d);D=abs(np.sinc(z*eps**2/(8*np.pi)))
  base=z/(np.pi*D)*np.exp(1j*z*t.repeat(192))*finite_receiver(z,np.sqrt(t.repeat(192)),28)
  for s in positions:F.append(base*np.exp(-1j*z*(u*s).sum(1)))
 F=np.array(F);g=np.r_[F.real,F.imag];mean=np.sum(g*weights[None,:],axis=1)
 C=np.einsum('ik,jk,k->ij',g,g,weights,optimize=False)-np.outer(mean,mean)/np.pi
 mu=1/np.pi;r2=1-mu
 def upper(w):
  ww=np.repeat(w/4,4);v=np.sqrt(np.r_[ww,ww]);M=C*v[:,None]*v[None,:];b=mu*mean*v
  lam=np.linalg.eigvalsh(M)[-1]
  # Cross-term Cauchy, with the known constant projection removed.
  return float(np.sum(b*b)+r2*lam+2*np.sqrt(max(0,r2*np.einsum("i,ij,j->",b,M,b,optimize=False))))
 opt=minimize(upper,np.ones(5)/5,bounds=[(0,1)]*5,constraints=[{'type':'eq','fun':lambda w:w.sum()-1}],method='SLSQP',options={'maxiter':80,'ftol':1e-10})
 result={'status':'uncertified_numerical_upper_probe','quadrature':[90,192,28],'frequency_support_Hz':freqs.tolist(),'source_support_mm':(positions*R*1000).tolist(),'weights':opt.x.tolist(),'weighted_L2_upper_probe':upper(opt.x),'optimization_success':bool(opt.success),'elapsed_seconds':time.monotonic()-start,'explainer':'For real 0/1 aperture with area1 in disk area pi, b=1_A-1/pi has mean zero and L2 norm squared 1-1/pi. Weighted finite-scenario receive energy bounds the full maximin from above. Largest eigenvalue of the centered field covariance and a Cauchy cross term give the stated analytic upper formula. Quadrature/eigenvalues not enclosed here; hence numeric diagnostic, not a certified optimum bound.','source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 Path(__file__).with_name('upper-probe.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
