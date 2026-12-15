"""Pure audited Arb kernel; extracted function bodies from the creator control.
See arb-kernel-extraction.json. NumPy/SciPy are not worker dependencies.
"""
from fractions import Fraction
import math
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
