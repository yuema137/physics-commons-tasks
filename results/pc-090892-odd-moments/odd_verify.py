"""Real tetrahedral moment certificates, Python with python-flint 0.9.0."""
import json
from math import comb
from pathlib import Path
from flint import arb, arb_mat, ctx

ctx.prec = 320
ROOT = Path(__file__).resolve().parent
DEN = 1 << 220


def require(ok):
    if not ok:
        raise ArithmeticError("certificate failed")


def seeds(n, indices):
    h = (n-1)//2
    weights = [arb(comb(n, i)).sqrt() for i in range(n+1)]
    cols = []
    for j in indices:
        s = (-1)**(h+(h-j)//2)
        scale = weights[j]*(2*s)/arb(1 << h)
        col = []
        prev, cur = 0, 1
        for i in range(n+1):
            if (i-j)%4 == 0:
                col.append(scale*cur/weights[i]+int(i == j))
            elif (i-j)%2 == 0:
                col.append(arb(0))
            prev, cur = cur, ((n-2*j)*cur-(n+1-i)*prev)//(i+1)
        cols.append(col)
    return arb_mat(cols).transpose()


def moments(n, r):
    rows = []
    for j in range(r):
        q = 2*j
        w = list(range((n//2)%2, n-q+1, 2))
        norm = comb((n+q+1)//2, q)*comb((n+q)//2, q)
        z = [arb(2*i+q-n)/(n-q) for i in w]
        u = [(arb(comb(i+q,q)*comb(n-i,q))/norm).sqrt() for i in w]
        v = [a*b for a,b in zip(u,z)]
        for k in range(1,2*(r-j)):
            if k%2:
                rows.append((j,v))
            u,v = v,[2*a*b-c for a,b,c in zip(z,v,u)]
    return rows


def evaluate(E, rows, x):
    f = (E*arb_mat([[a] for a in [arb(1)]+x])).entries()
    grad = []
    for j,w in rows:
        g = [arb(0)]*len(f)
        for i,a in enumerate(w):
            g[i] = g[i]+a*f[i+j]
            g[i+j] = g[i+j]+a*f[i]
        grad.append(g)
    G = arb_mat(grad)
    Q = G*arb_mat([[a] for a in f])/2
    J = (G*E).tolist()
    return f,Q,arb_mat([row[1:] for row in J])


def run(d, record):
    r = d//2
    n = 3*r*(r+1)+1
    m = r*(r+1)//2+1
    require(d == 2*r+1 and 41 <= d <= 61 and m <= 512)
    indices, center = record
    require(len(indices)==m and len(set(indices))==m)
    require(all(type(j) is int and 0<=j<=n and (j-n//2)%2==0 for j in indices))
    E = seeds(n, indices)
    rows = moments(n, r)
    require(len(rows)==m-1)
    require(len(center)==m-1 and all(type(a) is int and abs(a)<=2*DEN for a in center))
    x = [arb(a)/DEN for a in center]
    f,Q,J = evaluate(E,rows,x)
    require(sum(a*a for a in f)>arb(1)/16)
    require(all(abs(a)<arb(2)**-190 for a in Q.entries()))
    inverse = J.inv().tolist()
    require(all(sum(map(abs,row)) < arb(2)**70 for row in inverse))
    witness = sum(a*a*(arb(2*i-n)/n)**d for i,a in zip(range((n//2)%2,n+1,2),f))
    require(abs(witness)>arb(2)**-64)
    print("PASS",d,n,m,float(max(map(abs,Q.entries()))),float(max(sum(map(abs,row)) for row in inverse)),float(witness))


if __name__ == "__main__":
    records = json.loads((ROOT/"odd-centers.json").read_text())
    require(set(records) == {str(d) for d in range(41,62,2)})
    for d in range(41,62,2):
        run(d, records[str(d)])
