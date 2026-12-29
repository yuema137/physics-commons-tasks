import hashlib
import importlib
import sys
from datetime import datetime,timezone
from pathlib import Path
from flint import arb,ctx
import numpy as np

env = importlib.import_module("2737_envelope")
ctx.prec = 192
root = Path(__file__).parent
logw = np.array([[[688,446,377,265],[521,335,280,326]],
                 [[137,157,199,327],[205,219,241,288]]])/1000

def stamp():
    return datetime.now(timezone.utc).isoformat()

def table(pattern,folder,name,n):
    lines = {}
    digest = hashlib.sha256()
    for path in sorted(root.glob(pattern)):
        print(stamp(),path.name,hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)
        for line in path.read_text().splitlines():
            row = line.split()
            if row[0]=="cost" or row[1]=="start" or (path.name=="2737_btable-rest.log" and row[1:]==["j%28!=0"]):
                continue
            j = int(row[1])
            if j in lines:
                raise ArithmeticError(j)
            lines[j] = row[-1]
    if set(lines)!=set(range(n+1)):
        raise ArithmeticError(sorted(set(range(n+1))^set(lines)))
    files = []
    for j in range(n+1):
        p = root/folder/name.format(j)
        raw = p.read_bytes()
        if hashlib.sha256(raw).hexdigest()!=lines[j]:
            raise ArithmeticError(p)
        digest.update(raw)
        files.append(p)
    print(stamp(),folder,len(files),digest.hexdigest(),flush=True)
    return files

def lobatto(n,side=None):
    x = [(arb(j)/n).cos_pi() for j in range(n+1)]
    if side is None:
        return x
    return [(4*t-1)/5 if side==0 else (t+4)/5 for t in x]

def interp(n,xs):
    nodes = lobatto(n)
    a = []
    for x in xs:
        k = min(range(n+1),key=lambda j:abs(float(nodes[j]-x)))
        w = [(-1)**j*(1 if j in (0,n) else 2)*(arb(1) if j==k else
             (x-nodes[k])/(x-u)) for j,u in enumerate(nodes)]
        total = sum(w)
        row = [u/total for u in w]
        f = list(map(float,row))
        if not sum(abs(u-v) for u,v in zip(row,f))<arb("1e-14"):
            raise ArithmeticError(x)
        a.append(f)
    a = np.array(a)
    if not abs(a).sum(1).max()<6:
        raise ArithmeticError("weights")
    return a

def project(factors):
    c = np.einsum("...i,ji->...j",factors,np.load(root/"2737_weights.npz")["dct"])
    total = abs(c).sum(-1)
    poly = c[...,:4].copy()
    poly[...,0] -= c[...,2]
    poly[...,1] -= 3*c[...,3]
    poly[...,2] *= 2
    poly[...,3] *= 4
    p = np.einsum("takj,eaj->teak",abs(poly),logw)+6*abs(c[...,4:]).sum(-1)[:,None]
    d = 2*p[:,0]*total[:,::-1]
    for i,j in [(slice(1,None),slice(None,-1)),(slice(None,-1),slice(1,None))]:
        d[:,0,i] += 2*p[:,1,0,i]*total[:,1,j]
        d[:,1,i] += 2*total[:,0,i]*p[:,1,1,j]
    d[:,:,0] += 2*p[:,1,:,0]*total[:,::-1,0]
    return d

def check(files):
    n = len(files)-1
    u = [2*arb.pi()/(1+((2*arb(24).exp()-1).log()*j/128).exp()) for j in range(129)]
    u = np.array(list(map(float,u)))
    r = u[1:,None]/u[None,:-1]
    R = u[:-1,None]/u[None,1:]
    scale = 2.**np.floor(np.log2(u[:-1]**2))
    mats = np.empty((n+1,512,512))
    terms = np.empty((n+1,2,128,40))
    maxima = []
    for j,path in enumerate(files):
        with np.load(path,allow_pickle=False) as z:
            a = z["factors"]
            m = z["m"]
            h = z["h"]
        f,g = a.max(2)
        prod = f[:,None]*g[None,:]
        near = np.where(R>.0156,prod,0)
        far = np.where(r<.0157,prod*R**2,0)
        mats[j] = m
        terms[j] = a*np.stack((scale,1/scale))[:,:,None]
        maxima.append([*h.sum(2).max(1),near.sum(1).max(),(near*R).sum(1).max(),
                       far.sum(1).max(),abs(m).sum(1).max(),abs(terms[j]).max()])
    peak = np.max(maxima,0)
    print(stamp(),"bounds",peak,flush=True)
    if not np.all(peak<[.00054,.00012,1300,40,4,4,4]):
        raise ArithmeticError(peak)
    q = min(n,32)
    sub = mats[::n//q]
    fac = terms[::n//q]
    w = interp(q,lobatto(n))
    err = 0
    for j in range(0,n+1,8):
        dm = np.einsum("tj,jab->tab",w[j:j+8],sub)-mats[j:j+8]
        err = np.maximum(err,abs(dm).sum(2).max())
    df = np.einsum("tj,jabc->tabc",w,fac)-terms
    print(stamp(),"intermediate",err,abs(df).max(),flush=True)
    proxy = np.load(root/"2737_proxy18.npz")["nodes"]/2**28
    for side in range(2):
        p = interp(q,lobatto(64,side))
        v = interp(18,lobatto(64))
        diff = 0
        for j in range(0,65,8):
            d = np.einsum("tj,jab->tab",p[j:j+8],sub)-np.einsum("tj,jab->tab",v[j:j+8],proxy[:,side])
            diff = np.maximum(diff,abs(d).sum(2).max())
        t = interp(q,lobatto(1024,side))
        margin = np.full(2,np.inf)
        for j in range(0,1025,32):
            a = np.einsum("tj,jabc->tabc",t[j:j+32],fac)
            a *= np.stack((1/scale,scale))[None,:,:,None]
            gap = (10+np.repeat(env.W[side],4))/1000-1.005*project(a)
            margin = np.minimum(margin,gap.min(axis=(0,2)))
        print(stamp(),"side",side,diff,"QA",margin[0],"AQ",margin[1],flush=True)
        if n==224 and not (err<1e-7 and abs(df).max()<1e-7 and diff<1e-6 and np.all(margin>.007)):
            raise ArithmeticError("proxy")

if __name__=="__main__":
    if sys.argv[1]=="tensor":
        table("2737_tensor-044[23].log","2737_samples","row{:03}.npy",240)
        importlib.import_module("2737_tensor").verify()
    elif sys.argv[1]=="first":
        check([root/"2737_btable"/f"m{j:03}.npz" for j in range(0,225,28)])
    elif sys.argv[1]=="blocks":
        check(table("2737_btable-*.log","2737_btable","m{:03}.npz",224))
    else:
        raise ValueError(sys.argv)
