from datetime import datetime, timezone
from pathlib import Path
import hashlib
import importlib
import sys

import numpy as np
from flint import arb

b = importlib.import_module("2737_bins")
root = Path(__file__).parent/"2737_samples"
scale = 10**16
unit = 2**28


def sample(start,stop,step):
    root.mkdir(exist_ok=True)
    points = b.mesh()[::3]
    if len(points)!=1291:
        raise ArithmeticError("mesh")
    for j in range(start,stop,step):
        if not 0<=j<=240:
            raise ValueError(j)
        file = root/f"row{j:03}.npy"
        if file.exists():
            raise FileExistsError(file)
        print(datetime.now(timezone.utc).isoformat(),"start",j,flush=True)
        vals = b.evaluate(2*j,points)
        row = np.array([int((v*scale).mid().floor().unique_fmpz()) for v in vals],dtype=np.int64)
        if max(abs(row))>=1000000 or not all(abs(v*scale-int(x))<12 for v,x in zip(vals,row)):
            raise ArithmeticError("rounding")
        with file.open("xb") as f:
            np.save(f,row,allow_pickle=False)
        print(datetime.now(timezone.utc).isoformat(),j,max(abs(row)),
              hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)


def resample(n):
    nodes = [(arb(j)/(3*n)).cos_pi() for j in range(3*n+1)]
    sine = (arb(1)/3).sin_pi()
    mat = np.zeros((3*n+1,n+1),dtype=np.int64)
    for j,t in enumerate(nodes):
        if j%3==0:
            mat[j,j//3] = unit
        else:
            h = -(1-t*t).sqrt()*sine*((-1)**(j//3))*unit/n
            for k,x in enumerate(nodes[::3]):
                y = h*((-1)**k)/(t-x)
                if k in (0,n):
                    y /= 2
                a = round(float(y))
                if not abs(y-a)<1:
                    raise ArithmeticError((j,k))
                mat[j,k] = a
    if np.max(abs(mat).sum(1))>=6*unit:
        raise ArithmeticError("interpolation norm")
    return mat


def check(data,n,axis):
    if data.dtype!=np.int64 or data.shape[axis]!=n+1 or not np.all((data>-10**7)&(data<10**7)):
        raise ValueError("shape or range")
    mat = resample(n)
    return (mat@data if axis==0 else data@mat.T)//unit


def verify():
    data = np.stack([np.load(root/f"row{j:03}.npy",allow_pickle=False) for j in range(241)])
    if data.shape!=(241,1291) or not np.all((data>-1000000)&(data<1000000)):
        raise ArithmeticError("input")
    rows = check(data,240,0)
    for part,n in [(rows[:,:701],700),(rows[:,700:],590)]:
        grid = check(part,n,1)
        peak = np.unravel_index(abs(grid).argmax(),grid.shape)
        print(n,peak,grid[peak])
        if abs(grid[peak])>=790000:
            raise ArithmeticError("grid")


if __name__=="__main__":
    if sys.argv[1:]:
        sample(*map(int,sys.argv[1:]))
    else:
        verify()
