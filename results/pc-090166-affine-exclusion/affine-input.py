"""Generate rigorous directed-edge data using the pinned task checker."""
from fractions import Fraction as Q
from hashlib import sha256
from math import isqrt
from pathlib import Path
import runpy

def require(ok):
    if not ok:
        raise ValueError("data or enclosure failure")

for file, digest in [
    ("mono-check.py","12f6fe937ecda4ba686c4144f49d7131f47a3b1b7f5f27d16858e1ef42a29392"),
    ("gran112.json","81b91c4ebed85510419610bf62c993c81c066a171677ee6911cf2fe2c3c8939b"),
    ("mik112.json","adc141c196433bc3629e42d5fbcbda865d2210bd2e80bcdf5f4780f208ab34d4")]:
    require(sha256(Path(file).read_bytes()).hexdigest() == digest)

m = runpy.run_path("mono-check.py")
S = 1 << 28

def unit(v):
    # Squared norm floor on a grid of step 2^-160, followed by integer sqrt.
    d = isqrt(int(sum(x*x for x in v) * (1 << 160)))
    require(d >= 1 << 60)
    return [int(x * (1 << 80) * S / d) for x in v]

def graph(points, edges):
    print(len(points), len(edges))
    for i,j in sorted(edges):
        x = unit(points[i])
        y = unit([b-a for a,b in zip(points[i],points[j])])
        h = [a*b//S for a,b in zip(x,y)]
        for k in range(3):
            l = (k+1)%3
            h.append((x[k]*y[l]+x[l]*y[k])//S)
        print(i,j,*h)

for file in ("gran112.json","mik112.json"):
    kind, rows = m["read_submission"](file)
    require(kind=="halfspaces" and len(rows)==112)
    for k in range(112):
        cx = m["build_certified_complex"](kind, rows[:k]+rows[k+1:], m["Budget"]())
        enc = m["centroid_enclosure"](cx,128)
        c = [lo for lo,hi in enc["box"]]
        require(all(hi-lo < Q(1,1<<90) for lo,hi in enc["box"]))
        V = [[Q(x,v[3])-a for x,a in zip(v,c)] for v in cx.verts]
        F = []
        E = {}
        for i,(a,b,face) in enumerate(cx.faces):
            d = b-sum(x*y for x,y in zip(a,c))
            require(d>0 and sum(x*x for x in a)<4*d*d)
            F.append([Q(x)/d for x in a])
            for v,w in zip(face,face[1:]+face[:1]):
                require((v,w) not in E)
                E[v,w]=i
        require(len(F)==111 and len(E)==2*(len(V)+len(F)-2))
        graph(V,E)
        graph(F,[(i,E[w,v]) for (v,w),i in E.items()])
