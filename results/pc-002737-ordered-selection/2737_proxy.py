import importlib
from fractions import Fraction as F
from pathlib import Path
import sys

from flint import arb, ctx
import numpy as np


N = 18
S = 2**28
T = 2**29
D = 512
root = Path(__file__).parent


def generate():
    low = importlib.import_module("2737_low")
    rule = low.rule(8)
    rows = []
    for x in np.cos(np.pi*np.arange(N+1)/N):
        pair = []
        for s in [.4*(1+x), .9+.1*x]:
            m, _ = low.assemble(s,D//4,rule)
            if not np.all(abs(m)<.5):
                raise ArithmeticError("matrix size")
            pair.append(np.rint(m*S).astype(np.int32))
        rows.append(pair)
    np.savez_compressed(root/"2737_proxy18.npz", nodes=np.stack(rows))


def dct():
    ctx.prec = 100
    result = []
    for i in range(N+1):
        row = []
        for j in range(N+1):
            a = (arb(i*j)/N).cos_pi()*2/N
            if i in (0,N):
                a /= 2
            if j in (0,N):
                a /= 2
            k = round(float(a*T))
            if not abs(a*T-k) < 1:
                raise ArithmeticError("DCT")
            row.append(k)
        result.append(row)
    return np.array(result,dtype=np.int64)


def rownorm(a):
    return int(abs(a).sum(axis=-1).max())


def transform(nodes, q):
    if rownorm(q)*int(abs(nodes).max()) >= 2**63:
        raise ArithmeticError("DCT range")
    c = np.einsum("ij,jkl->ikl", q, nodes)//T
    err = F(D,S)+F(sum(map(rownorm,nodes)),S*T)
    norms = [F(rownorm(a),S)+err for a in c]
    return c, err, norms


def bernstein_bound(coeff, err):
    # Row controls of the normalized cubic basis on a cell.
    scale = 2**24
    h = np.array([[1,-1,1,-1],[1,-1/3,-1,3],
                  [1,1/3,-1,-3],[1,1,1,1]])*np.sqrt([1,3,5,7])
    phi = np.rint(h*scale).astype(np.int64)
    for i, nums in enumerate([[3,-3,3,-3],[3,-1,-3,9],[3,1,-3,-9],[3,3,3,3]]):
        for j, val in enumerate(nums):
            if not abs(arb(2*j+1).sqrt()*val*scale/3-int(phi[i,j])) < 1:
                raise ArithmeticError("basis")
    if int(abs(coeff).max()) > S*6 or rownorm(phi) > 13*scale:
        raise ArithmeticError("Bernstein range")
    result = np.zeros((D//4,4,D//4),dtype=np.int64)
    extra = F(0)
    for c in coeff:
        vals = np.einsum("ri,aibj->arbj",phi,c.reshape(D//4,4,D//4,4))//S
        if int(abs(vals).max()) >= 2**30:
            raise ArithmeticError("square range")
        norms2 = (vals*vals).sum(axis=-1)
        bound = np.ceil(np.sqrt(norms2)).astype(np.int64)
        if not np.all((bound>=0)&(bound<=2**31)&(bound*bound>=norms2)):
            raise ArithmeticError("sqrt")
        result += bound
        extra += 13*err+F(4*rownorm(c),S*scale)+F(D,scale)
    return result.max(axis=1),extra,scale


def verify(nodes, q):
    if nodes.shape != (N+1,D,D) or nodes.dtype != np.int32:
        raise ValueError("bad table")
    mats = nodes.astype(np.int64)
    eye = np.eye(D)
    inverse = []
    defect = 0
    for m in mats:
        guess = np.linalg.inv(eye-m/S)-eye
        if not np.all(abs(guess)<8):
            raise ArithmeticError("candidate")
        b = np.rint(S*guess).astype(np.int64)
        if (rownorm(b)+2*S)*int(abs(m).max())+int(abs(b).max())*S >= 2**63:
            raise ArithmeticError("product range")
        diff = np.einsum("ij,jk->ik",b,m)+(m-b)*S
        if int(abs(diff).max()) > 2**50:
            raise ArithmeticError("rowsum range")
        defect = max(defect,rownorm(diff))
        inverse.append(b)
    _,_,mnorm = transform(mats,q)
    cb,err,bnorm = transform(np.stack(inverse),q)
    alias = sum(v*w for i,v in enumerate(mnorm)
                for j,w in enumerate(bnorm) if i+j>N)
    low = 8*((2*N+2)*F(defect,S*S)+alias)
    c,extra,scale = bernstein_bound(cb,err)
    print("node",float(F(defect,S*S)),"alias",float(alias),"low",float(low),
          "row",float(F(rownorm(c),scale)+extra),"extra",float(extra),flush=True)
    return low,c,extra,scale


if __name__ == "__main__":
    if sys.argv[1:] == ["generate"]:
        generate()
    else:
        with np.load(root/"2737_proxy18.npz", allow_pickle=False) as f:
            data = f["nodes"]
        for side in range(2):
            verify(data[:,side],dct())
