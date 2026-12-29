from datetime import datetime,timezone
import hashlib
import importlib
import sys
import numpy as np
from flint import arb

b = importlib.import_module("2737_blocks")
dest = b.root/"2737_btable"
n = 224

def now():
    return datetime.now(timezone.utc).isoformat()

def generate(indices):
    dest.mkdir(exist_ok=True)
    setup = b.prepare()
    for j in indices:
        if not 0<=j<=n:
            raise ValueError(j)
        path = dest/f"m{j:03}.npz"
        if path.exists():
            raise FileExistsError(path)
        s = (1+(arb(j)/n).cos_pi())/2
        m,h,v,a = b.assemble(s,setup)
        u,f,g = a[:,:3].T.reshape(3,b.D,b.N)
        factors = np.stack((f/u**2,g*u**2))
        if not (abs(m).max()<1 and np.isfinite(h).all() and np.isfinite(factors).all()):
            raise ArithmeticError(j)
        with path.open("xb") as out:
            np.savez(out,m=m,h=h,factors=factors)
        print(now(),j,*h.sum(2).max(1),v.sum(1).max(),hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=="__main__":
    print(now(),"start",sys.argv[1:],flush=True)
    generate(range(*map(int,sys.argv[1:])))
