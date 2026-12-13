"""Rational P2/P1 Galerkin model on a periodic pixel channel.

All element coefficients are integrated symbolically over rational triangles.
The numerical root finder is separate from the exact certificate.
"""
from collections import defaultdict, deque
from fractions import Fraction as F
from functools import lru_cache
from math import factorial, lcm
import numpy as np
from scipy.sparse import coo_matrix, csc_matrix
from scipy.sparse.linalg import splu


def add(a, b):
    out = dict(a)
    for key, val in b.items(): out[key] = out.get(key, F(0)) + val
    return {key: val for key, val in out.items() if val}


def mul(a, b):
    out = defaultdict(F)
    for x, v in a.items():
        for y, w in b.items(): out[tuple(x[i]+y[i] for i in range(3))] += v*w
    return dict(out)


def integrate(p, area):
    return sum((v*2*area*F(factorial(a)*factorial(b)*factorial(c), factorial(a+b+c+2))
                for (a,b,c),v in p.items()), F(0))


LAMBDA = [{tuple(int(i == j) for i in range(3)): F(1)} for j in range(3)]
N = [add({k: 2*v for k,v in mul(p,p).items()}, {k:-v for k,v in p.items()}) for p in LAMBDA]
N += [{k:4*v for k,v in mul(LAMBDA[a],LAMBDA[b]).items()} for a,b in [(0,1),(1,2),(2,0)]]


@lru_cache(maxsize=64)
def element(xy):
    x0,y0,x1,y1,x2,y2 = map(F,xy)
    det=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
    if det <= 0: raise ValueError('triangle orientation')
    area=det/2
    grads=[((y1-y2)/det,(x2-x1)/det),((y2-y0)/det,(x0-x2)/det),((y0-y1)/det,(x1-x0)/det)]
    dn=[]
    for p in N:
        pd=[]
        for d in range(2):
            terms=defaultdict(F)
            for key,val in p.items():
                for k in range(3):
                    if key[k]:
                        new=list(key);new[k]-=1
                        terms[tuple(new)] += val*key[k]*grads[k][d]
            pd.append(dict(terms))
        dn.append(pd)
    stiff=[[sum((integrate(mul(dn[a][d],dn[b][d]),area) for d in range(2)),F(0)) for b in range(6)] for a in range(6)]
    div=[[[integrate(mul(LAMBDA[a],dn[b][d]),area) for d in range(2)] for b in range(6)] for a in range(3)]
    load=[integrate(p,area) for p in N]
    conv=[]
    for a in range(6):
        for b in range(6):
            for c in range(6):
                for d in range(2):
                    v=(integrate(mul(mul(N[a],N[b]),dn[c][d]),area)-integrate(mul(mul(N[a],N[c]),dn[b][d]),area))/2
                    if v: conv.append((a,b,c,d,v))
    return stiff,div,load,conv


