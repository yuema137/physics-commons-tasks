"""Arb power enclosure at one explicit point; its upper bounds candidate min J."""
from pathlib import Path
from fractions import Fraction
import json,time,hashlib,math
import numpy as np
from flint import arb,acb
from certify_pixel_control import A,PI,EPS,I,GAUGE,hz_coeff,poly,quadrature_errors,tail_bounds,outlo,outhi

def run(path):
 start=time.monotonic();dat=np.load(path);h0=Fraction(float(dat['h'])).limit_denominator(4096);h=A(h0)
 chosen=[(Fraction(float(x)).limit_denominator(8192),Fraction(float(y)).limit_denominator(8192)) for (x,y),on in zip(dat['centres'],dat['mask']) if on==1]
 if h0<=0:raise ValueError('nonpositive cell side')
 if not all(on in (0,1) for on in dat['mask']):raise ValueError('nonbinary mask')
 if 4*h0*h0*len(chosen)!=1 or len(set(chosen))!=len(chosen):raise ValueError('area/duplicate')
 if not all((x/h0-Fraction(1,2)).denominator==1 and x>=h0/2 and (y/h0-Fraction(1,2)).denominator==1 and y>=h0/2 for x,y in chosen):raise ValueError('positive grid')
 if not all((x+h0/2)**2+(y+h0/2)**2<=1 for x,y in chosen):raise ValueError('support')
 # Explicit witness from the independent 192-grid validation; no optimization here.
 f=360000;sx=A(Fraction(27,400));sy=A(Fraction(1,60))
 z=2*PI*f*A(Fraction(3,100))**2/(345*A(Fraction(133,1000)))
 co,_=hz_coeff(z);ng=5;gauss=[arb.legendre_p_root(ng,k,weight=True) for k in range(ng)]
 S=acb(0)
 for xx,yy in chosen:
  for tx,wx in gauss:
   x=A(xx)+h*tx/2
   for ty,wy in gauss:
    y=A(yy)+h*ty/2;r2=x*x+y*y
    S+=h*h*wx*wy*(I*z*(r2-GAUGE)).exp()*poly(co,r2)*(z*sx*x).cos()*(z*sy*y).cos()
 eq=quadrature_errors(h,ng)[0]+tail_bounds()[0]
 lo=max(0,outlo(abs(z*S/PI)-z*eq/PI))
 hi=abs(z*S/PI)+z*eq/PI
 arg=z*EPS**2/8;D=arg.sin()/arg
 power_lo=max(0,outlo(arb(lo)**2/(D*D)))
 power_hi=outhi(hi*hi/(D*D))
 result={'status':'explicit_point_power_enclosed','f_Hz':f,'source_mm':['81/40','1/2'],'point_power_bounds':[power_lo,power_hi],'candidate_continuous_minimum_upper':power_hi,'elapsed_seconds':time.monotonic()-start,'input_sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'shared_proof_source_sha256':hashlib.sha256(Path(__file__).with_name('certify_pixel_control.py').read_bytes()).hexdigest(),'scope':'one explicit point only; lower is NOT a lower bound for the continuous minimum'}
 out=path.parent/'reference-192-witness.json';out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
 import sys
 run(Path(sys.argv[1]))
