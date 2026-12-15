"""Arb ball-arithmetic prototype for a continuous (f,sx,sy) control.

Only the fixed rational-square control format is supported here. This is not
the promised general-polygon submission verifier. Analytic Gauss and Taylor
remainders cover the full continuous frequency/source rectangle.
"""
import os
for k in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import argparse,json,time,math,hashlib
from fractions import Fraction
import numpy as np
from flint import arb,acb,acb_mat,ctx
ctx.prec=90
I=acb(0,1);PI=arb.pi(); EPS=arb(1)/12;ZMAX=arb(60);ZMIN=arb(40);RQ=arb(3)/4;GAUGE=arb(3)/5
NJ=22;NM=16

def A(x):
 if isinstance(x,Fraction):return arb(x.numerator)/x.denominator
 return arb(x)

def coeff_bound(m,poly):
 # m! [t^m] poly(t) exp(140t+60t^2).
 v=arb(0)
 for l,p in enumerate(poly):
  for k in range((m-l)//2+1):v+=A(p)*arb(140)**(m-l-2*k)*arb(60)**k/(math.factorial(m-l-2*k)*math.factorial(k))
 return math.factorial(m)*v

def quadrature_errors(h,n=3):
 m=2*n;g=h**m*math.factorial(n)**4/((m+1)*math.factorial(m)**3)
 ev=2*g*coeff_bound(m,[1])
 # Separate coordinate Gauss errors for q_z*exp(iq) and u_j*exp(iq).
 ez=2*g*coeff_bound(m,[Fraction(3,4),Fraction(7,3),1])
 es=2*g*ZMAX*coeff_bound(m,[1,1])
 return ev,ez,es

def tail_bounds():
 alpha=ZMAX*EPS**2/2;B=ZMAX**2*EPS**2/4
 jt=B**(NJ+1)/math.factorial(NJ+1)**2;r=B/(NJ+2)**2
 EJ=jt/(1-r);JW=jt*((NJ+1)/(1-r)+r/(1-r)**2)
 mt=alpha**(NM+1)/math.factorial(NM+1);r=alpha/(NM+2)
 EM=mt/(1-r);MW=mt*((NM+1)/(1-r)+r/(1-r)**2)
 JS=sum((B**j/math.factorial(j)**2 for j in range(NJ+1)),arb(0))+EJ
 JWS=sum((j*B**j/math.factorial(j)**2 for j in range(NJ+1)),arb(0))+JW
 MS=sum((alpha**m/math.factorial(m) for m in range(NM+1)),arb(0))+EM
 MWS=sum((m*alpha**m/math.factorial(m) for m in range(NM+1)),arb(0))+MW
 return EJ*MS+JS*EM,(2*JW*MS+EJ*MWS+2*JWS*EM+JS*MW)/ZMIN

def hz_coeff(z):
 co=[];dz=[]
 for j in range(NJ+1):
  pref=(-z*z*EPS**2/4)**j/math.factorial(j)**2
  c=acb(0);dc=acb(0)
  for m in range(NM+1):
   term=pref*(I*z*EPS**2/2)**m/(math.factorial(m)*(j+m+1))
   c+=term;dc+=term*(2*j+m)/z
  co.append(c);dz.append(dc)
 return co,dz

def poly(c,x):
 v=c[-1]
 for a in c[-2::-1]:v=v*x+a
 return v

def outlo(x):return math.nextafter(float(x.lower()),-math.inf)
def outhi(x):return math.nextafter(float(x.upper()),math.inf)

def run(path,nf,nx,ny,budget):
 start=time.monotonic();data=np.load(path);p=data['centres'];mask=data['mask'];hf=Fraction(float(data['h'])).limit_denominator(4096);h=A(hf)
 # Input uses exact regular square grid, not floating coordinates as geometry.
 centres=[(Fraction(float(x)).limit_denominator(8192),Fraction(float(y)).limit_denominator(8192)) for x,y in p]
 chosen=[xy for xy,on in zip(centres,mask) if on==1]
 if any(on not in(0,1) for on in mask):raise ValueError('nonbinary')
 if 4*hf*hf*len(chosen)!=1:raise ValueError('area')
 if any((x+hf/2)**2+(y+hf/2)**2>1 for x,y in chosen):raise ValueError('support')
 if len(set(chosen))!=len(chosen):raise ValueError('duplicate')
 nside=int(round(1/float(hf)));base=[(Fraction(2*i+1,2)*hf) for i in range(nside)]
 base=[x for x in base if x<1]
 ng=3;gauss=[arb.legendre_p_root(ng,k,weight=True) for k in range(ng)]
 coords=[A(x)+h*t/2 for x in base for t,w in gauss];weights=[w/2 for x in base for t,w in gauss]
 lookup={x:i for i,x in enumerate(base)};selection=set((lookup[x],lookup[y]) for x,y in chosen)
 L=len(coords);E0,EZ,ES=quadrature_errors(h,ng);EH,EDH=tail_bounds()
 E0+=EH;EZ+=EDH+2*EH;ES+=ZMAX*EH
 sz=[(Fraction(2*i+1,2*nx)*Fraction(3,20)) for i in range(nx)]
 sy=[(Fraction(2*i+1,2*ny)*Fraction(1,60)) for i in range(ny)]
 hx=A(Fraction(3,40*nx));hy=A(Fraction(1,120*ny))
 zlo=2*PI*360000*A(Fraction(3,100))**2/(345*A(Fraction(133,1000)))
 zhi=zlo*A(Fraction(11,9));dz=(zhi-zlo)/(2*nf)
 MZZ=(2*RQ+ZMAX*RQ**2)/PI
 MZS=(2*ZMAX+ZMAX**2*RQ)/PI
 MSS=ZMAX**3/PI
 remainder=MZZ*dz**2/2+MZS*dz*(hx+hy)+MSS*(hx+hy)**2/2
 lower=None;upper=None;worst=None;done=0
 for fi in range(nf):
  if time.monotonic()-start>budget:break
  z=zlo+(2*fi+1)*dz;co,dco=hz_coeff(z)
  V=acb_mat(L,L);B=acb_mat(L,L)
  for ix,iy in selection:
   for gx in range(ng):
    i=ix*ng+gx;x=coords[i]
    for gy in range(ng):
     j=iy*ng+gy;y=coords[j];r2=x*x+y*y
     hz=poly(co,r2);dHz=poly(dco,r2);phase=(I*z*(r2-GAUGE)).exp()
     w=4*h*h*weights[i]*weights[j]
     V[i,j]=w*phase*hz
     B[i,j]=w*phase*(dHz+I*(r2-GAUGE)*hz)
  Cx=acb_mat(nx,L);Sx=acb_mat(nx,L);Cy=acb_mat(L,ny);Sy=acb_mat(L,ny)
  for i,s in enumerate(sz):
   for j,x in enumerate(coords):
    arg=z*A(s)*x;Cx[i,j]=arg.cos();Sx[i,j]=-z*x*arg.sin()
  for i,y in enumerate(coords):
   for j,s in enumerate(sy):
    arg=z*A(s)*y;Cy[i,j]=arg.cos();Sy[i,j]=-z*y*arg.sin()
  CV=Cx*V;values=CV*Cy;dx=(Sx*V)*Cy;dy=CV*Sy;zs=(Cx*B)*Cy
  for i,sx in enumerate(sz):
   for j,syy in enumerate(sy):
    S=values[i,j];S_z=zs[i,j]+A(sx)/z*dx[i,j]+A(syy)/z*dy[i,j]
    H=z*S/PI;Hz=(S+z*S_z)/PI;Hx=z*dx[i,j]/PI;Hy=z*dy[i,j]/PI
    amp_error=(ZMAX/PI*E0+(E0+ZMAX*EZ)/PI*dz+ZMAX/PI*ES*(hx+hy))
    amp=abs(H)-abs(Hz)*dz-abs(Hx)*hx-abs(Hy)*hy-remainder-amp_error
    lo=max(0.0,outlo(amp.lower()**2)) if amp.lower()>0 else 0.0
    point_amp=abs(H)+ZMAX/PI*E0
    Dlo=1-(z*EPS**2/8)**2/6
    up=outhi(point_amp**2/(Dlo**2))
    if lower is None or lo<lower:lower=lo;worst=[fi,i,j]
    if upper is None or up<upper:upper=up
  done+=1
 result={'status':'continuous_control_enclosed' if done==nf else 'resource_incomplete','frequency_slabs_completed':done,'frequency_slabs_requested':nf,'source_cells_per_slab':[nx,ny],'lower_gain':lower if done==nf else None,'upper_gain_at_a_point':upper,'elapsed_seconds':time.monotonic()-start,'worst_cell':worst,'uniform_amplitude_Taylor_remainder':outhi(remainder),'uniform_integral_Gauss_error':outhi(E0),'input_npz_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'geometry':'fourfold reflected union of nonoverlapping rational squares, area1 in unit disk','arith':'python-flint 0.8.0/Arb 90 bits','model':'off-axis Fresnel finite coherent disk receiver; on-axis no-mask reference','source_rectangle_mm':[[-4.5,4.5],[-.5,.5]],'frequency_band_Hz':[360000,440000],'general_polygon_verifier':False,'global_optimality_verified':False}
 target=path.parent/('certificate-'+str(nf)+'-'+str(nx)+'-'+str(ny)+'.json');target.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('aperture',type=Path);p.add_argument('--nf',type=int,default=65);p.add_argument('--nx',type=int,default=81);p.add_argument('--ny',type=int,default=13);p.add_argument('--budget',type=float,default=50);a=p.parse_args();run(a.aperture,a.nf,a.nx,a.ny,a.budget)
