from datetime import datetime, timezone
from pathlib import Path
import ctypes as ct
import hashlib
import importlib
import sys
import time
import numpy as np
from flint import arb, acb, acb_mat, ctx

b = importlib.import_module("2737_bins")
ctx.prec = 200
i = acb(0,1)
pi = arb.pi()
solve = ct.CDLL(str(Path(__file__).with_suffix(".dylib"))).diagonal
solve.argtypes = b.solve.argtypes
solve.restype = ct.c_int
root = Path(__file__).parent/"2737_dnodes"
N = 52*75


def points():
    return [7*(1+(arb(j)/660).cos_pi())/2 for j in range(661)]+[
        4+3*(arb(7).log()*(1+(arb(j)/300).cos_pi())/2).exp() for j in range(301)]


def setup():
    nodes = [acb(arb(j)/52,arb(11)/50) for j in range(N+1)]+points()
    rows = []
    geom = []
    for y in nodes:
        h = 2/y.cosh()
        v = 4*(-y).exp().atan()
        q = 3/(3+y.cosh().log())
        x = 2*q-1
        t = [arb(1),x]
        for k in range(2,45):
            t.append(2*x*t[-1]-t[-2])
        rows.append([h*q*c/3 for c in t])
        geom.append((h,v))
    return acb_mat(rows),geom,b.grid()


def evaluate(j,setup_data):
    basis,geom,(grid,constants) = setup_data
    x = (arb(j)/224).cos_pi()
    s = (1+x)/2
    lam = 5*s/(1+4*s)
    p = acb_mat([[b.m.base.clenshaw(row,x)/2**46] for row in zip(*b.m.base.data)])
    inc = basis*p
    src = bytearray()
    tar = bytearray()
    factors = []
    for k,(h,v) in enumerate(geom):
        w = h+inc[k,0]
        V = v+i*w
        Z = (i*V).expm1()
        l,r = b.level(abs(Z))
        z = Z*r
        if k>N:
            f = -(lam*w.real).exp()/(104*pi*(v*r)*(1+(pi/v).log()))
            if not (abs(f)<1 and v<4*abs(Z)):
                raise ArithmeticError((k,f))
            factors.append(f)
            tar += b.pair(z)+b.pair(1/z)+bytes(64)+b.pair((-z).log())
            tar += b.fixed(v)+b.raw(l)+b.fixed(r*v)
            continue
        W = r*h*(-lam*w).exp()
        L = (z/i).log()+i*pi/2
        if not (abs(W)<32 and abs(Z)/2<V.real<4*abs(Z)
                and (k==0 or V.real<pi-arb(8)/b.S) and abs(L.imag-pi/2-V.real/2)<1):
            raise ArithmeticError((k,W,V,L))
        src += b.pair(z)+b.pair(1/z)+b.pair(W)+b.pair(L)
        src += b.fixed(V.real)+b.raw(l)+b.fixed(r*V.real)
        if k:
            src += b.pair(z.conjugate())+b.pair((1/z).conjugate())+b.pair(W.conjugate())
            src += b.pair(L.conjugate()+2*pi*i)+b.fixed(2*pi-V.real)+b.raw(l)+b.raw(0)
    if (len(src),len(tar),len(grid),len(constants)) != ((2*N+1)*176,962*208,17*33*64,352):
        raise ArithmeticError("layout")
    out = ct.create_string_buffer(16*len(factors))
    rc = solve(bytes(src),2*N+1,bytes(tar),len(factors),grid,constants,out)
    if rc:
        raise ArithmeticError(rc)
    return [int.from_bytes(out[16*k:16*k+16],"little",signed=True)*f/b.S+arb(0,"1e-15")
            for k,f in enumerate(factors)]


if __name__=="__main__":
    root.mkdir(exist_ok=True)
    setup_data = setup()
    for j in range(*map(int,sys.argv[1:])):
        file = root/f"d{j:03}.npy"
        if not 0<=j<=224 or file.exists():
            raise ValueError(j)
        start = time.monotonic()
        vals = evaluate(j,setup_data)
        row = np.array([int((v*10**14).mid().floor().unique_fmpz()) for v in vals],dtype=np.int64)
        if not all(v>arb(".09") and v<1 and abs(v*10**14-int(x))<2 for v,x in zip(vals,row)):
            raise ArithmeticError(j)
        for values in (row[:661],row[661:]):
            tail = np.fft.rfft(np.r_[values,values[-2:0:-1]])[180:]
            if abs(tail).max()>10**5:
                raise ArithmeticError((j,"unexpected high modes"))
        with file.open("xb") as f:
            np.save(f,row,allow_pickle=False)
        print(datetime.now(timezone.utc).isoformat(),j,min(row),max(row),time.monotonic()-start,
              hashlib.sha256(file.read_bytes()).hexdigest(),flush=True)
