from pathlib import Path
import ctypes as ct
import importlib
import time
import numpy as np
from flint import arb,arb_mat,ctx

base = importlib.import_module("2737_single_arb")
ctx.prec = 208
root = Path(__file__).parent
N = 40
D = 128
pi = arb.pi()
step = (2*arb(24).exp()-1).log()/D
ptr = np.ctypeslib.ndpointer(np.float64,flags="C_CONTIGUOUS,ALIGNED")
compute = ct.CDLL(str(root/"2737_blocks.dylib")).compute
compute.argtypes = [ptr]*9
compute.restype = ct.c_int
tol = arb(2)**-50


def dbl(x):
    y = float(x)
    if x!=0 and not abs(x-arb(y))<tol*abs(x):
        raise ArithmeticError(x)
    return y


def cheb(x,n):
    a = [arb(1),x]
    for k in range(2,n):
        a.append(2*x*a[-1]-a[-2])
    return a


def prepare():
    a = [1+arb(j)/128 for j in range(128)]
    tab = np.array([dbl(1/x) for x in a]+[dbl(x.log()) for x in a]+
                   [dbl(arb(2).log())]+[dbl(1/arb(k)) for k in range(1,23)])
    xi = [((arb(2*j+1))/(2*N)).cos_pi() for j in range(N)]
    geom = []
    basis = []
    for i in range(D):
        for x in xi:
            v = 2*pi/(1+((i+(1+x)/2)*step).exp())
            h = 2*(v/2).sin()
            q = 3/(3-(h/2).log())
            geom.append((v,h,q,1-v/(2*pi),1+(pi/v).log(),v.sin(),v.cos(),(v/2).cos()))
            basis.append(cheb(2*q-1,45))
    weights = np.load(root/"2737_weights.npz")
    pre = [tab,np.array(list(map(dbl,xi))),weights["dct"],weights["low"],weights["logs"]]
    coeff = np.load(root/"2737_inverse.npz")["reciprocal"]
    matrix = arb_mat([[int(x) for x in row] for row in coeff.transpose(0,2,1).reshape(-1,81)])
    return geom,arb_mat(basis),matrix,arb_mat([cheb(x,17) for x in xi]),pre


def nodes(s,setup):
    geom,basis,matrix,local,_ = setup
    lam = 5*s/(1+4*s)
    p = [base.base.clenshaw(row,2*s-1)/2**46 for row in zip(*base.base.data)]
    P = basis*arb_mat([[v,w] for v,w in zip(p,base.derivative(p))])
    mid = matrix*arb_mat([[v] for v in cheb(2*s-1,81)])
    inv = arb_mat(D,17,mid.entries())*local.transpose()
    src = []
    for j,(u,h,q,t,ell,sn,cs,co) in enumerate(geom):
        r = inv[j//N,j%N]/10**16
        H = 1+q*P[j,0]/3
        slope = co*(H+q*q*(P[j,0]+2*q*P[j,1])/9)
        z = h*H
        e = (-z).exp()
        x,y = e*cs-1,e*sn
        x0,y0 = float(x),float(y)
        dx,dy = float(x-x0),float(y-y0)
        if not (abs(x-x0-dx)<u*tol**2 and abs(y-y0-dy)<u*tol**2):
            raise ArithmeticError(j)
        qz = z if lam==0 else -(-lam*z).expm1()/lam
        rho = (-lam*z).exp()
        f = step*r/(4*pi*rho)
        g = rho*t/ell
        norm = x*x+y*y
        c = (-qz-x)/(u*u)
        diag = (e*step*u*t/2)**2*(1+slope*slope)
        if not (0<r<11 and norm<arb(4)*u*u and norm>u*u/10 and abs(c)<4):
            raise ArithmeticError((j,r,norm,c))
        src.append([dbl(u),dbl(f),dbl(g),x0,y0,dx,dy,dbl(x/u),dbl(y/u),
                    dbl(u*x/norm),dbl(-u*y/norm),dbl(c),dbl(qz),dbl(diag)])
    return np.array(src)


def assemble(s,setup):
    src = nodes(s,setup)
    mat = np.empty((D*4,D*4))
    high = np.empty((2,D,D))
    maxima = np.empty((D,D))
    rc = compute(src,*setup[-1],mat,high,maxima)
    if rc or not np.isfinite(mat).all():
        raise ArithmeticError(rc)
    return mat,high,maxima,src


if __name__=="__main__":
    low = importlib.import_module("2737_low")
    setup = prepare()
    for s in [0,.8,1]:
        start = time.monotonic()
        mat,high,mx,src = assemble(arb(s),setup)
        cost = time.monotonic()-start
        ref,_ = low.assemble(s,D,low.rule(12))
        print(s,cost,abs(mat-ref).max(),abs(mat-ref).sum(1).max(),
              high.sum(2).max(1),mx.sum(1).max(),flush=True)
