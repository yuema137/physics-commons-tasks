"""Exact integer certificates for the finite Galerkin equations."""
from fractions import Fraction as F
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import reverse_cuthill_mckee
from scipy.sparse.linalg import splu


def ceildiv(a,b): return -((-a)//b)


def integers(model, x, re, sign):
    dx=1<<44
    center=[round(float(t)*dx) for t in x]
    f=[0]*model.n
    jac=[{} for _ in range(model.n)]
    h=[0]*model.n
    hc=[0]*model.nv
    for i,j,c in model.lin:
        f[i]+=c*center[j]*dx
        jac[i][j]=jac[i].get(j,0)+c*dx
    for i,j,k,c0 in model.quad:
        c=c0*re
        f[i]+=c*center[j]*center[k]
        jac[i][j]=jac[i].get(j,0)+c*center[k]
        jac[i][k]=jac[i].get(k,0)+c*center[j]
        h[i]+=2*abs(c)
        if i<model.nv:
            hc[j]+=abs(c);hc[k]+=abs(c)
    f[-1]-=sign*4*model.den*dx*dx
    return center,dx,f,jac,h,hc


def root_certificate(model,x,re,sign):
    center,dx,f,jac,h,hc=integers(model,x,re,sign)
    dc=1<<40
    inv=splu(model.jacobian(np.array(center,dtype=float)/dx,re)).solve(np.eye(model.n))
    C=np.array([[round(float(t)*dc) for t in row] for row in inv],dtype=object)
    y=C@np.array(f,dtype=object)
    col=[[] for _ in range(model.n)]
    for i,row in enumerate(jac):
        for j,c in row.items():
            if c:col[j].append((i,c))
    denj=dc*model.den*dx
    enorm=np.zeros(model.n,dtype=object)
    for j,items in enumerate(col):
        val=sum((C[:,i]*c for i,c in items),np.zeros(model.n,dtype=object))
        val[j]-=denj
        enorm+=np.abs(val)
    curvature=np.abs(C)@np.array(h,dtype=object)
    deny=denj*dx
    for bits in (26,24,22,20,18,16):
        dr=1<<bits
        # |C f| + ||I-CJ|| r + |C| H r² < r, all coordinates.
        # Common denominator is dc * den * dx² * dr².
        lhs=np.abs(y)*dr*dr + enorm*dx*dr + curvature*dx*dx
        rhs=deny*dr
        if all(int(a)<rhs for a in lhs):
            radius=F(1,dr)
            q=max(F(int(v),denj)+F(int(w),dc*model.den)*radius for v,w in zip(enorm,curvature))
            return {'center':center,'dx':dx,'radius':radius,'contraction_bound':q,'jac':jac,'h':h,'hc':hc}
    raise ValueError('exact root enclosure failed')


class Interval:
    """Outward-rounded fixed-point intervals used by banded LDL^T."""
    bits=112
    scale=1<<bits
    def __init__(self,lo,hi=None):self.lo=int(lo);self.hi=int(lo if hi is None else hi)
    @classmethod
    def rational(cls,num,den=1):return cls(num*cls.scale//den,ceildiv(num*cls.scale,den))
    def __add__(self,o):return Interval(self.lo+o.lo,self.hi+o.hi)
    def __sub__(self,o):return Interval(self.lo-o.hi,self.hi-o.lo)
    def __mul__(self,o):
        v=[self.lo*o.lo,self.lo*o.hi,self.hi*o.lo,self.hi*o.hi]
        return Interval(min(v)//self.scale,ceildiv(max(v),self.scale))
    def __truediv__(self,o):
        if o.lo<=0<=o.hi:raise ValueError('interval pivot contains zero')
        v=[F(a*self.scale,b) for a in [self.lo,self.hi] for b in [o.lo,o.hi]]
        lo=min(v);hi=max(v)
        return Interval(lo.numerator//lo.denominator,ceildiv(hi.numerator,hi.denominator))


def energy_certificate(model,cert):
    """Positive symmetric Jacobian gives global uniqueness and energy attraction.

    The test is on all velocity coefficients, hence also holds on the
    divergence-free, zero-flux perturbation subspace. Pressure drops out.
    """
    n=model.nv;jac=cert['jac'];den=model.den*cert['dx']
    sym={}
    for i in range(n):
        for j in set(jac[i])|{i}:
            if j>=n:continue
            a,b=sorted((i,j))
            val=jac[a].get(b,0)+jac[b].get(a,0)
            if val:sym[a,b]=val
    rows=[a for a,b in sym]+[b for a,b in sym]
    cols=[b for a,b in sym]+[a for a,b in sym]
    pattern=coo_matrix((np.ones(len(rows)),(rows,cols)),shape=(n,n)).tocsr()
    perm=reverse_cuthill_mckee(pattern,symmetric_mode=True)
    unperm={int(p):i for i,p in enumerate(perm)}
    # Spectral-norm bound on the symmetric Jacobian change across the root box.
    delta=F(max(cert['h'][:n])+max(cert['hc']),2*model.den)*cert['radius']
    entries={}
    bandwidth=0
    for (a,b),v in sym.items():
        i,j=sorted((unperm[a],unperm[b]));entries[i,j]=Interval.rational(v,2*den)
        bandwidth=max(bandwidth,j-i)
    shift=Interval.rational(delta.numerator,delta.denominator)
    for i in range(n):entries[i,i]=entries.get((i,i),Interval(0))-shift
    # Banded interval LDL^T with exact outward rounding.
    L=[{} for _ in range(n)];D=[]
    for i in range(n):
        start=max(0,i-bandwidth)
        for j in range(start,i):
            z=entries.get((j,i),Interval(0))
            for k in range(max(0,i-bandwidth,j-bandwidth),j):
                if k in L[i] and k in L[j]:z=z-L[i][k]*L[j][k]*D[k]
            if z.lo or z.hi:L[i][j]=z/D[j]
        z=entries.get((i,i),Interval(0))
        for k,v in L[i].items():z=z-v*v*D[k]
        if z.lo<=0:raise ValueError('energy-stability certificate inconclusive')
        D.append(z)
    return {'positive_pivots':n,'minimum_pivot_lower':F(min(d.lo for d in D),Interval.scale),'bandwidth':bandwidth,'root_box_shift':delta}


def certify(model,re,sign):
    x=model.solve(re,sign)
    cert=root_certificate(model,x,re,sign)
    energy=energy_certificate(model,cert)
    g=F(cert['center'][-1],cert['dx'])
    lo=g-cert['radius'];hi=g+cert['radius']
    if sign<0:lo,hi=-hi,-lo
    if lo<=0:raise ValueError('positive dissipation not established')
    return {'gradient':(lo,hi),'root_radius':cert['radius'],'contraction_bound':cert['contraction_bound'],'energy':energy}
