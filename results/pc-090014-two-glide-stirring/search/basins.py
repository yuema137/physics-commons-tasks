import numpy as np
from opt import seed,p,q,project,norm

def stretch(anchors):
    x=np.interp(np.arange(100),*zip(*anchors))
    return np.stack([np.interp(x,np.arange(100),b) for b in seed.T],axis=1)

def save(name,x):
    y=project(x)
    np.save(name,y/norm(y))

for s in [1.,-1.]:
    # Extend through another turn, interchanging the horizontal and vertical shear.
    a=stretch([(0,0),(21,24),(43,51),(65,79),(84,97),(99,99)])
    b=stretch([(0,0),(65,51),(86,79),(99,96)])
    pairs=list(zip(p,q))
    perm=[pairs.index((j,i) if j>=0 else (-j,-i)) for i,j in pairs]
    b=b[:,perm]*(-1.)**p*s**q
    w=np.clip((np.arange(100)-67)/16,0,1)[:,None]
    save('extend'+str(int(s)),a*(1-w)+b*w)

a=stretch([(0,0),(29,24),(62,51),(99,74)])
save('three',a)
save('smooth',seed/(p*p+q*q)**.75)