def mesh(mask, refine=1):
    """Physical box [0,4] x [0,2], streamwise periodic.
    Input rows are bottom-to-top; one cell is split into four triangles.
    """
    if type(refine) is not int or refine not in (1,2,3): raise ValueError('refinement')
    if not isinstance(mask,list) or len(mask)!=4 or any(type(r) is not str or len(r)!=8 or set(r)-{'.','#'} for r in mask):
        raise ValueError('mask must contain four eight-character rows of . and #, bottom first')
    fluid={(i,j) for j,row in enumerate(mask) for i,ch in enumerate(row) if ch=='.'}
    if any((i,j) not in fluid for i in (0,7) for j in range(4)):
        raise ValueError('first and last pixel columns must be fluid')
    if len(fluid)<20: raise ValueError('at least twenty fluid pixels required')
    seen={(0,0)};todo=deque(seen);lift={(0,0):0};winding=False
    while todo:
        i,j=todo.popleft()
        for p,step in [(((i-1)%8,j),-1),(((i+1)%8,j),1),((i,j-1),0),((i,j+1),0)]:
            if p not in fluid:continue
            new=lift[i,j]+step
            if p not in seen:seen.add(p);todo.append(p);lift[p]=new
            elif lift[p]!=new:winding=True
    if seen!=fluid:raise ValueError('fluid must be connected across the periodic channel')
    if not winding:raise ValueError('fluid needs a through-path winding around the streamwise period')
    nx,ny=8*refine,4*refine
    fine={(i*refine+a,j*refine+b) for i,j in fluid for a in range(refine) for b in range(refine)}
    tris=[]
    for i,j in sorted(fine):
        a=(4*i,4*j);b=(4*i+4,4*j);c=(4*i+4,4*j+4);d=(4*i,4*j+4);m=(4*i+2,4*j+2)
        tris += [(a,b,m),(b,c,m),(c,d,m),(d,a,m)]
    canonical=lambda p:(p[0]%(4*nx),p[1])
    def nodes(tri):
        a,b,c=tri
        return [canonical(p) for p in (a,b,c,((a[0]+b[0])//2,(a[1]+b[1])//2),((b[0]+c[0])//2,(b[1]+c[1])//2),((c[0]+a[0])//2,(c[1]+a[1])//2))]
    # Wall edges include both faces of every solid pixel and top/bottom.
    walls=set()
    for i,j in fine:
        for other,a,b in [((i,j-1),(4*i,4*j),(4*i+4,4*j)),((i,j+1),(4*i,4*j+4),(4*i+4,4*j+4)),(((i-1)%nx,j),(4*i,4*j),(4*i,4*j+4)),(((i+1)%nx,j),(4*i+4,4*j),(4*i+4,4*j+4))]:
            if other not in fine:
                walls.update(canonical(p) for p in [a,b,((a[0]+b[0])//2,(a[1]+b[1])//2)])
    vnodes=sorted({p for tri in tris for p in nodes(tri)}-walls)
    pnodes=sorted({canonical(p) for tri in tris for p in tri})
    # Remove a single pressure gauge and its redundant divergence equation.
    return tris,nodes,{p:i for i,p in enumerate(vnodes)},{p:i for i,p in enumerate(pnodes[1:])},nx


class Model:
    def __init__(self,mask,refine=1):
        tris,nodes,vid,pid,nx=mesh(mask,refine)
        self.mask=mask;self.refine=refine;self.velocity_nodes=sorted(vid);self.nv=2*len(vid);self.np=len(pid);self.n=self.nv+self.np+1;self.g=self.n-1
        linear=defaultdict(F);quad=defaultdict(F)
        for tri in tris:
            nd=nodes(tri);v=[vid.get(p) for p in nd];p=[pid.get(q) for q in nd[:3]]
            # Translate to element origin so the element cache has only four shapes.
            ox,oy=tri[0];xy=tuple(F(z-o,8*refine) for point in tri for z,o in zip(point,(ox,oy)))
            K,B,load,W=element(xy)
            for a,ia in enumerate(v):
                if ia is None:continue
                for alpha in range(2):
                    row=2*ia+alpha
                    for b,ib in enumerate(v):
                        if ib is not None:linear[row,2*ib+alpha]+=K[a][b]
                    for q,iq in enumerate(p):
                        if iq is not None:
                            linear[row,self.nv+iq]-=B[q][a][alpha]
                            linear[self.nv+iq,row]+=B[q][a][alpha]
                linear[2*ia,self.g]-=load[a]
                linear[self.g,2*ia]+=load[a]
            for a,b,c,d,value in W:
                if v[a] is None or v[b] is None or v[c] is None:continue
                adv=2*v[a]+d
                for alpha in range(2):
                    row=2*v[b]+alpha;trial=2*v[c]+alpha
                    u,w=sorted((adv,trial));quad[row,u,w]+=value
        linear={k:v for k,v in linear.items() if v};quad={k:v for k,v in quad.items() if v}
        self.den=lcm(*(v.denominator for v in list(linear.values())+list(quad.values())))
        self.lin=[(i,j,int(v*self.den)) for (i,j),v in sorted(linear.items())]
        self.quad=[(i,j,k,int(v*self.den)) for (i,j,k),v in sorted(quad.items())]
        self.li=np.array([x[0] for x in self.lin]);self.lj=np.array([x[1] for x in self.lin]);self.lv=np.array([x[2]/self.den for x in self.lin])
        self.qi=np.array([x[0] for x in self.quad]);self.qj=np.array([x[1] for x in self.quad]);self.qk=np.array([x[2] for x in self.quad]);self.qv=np.array([x[3]/self.den for x in self.quad])
        self.A=coo_matrix((self.lv,(self.li,self.lj)),shape=(self.n,self.n)).tocsc()

    def residual(self,x,re,sign):
        out=self.A@x
        out+=np.bincount(self.qi,weights=re*self.qv*x[self.qj]*x[self.qk],minlength=self.n)
        out[-1]-=sign*4 # Integral ux = Q * L, Q=1.
        return out

    def jacobian(self,x,re):
        return self.A+coo_matrix((np.r_[re*self.qv*x[self.qk],re*self.qv*x[self.qj]],(np.r_[self.qi,self.qi],np.r_[self.qj,self.qk])),shape=(self.n,self.n)).tocsc()

    def solve(self,re,sign):
        x=splu(self.A).solve(np.r_[np.zeros(self.n-1),sign*4.])
        for r in np.linspace(0,re,max(2,int(re/5)+1))[1:]:
            for _ in range(35):
                f=self.residual(x,r,sign)
                if np.max(np.abs(f))<2e-11:break
                step=splu(self.jacobian(x,r)).solve(f)
                norm=np.linalg.norm(f)
                for shrink in range(12):
                    candidate=x-step*(.5**shrink)
                    if np.linalg.norm(self.residual(candidate,r,sign))<norm:
                        x=candidate;break
                else:raise ValueError('continuation line search failed')
            else:raise ValueError('continuation Newton did not converge')
        if np.max(np.abs(self.residual(x,re,sign)))>1e-9:raise ValueError('large numerical residual')
        return x
