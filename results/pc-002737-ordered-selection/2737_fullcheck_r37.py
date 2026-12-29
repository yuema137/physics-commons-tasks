import importlib
import numpy as np

b = importlib.import_module("2737_bcheck_r37")

def verify(files):
    a = b.arb
    u = [2*a.pi()/(1+((2*a(24).exp()-1).log()*j/128).exp()) for j in range(129)]
    x = np.array(list(map(float,u)))
    c = 2.**np.floor(np.log2(x[:-1]**2))
    assert all(abs(t-y)<a("1e-12")*t for t,y in zip(u,x))
    assert all(a(".49")<a(float(k))/t**2<a("1.01") for k,t in zip(c,u))
    assert all(.5<=ratio<=2 for ratio in c[1:]/c[:-1])
    w = np.load(b.root/"2737_weights.npz")
    assert abs(w["low"]).sum(1).max()<1.001
    assert abs(w["logs"]).sum((3,4)).max()<1.001
    assert abs(w["dct"]).sum(1).max()<1.42
    assert abs(np.load(b.root/"2737_proxy18.npz")["nodes"].astype(np.int64)).sum(3).max()<4*2**28
    z = np.stack([np.load(p)["factors"] for p in files])*np.stack((c,1/c))[None,:,:,None]
    assert np.min(z)>0 and np.max(z)<1
    def mass(f):
        return abs(np.einsum("...i,ji->...j",f,w["dct"])).sum(-1).max((0,2))
    print(b.stamp(),"factor mass",mass(z),flush=True)
    assert np.max(mass(z))<1.5
    for n in [32,56]:
        p = b.interp(n,b.lobatto(224))
        df = np.einsum("tj,jabc->tabc",p,z[::224//n])-z
        print(b.stamp(),n,"factor residual mass",mass(df),flush=True)
    b.check(files)

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("assertions required")
    verify(b.table("2737_btable-*.log","2737_btable","m{:03}.npz",224))
