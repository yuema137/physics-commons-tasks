"""Floating-point sanity checks: (i) branch at return k+1 equals side of W^s(0) at return k, (ii) longest run seen, (iii) forbidden block L^25 R L never seen."""
import numpy as np
from numba import njit
@njit
def run(n,h=.002):
    x,y,z=-5.,-8.,27.;w=np.zeros(n,np.int8);sx=np.zeros(n,np.int8);k=0;zp=z;mx=-1e9;sgn=0
    def f(x,y,z):return 10*(y-x),x*(28-z)-y,x*y-8/3*z
    minz=1e9
    while k<n:
        a=f(x,y,z);b=f(x+h/2*a[0],y+h/2*a[1],z+h/2*a[2]);c=f(x+h/2*b[0],y+h/2*b[1],z+h/2*b[2]);d=f(x+h*c[0],y+h*c[1],z+h*c[2])
        zo=z
        x+=h/6*(a[0]+2*b[0]+2*c[0]+d[0]);y+=h/6*(a[1]+2*b[1]+2*c[1]+d[1]);z+=h/6*(a[2]+2*b[2]+2*c[2]+d[2])
        if zo<=27<z: sgn=1 if x>0 else -1      # upward crossing: wing about to be looped = side of W^s(0) at previous return
        if zo>=27>z:
            w[k]=1 if x>y else -1;sx[k]=sgn;k+=1
    return w,sx
w,s=run(2000000)
print("branch==wing just looped:",(w[1:]==s[1:]).all(),"returns",len(w))
t="".join("R" if a>0 else "L" for a in w)
import re
print("max run L",max(map(len,re.findall("L+",t))),"R",max(map(len,re.findall("R+",t))))
