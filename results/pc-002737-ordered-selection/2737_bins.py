import ctypes as ct
import importlib
import math
from pathlib import Path
import sys
import time
from flint import arb, acb, ctx

m = importlib.import_module("2737_single_arb")
ctx.prec = 208
S = 2**96
pi = arb.pi()
i = acb(0,1)
solve = ct.CDLL(str(Path(__file__).with_suffix(".dylib"))).solve
solve.argtypes = [ct.c_char_p,ct.c_int,ct.c_char_p,ct.c_int,ct.c_char_p,ct.c_char_p,ct.c_void_p]
solve.restype = ct.c_int


def raw(n):
    return n.to_bytes(16,"little",signed=True)


def fixed(x):
    a = x*S
    n = int(a.mid().floor().unique_fmpz())
    if not abs(a-n)<2:
        raise ArithmeticError(x)
    return raw(n)


def pair(z):
    return fixed(z.real)+fixed(z.imag)


def grid():
    table = bytearray()
    for r in range(16,33):
        for q in range(33):
            z = acb(r,q)/16
            table += pair(1/z)+pair(z.log())
    constants = [pi,arb(2).log()]+[1/arb(k) for k in range(1,21)]
    return bytes(table),b"".join(map(fixed,constants))


def level(x):
    k = 1-math.frexp(float(x))[1]
    a = arb(2)**k
    if not arb(".999") < a*x < arb("2.001"):
        raise ArithmeticError((x,k))
    return k,a


def sources(n,p,dp,lam):
    data = bytearray()
    count = {}
    for j in range(n+1):
        y = acb(arb(j)/64,arb(11)/50)
        v,w,d,a = m.geometry(y,p,dp)
        V = v+i*w
        Z = (i*V).expm1()
        k,b = level(abs(Z))
        z = b*Z
        W = b*b*a*(1+i*d)*(w if lam==0 else -(-lam*w).expm1()/lam)
        L = (z/i).log()+i*pi/2
        if not (abs(W)<32 and V.real>abs(Z)/2 and V.real<4*abs(Z)
                and (not j or V.real<pi-arb(8)/S) and 0<L.imag<pi+arb(".01")
                and abs(L.imag-pi/2-V.real/2)<1):
            raise ArithmeticError((j,W,V,L))
        count[k] = count.get(k,0)+(2 if j else 1)
        data += pair(z)+pair(1/z)+pair(W)+pair(L)+fixed(V.real)+raw(k)+fixed(b*V.real)
        if j:
            data += pair(z.conjugate())+pair((1/z).conjugate())+pair(W.conjugate())
            data += pair(L.conjugate()+2*pi*i)+fixed(2*pi-V.real)+raw(k)+raw(0)
    if max(count.values())>1024:
        raise ArithmeticError(count)
    return bytes(data)


def targets(points,p,dp,lam):
    data = bytearray()
    factors = []
    for t in points:
        u,z,_,_ = m.geometry(t,p,dp)
        U = i*u-z
        A = U.expm1()
        l,b = level(abs(A))
        a = b*A
        q = z if lam==0 else -(-lam*z).expm1()/lam
        c = i*u-q
        if t>20:
            a1 = acb(0)
            a2 = arb(0)
            for k in range(10,1,-1):
                a1 = (1+U*a1)/k
                a2 = (1-lam*z*a2)/k
            r = (b*z)**2*lam*a2-(b*U)**2*a1+acb(arb(0,"1e-60"),arb(0,"1e-60"))
        else:
            r = b*b*(c-A)
        if not (u<4*abs(A) and abs(b*c)<32 and abs(r)<256):
            raise ArithmeticError((t,r))
        data += pair(a)+pair(1/a)+pair(b*c)+pair(r)+pair((-a).log())
        data += fixed(u)+raw(l)+fixed(u*b)
        factors.append(-(lam*z).exp()/(128*pi*(b*u)**2))
    return bytes(data),factors


def evaluate(index,points):
    ctx.prec = 208
    x = (arb(index)/480).cos_pi()
    s = (1+x)/2
    lam = 5*s/(1+4*s) if index!=480 else arb(0)
    p = [m.base.clenshaw(row,x)/2**46 for row in zip(*m.base.data)]
    dp = m.derivative(p)
    n = 64*186
    start = time.monotonic()
    table,constants = grid()
    src = sources(n,p,dp,lam)
    middle = time.monotonic()
    tar,factors = targets(points,p,dp,lam)
    if (len(src),len(tar),len(table),len(constants)) != ((2*n+1)*176,len(points)*208,17*33*64,352):
        raise ArithmeticError("layout")
    end = time.monotonic()
    out = ct.create_string_buffer(16*len(points))
    rc = solve(src,2*n+1,tar,len(points),table,constants,out)
    if rc:
        raise ArithmeticError(rc)
    print("cost",middle-start,end-middle,time.monotonic()-end,flush=True)
    return [f*int.from_bytes(out[16*k:16*k+16],"little",signed=True)/S+arb(0,"1e-15")
            for k,f in enumerate(factors)]


def mesh():
    a = [7*(1-(arb(j)/2100).cos_pi())/2 for j in range(2101)]
    b = [4+3*((arb(122)/3).log()*(1-(arb(j)/1770).cos_pi())/2).exp()
         for j in range(1,1771)]
    return a+b


if __name__=="__main__":
    if len(sys.argv)>2:
        print(evaluate(int(sys.argv[1]),list(map(arb,sys.argv[2:]))))
    else:
        points = mesh()
        vals = evaluate(int(sys.argv[1]),points)
        peak = max(range(len(vals)),key=lambda j:float(abs(vals[j])))
        print(sys.argv[1],peak,points[peak],vals[peak])
        if not all(abs(v)<arb(64)/10**12 for v in vals):
            raise ArithmeticError("threshold")
