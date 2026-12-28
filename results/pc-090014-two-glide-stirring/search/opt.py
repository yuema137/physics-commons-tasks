import ctypes as ct,json,sys,time
import numpy as np
from scipy.optimize import minimize
full=len(sys.argv)>1 and sys.argv[1].startswith('full')
lib=ct.CDLL('./full.dylib' if full else './search.dylib')
run=lib.run
run.restype=ct.c_double
arr=np.ctypeslib.ndpointer(dtype=np.float64,flags='C_CONTIGUOUS')
run.argtypes=[arr,arr,ct.c_int,ct.c_int,ct.c_int]
p,q=np.array([(i,j) for i in range(5) for j in range(-4,5) if i or j>0]).T
sign=np.where((p+q)%4<2,1,-1)
scale=(p*p+q*q)*sign/np.sqrt(2.)
raw=np.array([[s[k] for k in ('cos','sin')] for s in json.load(open('seed.json'))['slabs']])
seed=raw[:,(p+q)%2,p+4,q+4]*scale
mirror=np.array([np.where((p==i)&(q==(-j if i else j)))[0][0] for i,j in zip(p,q)])
def project(x):
    return (x-x[:,mirror]*(-1.)**(p+q))/2
assert np.allclose(project(seed),seed)
if full:seed=np.hstack([seed,seed*0])
def export(x,name):
    y=np.zeros_like(raw)
    y[:,(p+q)%2,p+4,q+4]=np.trunc(x[:,:40]/scale*2**38)/2**38
    if full:y[:,1-(p+q)%2,p+4,q+4]=np.trunc(x[:,40:]*(-1.)**(p+q)/scale*2**38)/2**38
    def exact(a):
        if a.ndim==0:return format(float(a),'.38f').rstrip('0').rstrip('.') if a else '0'
        return '['+','.join(map(exact,a))+']'
    with open(name+'.json','w') as f:
        f.write('{"slabs":['+','.join('{"cos":'+exact(c)+',"sin":'+exact(s)+'}' for c,s in y)+']}\n')
def norm(x):return np.linalg.norm(x,axis=1,keepdims=True)
start=time.time()
count=0
best=np.inf
def fun(x,settings=(3,9,58),name=None):
    global count,best
    x=x.reshape(seed.shape)
    if name and name.startswith('gl'):x=project(x)
    n=norm(x)
    a=np.ascontiguousarray(x/n)
    g=np.empty_like(a)
    f=run(a,g,*settings)
    g=(g-a*(a*g).sum(axis=1,keepdims=True))/n
    if name and name.startswith('gl'):g=project(g)
    count+=1
    if f<best and name:
        best=f
        np.save(name,a)
    if count<6 or count%10==0:
        print(count,round(time.time()-start,2),np.sqrt(2*f),np.linalg.norm(g),flush=True)
    return f*1e6,g.ravel()*1e6
if __name__=='__main__':
    rng=np.random.default_rng(19)
    if sys.argv[1].endswith('test'):
        for cfg in [(3,9,58),(2,12,54),(4,10,60)]:
            print(cfg,fun(seed,cfg)[0])
        x=seed+.01*rng.normal(size=seed.shape)
        f,g=fun(x)
        v=rng.normal(size=x.shape)
        print('grad',g@v.ravel(),(fun(x+.0001*v)[0]-fun(x-.0001*v)[0])/.0002)
    else:
        name,initial,amp,nit,*cfg=sys.argv[1:]
        x=seed if initial=='seed' else np.load(initial+'.npy')
        x=x+float(amp)*rng.normal(size=x.shape)
        res=minimize(fun,x.ravel(),args=(list(map(int,cfg)),name),method='L-BFGS-B',jac=True,
                     options=dict(maxiter=int(nit),maxcor=30,ftol=1e-12,gtol=1e-10))
        print(res.message)
        export(np.load(name+'.npy'),name)
