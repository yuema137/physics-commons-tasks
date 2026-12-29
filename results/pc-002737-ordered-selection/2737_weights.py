from pathlib import Path
from flint import arb,arb_mat,ctx
import numpy as np

N = 40
root = Path(__file__).parent


def exact(a):
    x = np.array(a.tolist(),dtype=np.float64)
    for i,row in enumerate(a.tolist()):
        for j,v in enumerate(row):
            if not abs(v-arb(float(x[i,j])))<arb(2)**-52:
                raise ArithmeticError((i,j,v))
    return x


def weights():
    ctx.prec = 480
    n = N+3
    rows = []
    for j in range(n):
        if j==0:
            rows.append([1]+[0]*(n-1))
        elif j==1:
            rows.append([-1,2]+[0]*(n-2))
        else:
            x,y = rows[-1],rows[-2]
            rows.append([4*v-2*u-w for v,u,w in zip([0]+x,x,y)])
    dct = arb_mat([[((arb(2*j+1)*k)/(2*N)).cos_pi()*(1 if not k else 2)/N
                   for j in range(N)] for k in range(N)])
    bases = [[1],[-1,2],[1,-6,6],[-1,12,-30,20]]
    v = []
    for k,p in enumerate(bases):
        coeff = [[sum(r[i-l]*value for l,value in enumerate(p) if i>=l)
                  for i in range(n)] for r in rows[:N]]
        v.append(dct.transpose()*arb_mat(coeff)*arb(2*k+1).sqrt())
    mean = arb_mat([[1/arb(j+1)] for j in range(n)])
    low = exact(arb_mat([(a*mean).entries() for a in v]))
    log2 = arb(2).log()
    h = arb(0)
    alt = log2
    diag,edge = [],[]
    for k in range(n):
        h += 1/arb(k+1)
        alt = 1/arb(k+1)-alt
        diag.append(-h/(k+1))
        edge.append((log2-alt)/(k+1))
    ans = []
    for c in [diag,edge]:
        m = arb_mat([[(c[i]+c[j]-(arb(1)/(i+1)+arb(1)/(j+1))/(i+j+2))/(i+j+2)
                      +log2/((i+1)*(j+1)) for j in range(n)] for i in range(n)])
        z = []
        for u in v:
            a = u*m
            z.append([exact(a*b.transpose()) for b in v])
        ans.append(z)
    return exact(dct),low,np.array(ans)


if __name__=="__main__":
    d,l,w = weights()
    print(l.sum(1),w[:,0,0].sum((1,2)),np.max(abs(w).sum((3,4))))
    np.savez(root/"2737_weights.npz",dct=d,low=l,logs=w)
