"""Numerical cross-check against scalar Rayleigh-Sommerfeld propagation.
This is an ideal-screen scalar-model comparison, not an experiment or a full
elastic screen-scattering computation. It is not used by the Fresnel verifier.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import numpy as np,json,time,hashlib
from numpy.polynomial.legendre import leggauss
from explore import R,d,c,eps,finite_receiver

def run():
 start=time.monotonic();root=Path(__file__).resolve().parent
 dat=np.load(root/'128-sequential_phase_lp_from_cylindrical_strip_rank.npz');p=dat['centres'][dat['mask']==1];h=float(dat['h'])
 p=np.concatenate([p*np.array([sx,sy]) for sx in(-1,1) for sy in(-1,1)])
 q,w=leggauss(3);u=np.concatenate([p+np.array([qx,qy])*h/2 for qx in q for qy in q]);W=np.concatenate([np.full(len(p),h*h*wx*wy/4) for wx in w for wy in w])
 # receiver polar quadrature (radial squared coordinate t).
 t,tw=leggauss(20);t=(t+1)/2;tw=tw/2;theta=2*np.pi*(np.arange(64)+.5)/64
 v=np.stack([(np.sqrt(t)[:,None]*np.cos(theta)[None,:]).ravel(),(np.sqrt(t)[:,None]*np.sin(theta)[None,:]).ravel()],axis=1)*R*eps
 VW=np.repeat(tw/64,64);x=u*R
 rows=[]
 for f in (360000.,400000.,440000.):
  k=2*np.pi*f/c;z=k*R*R/d
  H=np.zeros(len(x),complex)
  for begin in range(0,len(x),128):
   xx=x[begin:begin+128];rr=np.sqrt(d*d+((xx[:,None,:]-v[None,:,:])**2).sum(2))
   H[begin:begin+128]=np.sum((d/rr)**2*(1+1j/(k*rr))*np.exp(1j*k*(rr-d))*VW[None,:],axis=1)
  gap=np.sqrt((2*d)**2+(R*eps)**2)-2*d;Dexact=4*d/(1j*k*(R*eps)**2)*np.expm1(1j*k*gap)
  Hf=finite_receiver(z,np.linalg.norm(u,axis=1));Df=abs(np.sinc(z*eps**2/(8*np.pi)))
  for sx in (0.,.00225,.0045):
   for sy in (0.,.0005):
    s=np.array([sx,sy]);rs=np.sqrt(d*d+((x-s)**2).sum(1))
    E=np.sum(W*(d/rs)*np.exp(1j*k*(rs-d))*H)
    F=np.sum(W*np.exp(1j*z*((u*u).sum(1)-(u*s[None,:]/R).sum(1)))*Hf)
    ge=(z/np.pi)**2*abs(E/Dexact)**2;gf=(z/np.pi)**2*abs(F/Df)**2
    rows.append({'f_Hz':f,'source_mm':[sx*1000,sy*1000],'fresnel_gain':float(gf),'scalar_RS_gain':float(ge),'relative_gain_change':float(ge/gf-1)})
 result={'status':'numerical_model_crosscheck_only','receiver_quadrature':[20,64],'aperture_gauss_order':3,'rows':rows,'max_absolute_relative_gain_change':max(abs(x['relative_gain_change']) for x in rows),'elapsed_seconds':time.monotonic()-start,'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
 (root/'paraxial-crosscheck.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':run()
