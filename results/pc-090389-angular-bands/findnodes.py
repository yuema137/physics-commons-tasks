import numpy as np
from scipy.optimize import brentq
def nodes(l,a,p=36):
    w=a/(2*p)
    v=np.linspace(.001,.6,p)**1.2
    def eval(v):
        lo=v.copy();hi=np.r_[v[1:],1.]
        for _ in range(47):
            x=(lo+hi)/2
            f=(l+a)/(1+x)+l/(1-x)-2*w*x*np.sum(1/(x[:,None]**2-v**2),axis=1)
            lo=np.where(f<0,x,lo);hi=np.where(f<0,hi,x)
        x=np.r_[0,x]
        z=x[:,None]**2-v**2
        return (l+a)*np.log(1+x)-l*np.log(1-x)-w*np.sum(np.log(abs(z)),axis=1),2*w*v/z
    for i in range(40):
        f,j=eval(v)
        if np.ptp(f)<1e-11:break
        step=np.linalg.solve(np.diff(j,axis=0),-np.diff(f))
        while True:
            u=v+step
            if (np.diff(np.r_[0,u,1])>0).all() and np.ptp(eval(u)[0])<np.ptp(f): break
            step/=2
        v=u
    return f.min(),v
def calc(M,l,b):
    a=2*(M-l)
    C,v=nodes(l,a)
    def D(x):
        y=np.tanh(x/2)
        return b*np.pi/2+l*x+a*np.log(1+y)-a/2*np.log(1-(v*y)**2).mean()
    X=brentq(lambda x:D(x)-C,0,4)
    return M*np.pi*C/X,X,C,v
if __name__=='__main__':
    for i in range(155,167):
        m=i/100
        print(m,calc(m,m-1,1)[:2],calc(m,1,np.sqrt(1-(m-1)**2))[:2])
