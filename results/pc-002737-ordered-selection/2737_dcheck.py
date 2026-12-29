import ctypes as ct
from pathlib import Path
import numpy as np
from flint import arb, ctx

ctx.prec = 128
root = Path(__file__).parent
transform = ct.CDLL(str(root/"2737_dct.dylib")).transform
ptr = np.ctypeslib.ndpointer(np.int64,flags="C_CONTIGUOUS,ALIGNED")
transform.argtypes = [ptr,ct.c_int,ct.c_int,ptr,ptr]
transform.restype = None
S = 10**16


def cosines(n,q):
    out = []
    for j in range(2*n):
        v = (arb(j)/n).cos_pi()*q
        k = int(v.mid().floor().unique_fmpz())
        if not abs(v-k)<2:
            raise ArithmeticError("cos")
        out.append(k)
    return np.array(out,dtype=np.int64)


def dct(a):
    m,n = a.shape
    if not np.all((a<3*S)&(a>-3*S)):
        raise ArithmeticError("range")
    out = np.empty((m,n),dtype=np.int64)
    transform(np.ascontiguousarray(a),m,n-1,cosines(n-1,2**60),out)
    return out


def compress(a):
    c = dct(dct(a*100).T).T.copy()
    norm = sum(abs(int(x)) for x in c.flat)
    small = c[:65,:101]
    tail = norm-sum(abs(int(x)) for x in small.flat)
    print("norm,tail",norm,tail)
    if norm>2*S or tail>2*10**7:
        raise ArithmeticError("degree")
    return small.copy()


def grid(c,ns,nt):
    def matrix(n,k):
        return cosines(n,2**26)[np.outer(np.arange(n+1),np.arange(k))%(2*n)]
    v = c//10**6
    if abs(v).sum()>3*10**10:
        raise ArithmeticError("initial norm")
    a = matrix(ns,len(c))@v//2**26
    if abs(a).sum(1).max()>3*10**10:
        raise ArithmeticError("middle norm")
    g = a@matrix(nt,c.shape[1]).T//2**26
    def second(a):
        return sum(abs(int(y))*j*j for j,row in enumerate(a) for y in row)
    error = arb("0.000002")+arb.pi()**2/(8*S)*(arb(second(c))/ns**2+arb(second(c.T))/nt**2)
    print("interpolation",error)
    return g,error


def endpoint(k):
    y = k*(2*arb(24).exp()-1).log()/128
    u = 2*arb.pi()/(1+y.exp())
    return -(u/4).tan().log(),(arb.pi()/u).log()


def check(c1,c2):
    import importlib
    B = importlib.import_module("2737_envelope").B
    ns,nt = 384,512
    geometry = [endpoint(k) for k in range(129)]
    answer = [[None]*128 for _ in B]
    for j,c in enumerate([c1,c2]):
        g,err = grid(c,ns,nt)
        s = [(1+(arb(i)/ns).cos_pi())/2 for i in range(ns+1)]
        t = [(1+(arb(i)/nt).cos_pi())/2 for i in range(nt+1)]
        t = [4+3*(arb(7).log()*x).exp() if j else 7*x for x in t]
        if j and not t[0]>geometry[-1][0]:
            raise ArithmeticError("missing endpoint")
        for side in range(2):
            cut = arb(4)/5
            ii = [i for i in range(ns+1)
                  if not (s[max(0,i-1)]<cut if side else s[min(ns,i+1)]>cut)]
            values = g[ii].min(axis=0)
            for k in range(128):
                lo,l0 = geometry[k]
                hi,l1 = geometry[k+1]
                jj = [i for i in range(nt+1) if not (t[max(0,i-1)]<lo or t[min(nt,i+1)]>hi)]
                if not jj:
                    continue
                d = arb(int(values[jj].min()))/10**10-err
                if not d>arb(".085"):
                    raise ArithmeticError("diagonal")
                w = arb(0)
                for left,right,x in [(0,8,"24"),(8,20,"1.4"),(20,24,".18")]:
                    if not (l1<left or l0>right):
                        w = w.max((arb(x)*(l1.min(arb(right))-24).exp()).min(arb(".09")))
                margin = arb(B[side][k//4])/1000-1/(450*d)-w
                old = answer[side][k]
                answer[side][k] = margin if old is None else old.min(margin)
    for side,row in enumerate(answer):
        if None in row:
            raise ArithmeticError("uncovered")
        k = min(range(128),key=lambda k:float(row[k]))
        print(side,k,row[k])
        if not all(x>0 for x in row):
            raise ArithmeticError("envelope")


if __name__=="__main__":
    data = np.stack([np.load(root/"2737_dnodes"/f"d{j:03}.npy",allow_pickle=False)
                     for j in range(225)])
    if data.shape!=(225,962) or data.dtype!=np.int64 or not np.all((data>0)&(data<10**14)):
        raise ArithmeticError("input")
    a,b = compress(data[:,:661]),compress(data[:,661:])
    check(a,b)
