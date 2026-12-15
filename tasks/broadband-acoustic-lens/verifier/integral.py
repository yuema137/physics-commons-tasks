"""Continuous-domain Arb enclosure for validated rectangle interior covers."""
from pathlib import Path
import sys,time
from math import isfinite
from arb_kernel import arb,acb,acb_mat,A,I,PI,ZMAX,EPS,RQ,GAUGE,hz_coeff,poly,quadrature_errors,tail_bounds,outlo,outhi
from geometry import Q,split_cover,Limit

def enclose(info,nf=65,nx=81,ny=13,budget=600):
 if any(type(n) is not int or n<1 for n in(nf,nx,ny)):raise ValueError('positive parameter cell counts required')
 start=time.monotonic();pieces,h2=split_cover(info)
 if len(pieces)>30000:raise Limit('spatial quadrature piece budget')
 xkeys=sorted(set((a,b,k) for a,b,c,d in pieces for k in range(3)))
 ykeys=sorted(set((c,d,k) for a,b,c,d in pieces for k in range(3)))
 if len(xkeys)*len(ykeys)>400000:raise Limit('Arb matrix entry budget')
 xi={key:i for i,key in enumerate(xkeys)};yi={key:i for i,key in enumerate(ykeys)}
 gauss=[arb.legendre_p_root(3,k,weight=True) for k in range(3)]
 rootB=A(info['area']).sqrt();B=A(info['area'])
 X=[(A(a+b)/2+A(b-a)*gauss[k][0]/2)/rootB for a,b,k in xkeys]
 Y=[(A(a+b)/2+A(b-a)*gauss[k][0]/2)/rootB for a,b,k in ykeys]
 # These are exact finite quadrature sites and raw reference areas.
 entries=[];factor=(2 if info['symmetry_x'] else 1)*(2 if info['symmetry_y'] else 1)
 for a,b,c,d in pieces:
  for gx in range(3):
   i=xi[(a,b,gx)]
   for gy in range(3):
    j=yi[(c,d,gy)];w=factor*A((b-a)*(d-c))/B*gauss[gx][1]*gauss[gy][1]/4
    entries.append((i,j,w,X[i]*X[i]+Y[j]*Y[j]))
 if entries:
  E0,EZ,ES=quadrature_errors(A(h2).sqrt(),3)
 else:E0=EZ=ES=arb(0)
 EH,EDH=tail_bounds();eta=A(info['eta'])
 E0+=EH+eta;EZ+=EDH+2*EH+RQ*eta;ES+=ZMAX*EH+ZMAX*eta
 sx0=Q(0) if info['symmetry_x'] else -Q(3,20);sx1=Q(3,20)
 sy0=Q(0) if info['symmetry_y'] else -Q(1,60);sy1=Q(1,60)
 sx=[sx0+Q(2*i+1,2*nx)*(sx1-sx0) for i in range(nx)]
 sy=[sy0+Q(2*j+1,2*ny)*(sy1-sy0) for j in range(ny)]
 hx=A((sx1-sx0)/(2*nx));hy=A((sy1-sy0)/(2*ny))
 zlo=2*PI*360000*A(Q(3,100))**2/(345*A(Q(133,1000)));zhi=zlo*A(Q(11,9));hz=(zhi-zlo)/(2*nf)
 MZZ=(2*RQ+ZMAX*RQ**2)/PI;MZS=(2*ZMAX+ZMAX**2*RQ)/PI;MSS=ZMAX**3/PI
 rem=MZZ*hz**2/2+MZS*hz*(hx+hy)+MSS*(hx+hy)**2/2
 low=None;up=None;point_witness=None;done=0
 if not entries:
  # Empty cover still yields a valid, usually useless, interval via eta=1.
  return {'status':'continuous_minimum_enclosed','J_lower':0.,'J_upper':outhi((ZMAX/PI)**2/(1-(ZMAX*EPS**2/8)**2/6)**2),'elapsed_seconds':time.monotonic()-start,'frequency_slabs_completed':nf,'source_cells_per_slab':[nx,ny],'cover_error_area_exact':str(info['eta']),'spatial_quadrature_pieces':0,'symmetry_acceleration':[info['symmetry_x'],info['symmetry_y']]}
 for fi in range(nf):
  if time.monotonic()-start>budget:break
  z=zlo+(2*fi+1)*hz;co,dco=hz_coeff(z)
  V=acb_mat(len(X),len(Y));Vz=acb_mat(len(X),len(Y))
  for i,j,w,r2 in entries:
   H=poly(co,r2);DH=poly(dco,r2);E=(I*z*(r2-GAUGE)).exp()
   V[i,j]+=w*E*H;Vz[i,j]+=w*E*(DH+I*(r2-GAUGE)*H)
  Cx=acb_mat(nx,len(X));Dx=acb_mat(nx,len(X));Cy=acb_mat(len(Y),ny);Dy=acb_mat(len(Y),ny)
  for i,s in enumerate(sx):
   for k,x in enumerate(X):
    arg=z*A(s)*x
    if info['symmetry_x']:Cx[i,k]=arg.cos();Dx[i,k]=-z*x*arg.sin()
    else:
     ex=(-I*arg).exp();Cx[i,k]=ex;Dx[i,k]=-I*z*x*ex
  for k,y in enumerate(Y):
   for j,s in enumerate(sy):
    arg=z*A(s)*y
    if info['symmetry_y']:Cy[k,j]=arg.cos();Dy[k,j]=-z*y*arg.sin()
    else:
     ex=(-I*arg).exp();Cy[k,j]=ex;Dy[k,j]=-I*z*y*ex
  CV=Cx*V;vals=CV*Cy;vx=(Dx*V)*Cy;vy=CV*Dy;vz=(Cx*Vz)*Cy
  integral_error=(ZMAX/PI*E0+(E0+ZMAX*EZ)/PI*hz+ZMAX/PI*ES*(hx+hy))
  for i,ssx in enumerate(sx):
   for j,ssy in enumerate(sy):
    S=vals[i,j];Sz=vz[i,j]+A(ssx)/z*vx[i,j]+A(ssy)/z*vy[i,j]
    T=z*S/PI;Tz=(S+z*Sz)/PI;Tx=z*vx[i,j]/PI;Ty=z*vy[i,j]/PI
    amp=abs(T)-abs(Tz)*hz-abs(Tx)*hx-abs(Ty)*hy-rem-integral_error
    lo=max(0.,outlo(amp.lower()**2)) if amp.lower()>0 else 0.
    Dlo=1-(z*EPS**2/8)**2/6
    hi=outhi((abs(T)+ZMAX/PI*E0)**2/Dlo**2)
    if not isfinite(lo) or not isfinite(hi):raise Limit('nonfinite enclosure endpoint')
    low=lo if low is None else min(low,lo)
    if up is None or hi<up:
     point_low=abs(T)-ZMAX/PI*E0
     point_low=max(0.,outlo(point_low.lower()**2)) if point_low.lower()>0 else 0.
     point_witness={'z_interval':[outlo(z),outhi(z)],'source_s_exact':[str(ssx),str(ssy)],'power_bounds':[point_low,hi]}
     up=hi
  done+=1
 return {'status':'continuous_minimum_enclosed' if done==nf else 'resource_limit','J_lower':low if done==nf else None,'J_upper':up,'elapsed_seconds':time.monotonic()-start,'frequency_slabs_completed':done,'frequency_slabs_requested':nf,'source_cells_per_slab':[nx,ny],'cover_error_area_exact':str(info['eta']),'spatial_quadrature_pieces':len(pieces),'matrix_shape':[len(X),len(Y)],'symmetry_acceleration':[info['symmetry_x'],info['symmetry_y']],'point_witness':point_witness,'uniform_parameter_Taylor_remainder':outhi(rem),'uniform_value_integration_error':outhi(E0)}
