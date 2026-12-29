from fractions import Fraction as F
import importlib
import numpy as np

b = importlib.import_module("2737_bcheck_r37")
inv = importlib.import_module("2737_inverse")
d = inv.d

def ellipse(a,rho,limit):
    mass = np.sum(np.abs(a.astype(object)),axis=2)
    w = [(rho**j+rho**-j)/2 for j in range(a.shape[1])]
    value = max(sum(k*x for k,x in zip(row,w)) for row in mass)/d.S
    print(b.stamp(),"ellipse",rho,float(value))
    if not value<limit:
        raise ArithmeticError("ellipse")

def inverse():
    paths = b.table("2737_dlayer-[0f]*[8d].log","2737_dnodes","d{:03}.npy",224)
    data = np.stack([np.load(p,allow_pickle=False) for p in paths])
    if data.shape!=(225,962) or data.dtype!=np.int64 or not np.all((data>0)&(data<10**14)):
        raise ArithmeticError("input")
    parts = [d.compress(data[:,:661]),d.compress(data[:,661:])]
    d.check(*parts)
    c = inv.cells(parts)
    with np.load(b.root/"2737_inverse.npz",allow_pickle=False) as f:
        if not np.array_equal(c,f["diagonal"]):
            raise ArithmeticError("diagonal")
        r = f["reciprocal"]
    if r.shape!=(128,81,17) or r.dtype!=np.int64:
        raise ArithmeticError("R")
    bound = np.empty(1,dtype=np.int64)
    worst = 0
    for a,z in zip(c,r):
        if inv.norm(a)>3*d.S or inv.norm(z)>32*d.S:
            raise ArithmeticError("norm")
        if inv.lib.product(a,*a.shape,z,*z.shape,bound):
            raise ArithmeticError("product")
        worst = max(worst,int(bound[0]))
    print(b.stamp(),"product",worst)
    if worst>46:
        raise ArithmeticError("defect")
    ellipse(r,F(8,5),25)
    ellipse(r.transpose(0,2,1),F(5),F(101,10))

if __name__=="__main__":
    inverse()
    b.ctx.prec = 192
    w = b.interp(224,b.lobatto(3584))
    m = abs(w).sum(1).max()
    if not m<4.41:
        raise ArithmeticError("Lebesgue bound")
    print(b.stamp(),"Lebesgue",(b.arb(float(m))+b.arb("1e-10"))/(b.arb(1)/32).cos_pi())
