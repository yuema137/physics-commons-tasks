from pathlib import Path
import ctypes as ct
import importlib
import numpy as np
from flint import arb

d = importlib.import_module("2737_dcheck")
lib = ct.CDLL(str(Path(__file__).with_suffix(".dylib")))
lib.evaluate.argtypes = [d.ptr,ct.c_int,d.ptr,ct.c_int,ct.c_int,d.ptr]
lib.evaluate.restype = None
lib.product.argtypes = [d.ptr,ct.c_int,ct.c_int,d.ptr,ct.c_int,ct.c_int,d.ptr]
lib.product.restype = ct.c_int
S = d.S


def basis():
    d.ctx.prec = 256
    weights = np.empty((128*65,101),dtype=np.int64)
    region = np.zeros(128*65,dtype=bool)
    nodes = [(1+(arb(j)/64).cos_pi())/2 for j in range(65)]
    step = (2*arb(24).exp()-1).log()/128
    for row in range(len(weights)):
        k,j = divmod(row,65)
        y = (k+nodes[j])*step
        t = -(arb.pi()/(2*(1+y.exp()))).tan().log()
        if t>7:
            x = 2*((t-4)/3).log()/arb(7).log()-1
            region[row] = True
        else:
            x = 2*t/7-1
        a,b = arb(1),x
        for l in range(101):
            w = a*2**60
            v = int(w.mid().floor().unique_fmpz())
            if not abs(w-v)<2:
                raise ArithmeticError((row,l,w))
            weights[row,l] = v
            a,b = b,2*x*b-a
    return weights,region


def cells(segments):
    weights,region = basis()
    values = np.empty((128*65,65),dtype=np.int64)
    for j,c in enumerate(segments):
        idx = region==j
        v = np.empty((int(idx.sum()),65),dtype=np.int64)
        if c.shape!=(65,101) or sum(abs(int(t)) for t in c.flat)>2*S:
            raise ArithmeticError("coeff")
        lib.evaluate(weights[idx],len(v),c,65,101,v)
        values[idx]=v
    return d.dct(values.reshape(128,65,65).transpose(0,2,1).reshape(-1,65)).reshape(128,65,65)


def norm(x):
    return sum(abs(int(t)) for t in x.flat)


def reciprocal(a):
    x = np.cos(np.arange(129)*np.pi/128)
    y = np.cos(np.arange(33)*np.pi/32)
    values = np.polynomial.chebyshev.chebgrid2d(x,y,a/S)
    r = 1/values
    for axis in [0,1]:
        u = np.moveaxis(r,axis,-1)
        v = np.fft.rfft(np.concatenate([u,u[..., -2:0:-1]],axis=-1)).real/(u.shape[-1]-1)
        v[...,0] /= 2
        v[...,-1] /= 2
        r = np.moveaxis(v,-1,axis)
    r = r[:81,:17]
    if not np.all(abs(r)<100):
        raise ArithmeticError("candidate")
    return np.ascontiguousarray(np.rint(r*S),dtype=np.int64)


def certify(c):
    worst = 0
    bound = np.empty(1,dtype=np.int64)
    out = []
    for j,a in enumerate(c):
        b = reciprocal(a)
        if norm(a)>3*S or norm(b)>32*S:
            raise ArithmeticError(("norm",j,norm(a),norm(b)))
        if lib.product(a,*a.shape,b,*b.shape,bound):
            raise ArithmeticError(("product",j))
        worst = max(worst,int(bound[0]))
        out.append(b)
    print("reciprocal",worst)
    if worst>10**8:
        raise ArithmeticError("defect")
    return np.stack(out)


if __name__=="__main__":
    data = np.stack([np.load(d.root/"2737_dnodes"/f"d{j:03}.npy",allow_pickle=False)
                     for j in range(225)])
    if data.shape!=(225,962) or data.dtype!=np.int64 or not np.all((data>0)&(data<10**14)):
        raise ArithmeticError("input")
    c = cells([d.compress(data[:,:661]),d.compress(data[:,661:])])
    r = certify(c)
    np.savez_compressed(d.root/"2737_inverse.npz",diagonal=c,reciprocal=r)
