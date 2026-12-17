"""Exact finite certificates for uniform-coupling periodic planar Ising graphs.
No floating point is used to decide geometry, root intervals, or temperature bounds.
"""
from fractions import Fraction as Q
from math import gcd, isqrt
from time import monotonic
import json
import re

class Invalid(ValueError): pass
class Exhausted(RuntimeError): pass

class Budget:
    def __init__(self, work=5000000, seconds=120):
        self.work, self.seconds, self.start, self.used = work, seconds, monotonic(), 0
    def tick(self, n=1):
        self.used += n
        if self.used > self.work or monotonic()-self.start > self.seconds:
            raise Exhausted("arithmetic work or elapsed-time budget exhausted")


def integer(x):
    if type(x) is not int: raise Invalid("integer required")
    if x.bit_length()>8192: raise Exhausted("integer exceeds arithmetic budget")
    return x


def rational(x):
    if type(x) is not str: raise Invalid("rational values must be strings")
    if len(x)>2500: raise Exhausted("rational token exceeds arithmetic budget")
    if re.fullmatch(r"[+-]?(?:[0-9]+(?:/[0-9]+)?|[0-9]+\.[0-9]*|\.[0-9]+)",x) is None:
        raise Invalid("rational must be a fraction or finite decimal, without exponent notation")
    try: y=Q(x)
    except (ValueError, ZeroDivisionError): raise Invalid("invalid rational")
    if max(y.numerator.bit_length(),y.denominator.bit_length())>8192:
        raise Exhausted("rational exceeds arithmetic budget")
    return y


def point(x):
    if not isinstance(x,list) or len(x)!=2: raise Invalid("point must have two entries")
    return tuple(map(rational,x))


def add(a,b): return a[0]+b[0],a[1]+b[1]
def sub(a,b): return a[0]-b[0],a[1]-b[1]
def neg(a): return -a[0],-a[1]
def cross(a,b): return a[0]*b[1]-a[1]*b[0]
def orient(a,b,c): return cross(sub(b,a),sub(c,a))
def floor(x): return x.numerator//x.denominator
def ceil(x): return -floor(-x)
def on_segment(p,a,b):
    return orient(a,b,p)==0 and all(min(a[i],b[i])<=p[i]<=max(a[i],b[i]) for i in (0,1))


def segment_meeting(a,b,c,d):
    """None for disjoint, a point for one-point intersection, 'overlap' otherwise."""
    oa,ob,oc,od=orient(a,b,c),orient(a,b,d),orient(c,d,a),orient(c,d,b)
    if oa==ob==oc==od==0:
        hits=set(p for p in (a,b,c,d) if on_segment(p,a,b) and on_segment(p,c,d))
        if not hits: return None
        if len(hits)==1: return next(iter(hits))
        return "overlap"
    if oa*ob>0 or oc*od>0: return None
    for p in (a,b,c,d):
        if on_segment(p,a,b) and on_segment(p,c,d): return p
    if oa*ob<0 and oc*od<0: return "crossing"
    return None


def parse(data):
    if not isinstance(data,dict) or type(data.get("schema")) is not int or data.get("schema")!=1: raise Invalid("schema must be 1")
    q=integer(data.get("q_budget"))
    if q<6: raise Invalid("q_budget must be at least 6")
    vv=data.get("vertices"); ee=data.get("edges")
    if not isinstance(vv,list) or not vv or not isinstance(ee,list) or not ee:
        raise Invalid("nonempty vertices and edges arrays required")
    vertices=list(map(point,vv))
    if any(not(0<=a<1 and 0<=b<1) for a,b in vertices):
        raise Invalid("vertices must be in the half-open unit square")
    if len(set(vertices))!=len(vertices): raise Invalid("coincident vertex orbits")
    edges=[]; seen=set(); degrees=[0]*len(vertices)
    for e in ee:
        if not isinstance(e,dict): raise Invalid("edge must be an object")
        u,v=integer(e.get("u")),integer(e.get("v"))
        if not(0<=u<len(vertices) and 0<=v<len(vertices)): raise Invalid("invalid vertex index")
        s=e.get("shift")
        if not isinstance(s,list) or len(s)!=2: raise Invalid("edge shift must be an integer pair")
        s=tuple(map(integer,s))
        if u==v and s==(0,0): raise Invalid("physical self-loop")
        key=min((u,v,*s),(v,u,-s[0],-s[1]))
        if key in seen: raise Invalid("physical repeated bond")
        seen.add(key)
        bends=e.get("bends",[])
        if not isinstance(bends,list): raise Invalid("bends must be an array")
        path=[vertices[u],*map(point,bends),add(vertices[v],s)]
        if any(a==b for a,b in zip(path,path[1:])): raise Invalid("zero-length segment")
        edges.append((u,v,s,path)); degrees[u]+=1; degrees[v]+=1
    if max(degrees)>q: raise Invalid("actual maximum degree exceeds q_budget")
    return vertices,edges,degrees,q


def topology(vertices,edges,budget):
    n=len(vertices); adj=[[] for _ in vertices]
    for i,(u,v,s,p) in enumerate(edges):
        adj[u].append((v,s,i)); adj[v].append((u,neg(s),i))
    potentials=[None]*n; potentials[0]=(0,0); queue=[0]; tree=set()
    for u in queue:
        for v,s,i in adj[u]:
            budget.tick()
            if potentials[v] is None:
                potentials[v]=add(potentials[u],s); queue.append(v); tree.add(i)
    if len(queue)!=n: raise Invalid("quotient graph disconnected")
    cycles=[sub(add(potentials[u],s),potentials[v]) for u,v,s,p in edges]
    detgcd=0
    for i,a in enumerate(cycles):
        for b in cycles[:i]:
            budget.tick(); detgcd=gcd(detgcd,abs(cross(a,b)))
    if detgcd!=1: raise Invalid("infinite periodic graph disconnected (cycle-shift lattice is not Z^2)")
    return adj,tree


def geometry(vertices,edges,budget):
    # A segment endpoint has a physical-node label only at the ends of its edge.
    segments=[]
    for ei,(u,v,s,p) in enumerate(edges):
        for k,(a,b) in enumerate(zip(p,p[1:])):
            labels=[(u,(0,0)) if k==0 else None,(v,s) if k==len(p)-2 else None]
            segments.append((ei,k,a,b,labels))
    for ii,(ei,ki,a,b,la) in enumerate(segments):
        for ej,kj,c,d,lb in segments[ii:]:
            ranges=[]
            for z in (0,1):
                lo=ceil(min(a[z],b[z])-max(c[z],d[z]))
                hi=floor(max(a[z],b[z])-min(c[z],d[z]))
                ranges.append((lo,hi))
            count=max(0,ranges[0][1]-ranges[0][0]+1)*max(0,ranges[1][1]-ranges[1][0]+1)
            if count>budget.work-budget.used: raise Exhausted("periodic intersection work budget exhausted")
            for dx in range(ranges[0][0],ranges[0][1]+1):
                for dy in range(ranges[1][0],ranges[1][1]+1):
                    budget.tick(); shift=(dx,dy)
                    if ei==ej and ki==kj and shift==(0,0): continue
                    cc,dd=add(c,shift),add(d,shift)
                    meeting=segment_meeting(a,b,cc,dd)
                    if meeting is None: continue
                    allowed=False
                    if isinstance(meeting,tuple):
                        # Adjacent segments of the same translated physical edge may join at a bend.
                        if ei==ej and shift==(0,0) and abs(ki-kj)==1:
                            allowed=True
                        for za,p in enumerate((a,b)):
                            for zb,r in enumerate((cc,dd)):
                                if meeting==p==r and la[za] is not None and lb[zb] is not None:
                                    nl,sl=la[za]; nr,sr=lb[zb]
                                    if nl==nr and sl==add(sr,shift): allowed=True
                    if not allowed: raise Invalid("periodic edges intersect away from their common physical endpoint")
    return faces(vertices,edges,budget)


def faces(vertices,edges,budget):
    from functools import cmp_to_key
    darts=[]; around=[[] for _ in vertices]
    for ei,(u,v,s,p) in enumerate(edges):
        # (source, target, integer shift, path in the source vertex's cell)
        darts.append((u,v,s,p)); around[u].append(2*ei)
        reverse=[sub(z,s) for z in reversed(p)]
        darts.append((v,u,neg(s),reverse)); around[v].append(2*ei+1)
    def compare(i,j):
        a=sub(darts[i][3][1],darts[i][3][0]); b=sub(darts[j][3][1],darts[j][3][0])
        ha=0 if a[1]>0 or (a[1]==0 and a[0]>0) else 1
        hb=0 if b[1]>0 or (b[1]==0 and b[0]>0) else 1
        if ha!=hb: return -1 if ha<hb else 1
        c=cross(a,b)
        return -1 if c>0 else 1 if c<0 else 0
    successor={}
    for a in around:
        a.sort(key=cmp_to_key(compare))
        for k,d in enumerate(a): successor[d^1]=a[(k-1)%len(a)]
    seen=set(); result=[]
    for start in range(len(darts)):
        if start in seen: continue
        d=start; shift=(0,0); polygon=[]; labels=[]; orbit=[]
        while d not in seen:
            budget.tick(); seen.add(d); orbit.append(d)
            u,v,s,p=darts[d]
            labels.append((u,*shift)); polygon.extend(add(z,shift) for z in p[:-1])
            shift=add(shift,s); d=successor[d]
        if d!=start: raise Invalid("face permutation invalid")
        if shift!=(0,0): raise Invalid("unbounded face lift")
        area=sum(cross(a,b) for a,b in zip(polygon,polygon[1:]+polygon[:1]))
        if area<=0: raise Invalid("face must bound a positive-area disk")
        result.append({"darts":orbit,"twice_area":str(area),"winding":list(shift)})
    if len(vertices)-len(edges)+len(result)!=0: raise Invalid("noncellular torus embedding")
    return result


def cycle_basis(vertices,edges,adj,tree,budget):
    tadj=[[] for _ in vertices]
    for ei in tree:
        u,v,s,p=edges[ei]; tadj[u].append((v,ei)); tadj[v].append((u,ei))
    result=[]
    for ei,(u,v,s,p) in enumerate(edges):
        if ei in tree: continue
        prev={u:None}; queue=[u]
        for a in queue:
            if a==v: break
            for b,ej in tadj[a]:
                budget.tick()
                if b not in prev: prev[b]=(a,ej); queue.append(b)
        bits=1<<ei; a=v
        while a!=u:
            a,ej=prev[a]; bits^=1<<ej
        result.append(bits)
    return result


def reduce_series(vertices,edges,budget):
    """Exact elimination of degree-one and degree-two even-subgraph constraints.

    A virtual edge of length L carries monomial x**L and its original winding
    parity. Two edges at a degree-two node must both be selected or neither;
    replace them by their product. A dangling edge cannot be selected.
    Parallel virtual edges are retained, not treated as repeated physical bonds.
    """
    active={i:(u,v,(s[0]&1)|((s[1]&1)<<1),1) for i,(u,v,s,p) in enumerate(edges)}
    incident=[set() for _ in vertices]
    for i,(u,v,h,l) in active.items(): incident[u].add(i); incident[v].add(i)
    def degree(v): return sum(2 if active[i][0]==active[i][1] else 1 for i in incident[v])
    queue=list(range(len(vertices))); next_id=len(active); eliminated=0
    for v in queue:
        budget.tick()
        deg=degree(v)
        if deg==1:
            i=next(iter(incident[v]));a,b,h,l=active.pop(i)
            incident[a].remove(i);incident[b].discard(i)
            queue.append(b if a==v else a);eliminated+=1
        elif deg==2 and len(incident[v])==2:
            i,j=incident[v];e1,e2=active.pop(i),active.pop(j)
            a=e1[1] if e1[0]==v else e1[0];b=e2[1] if e2[0]==v else e2[0]
            for z in set(e1[:2]):incident[z].discard(i)
            for z in set(e2[:2]):incident[z].discard(j)
            active[next_id]=(a,b,e1[2]^e2[2],e1[3]+e2[3])
            incident[a].add(next_id);incident[b].add(next_id);next_id+=1
            queue.extend((a,b));eliminated+=1
    return list(active.values()),eliminated


def elimination_order(n,virtual):
    """Greedy small-frontier vertex order. Any order yields the same polynomial;
    the order only controls the size of the dynamic-programming frontier."""
    nbr=[set() for _ in range(n)]
    for u,v,h,l in virtual:
        if u!=v: nbr[u].add(v); nbr[v].add(u)
    present=sorted(set(z for e in virtual for z in e[:2]))
    placed=set(); open_=set(); order=[]
    remaining=set(present)
    while remaining:
        best=None
        pool=[v for v in remaining if nbr[v]&placed] or [min(remaining)]
        for v in sorted(pool):
            after=set(z for z in open_ if (nbr[z]-placed-{v}))
            if nbr[v]-placed-{v}: after.add(v)
            key=(len(after),-len(nbr[v]&placed),v)
            if best is None or key<best[0]: best=(key,v,after)
        _,v,after=best
        placed.add(v); remaining.discard(v); order.append(v); open_=after
    return {v:i for i,v in enumerate(order)}


def critical_polynomial(vertices,edges,adj,tree,budget):
    virtual,eliminated=reduce_series(vertices,edges,budget)
    # Frontier dynamic programming. A state records current vertex parities and
    # winding parity; its value is the generating polynomial in the number of
    # selected original bonds. Forget a vertex exactly when its final incident
    # edge has been processed, requiring even parity. The edge order is a
    # performance choice only. This is generic graph algebra, not a detector for
    # any lattice family.
    pos=elimination_order(len(vertices),virtual)
    order=sorted(virtual,key=lambda e:(max(pos[e[0]],pos[e[1]]),min(pos[e[0]],pos[e[1]]),e[2],e[3]))
    last={}
    for i,(u,v,h,l) in enumerate(order):last[u]=i;last[v]=i
    ending={}
    for v,i in last.items():ending[i]=ending.get(i,0)|(1<<v)
    states={(0,0):[1]};peak=1;visits=0
    for i,(u,v,h,l) in enumerate(order):
        toggle=(1<<u)^(1<<v);finished=ending[i] if i in ending else 0;following={}
        for (parity,winding),poly in states.items():
            budget.tick(1+len(poly)//64);visits+=1
            for pp,hh,shift in ((parity,winding,0),(parity^toggle,winding^h,l)):
                if pp&finished:continue
                key=(pp,hh);target=following.get(key)
                if target is None:
                    following[key]=[0]*shift+poly
                    if len(following)>1000000:raise Exhausted("frontier state memory budget exhausted")
                else:
                    need=len(poly)+shift
                    if len(target)<need:target.extend([0]*(need-len(target)))
                    for k,c in enumerate(poly):
                        if c:target[k+shift]+=c
        states=following;peak=max(peak,len(states))
    coeff=[0]*(len(edges)+1)
    for (parity,h),poly in states.items():
        if parity:raise Invalid("unfinished even-subgraph parity constraint")
        for l,count in enumerate(poly):
            coeff[l]+=count if h==0 else -count
    while coeff[-1]==0:coeff.pop()
    return coeff,{"algorithm":"degree-one/two elimination and frontier parity dynamic programming",
                  "virtual_edges":len(virtual),"eliminated_vertices":eliminated,
                  "state_visits":visits,"peak_states":peak}


def poly_sign(coeff,x,budget):
    budget.tick(len(coeff))
    n,d=x.numerator,x.denominator
    acc=coeff[-1]; dpow=d
    for c in reversed(coeff[:-1]):
        acc=acc*n+c*dpow; dpow*=d
    return (acc>0)-(acc<0)


def root_interval(coeff,bits,budget):
    a,b=Q(0),Q(1)
    if poly_sign(coeff,a,budget)!=1 or poly_sign(coeff,b,budget)!=-1:
        raise Invalid("critical polynomial does not satisfy endpoint signs")
    for _ in range(bits):
        mid=(a+b)/2; sign=poly_sign(coeff,mid,budget)
        if sign==0: return mid,mid
        if sign>0: a=mid
        else: b=mid
    if not(0<a<=b<1): raise Exhausted("precision insufficient to separate root from endpoint")
    return a,b


def refine_interval(coeff,a,b,bits,budget):
    """Continue exact bisection of a sign-changing bracket [a,b] (P(a)>0>P(b))."""
    if a==b: return a,b
    for _ in range(bits):
        mid=(a+b)/2; sign=poly_sign(coeff,mid,budget)
        if sign==0: return mid,mid
        if sign>0: a=mid
        else: b=mid
    return a,b


def _trim(p):
    while p and p[-1]==0: p.pop()
    return p


def _divmod_rational(a,b,budget):
    a=[Q(x) for x in a]; quotient=[Q(0)]*max(len(a)-len(b)+1,1)
    while len(a)>=len(b) and a:
        budget.tick(len(b))
        c=a[-1]/b[-1]; k=len(a)-len(b); quotient[k]=c
        for i,x in enumerate(b): a[i+k]-=c*x
        _trim(a)
    return _trim(quotient),a


def _primitive(p,keep_sign=False):
    """Scale a rational polynomial to a primitive integer polynomial. Unless
    keep_sign, the leading coefficient is made positive; with keep_sign only a
    positive factor is used, as required inside a Sturm sequence."""
    den=1
    for c in p: den=den*Q(c).denominator//gcd(den,Q(c).denominator)
    ints=[int(Q(c)*den) for c in p]; g=0
    for c in ints: g=gcd(g,abs(c))
    if g==0: return []
    if ints[-1]<0 and not keep_sign: g=-g
    return [c//g for c in ints]


def poly_gcd(a,b,budget):
    """Greatest common divisor over Q, returned as a primitive integer polynomial."""
    a,b=_primitive(_trim(list(a))),_primitive(_trim(list(b)))
    while b:
        _,r=_divmod_rational(a,b,budget)
        a,b=b,_primitive(r)
        if max(abs(c).bit_length() for c in a)>2000000:
            raise Exhausted("polynomial gcd arithmetic budget exhausted")
    return a


def _derivative(p): return [k*c for k,c in enumerate(p)][1:]


def has_root_in_closed_interval(p,lo,hi,budget):
    """Whether p has a real root in [lo,hi], decided by an exact Sturm sequence."""
    p=_primitive(_trim(list(p)))
    if len(p)<=1: return False
    if poly_sign(p,lo,budget)==0 or poly_sign(p,hi,budget)==0: return True
    if lo==hi: return False
    seq=[p,_primitive(_derivative(p),True)]
    while len(seq[-1])>1:
        _,r=_divmod_rational(seq[-2],seq[-1],budget)
        if not r: break
        seq.append([-c for c in _primitive(r,True)])
    def changes(x):
        signs=[s for s in (poly_sign(f,x,budget) for f in seq) if s]
        return sum(1 for s,t in zip(signs,signs[1:]) if s!=t)
    # Neither endpoint is a root: Sturm's theorem counts distinct roots in (lo,hi).
    return changes(lo)-changes(hi)>0


def compare_critical_roots(pc,ic,pr,ir,budget,max_bits=8192):
    """Exact order of the critical roots of two critical polynomials.

    pc, pr: integer critical polynomials; ic, ir: isolating intervals [a,b] of
    their critical roots in (0,1), with P(a)>0>P(b) or a==b a root.
    By Cimasoni and Duminil-Copin each critical polynomial has exactly one root
    in (0,1). Different polynomials can share it, e.g. any supercell of the same
    network; its polynomial is a multiple of the primitive cell polynomial.
    Returns 'equal', 'strictly_above' (candidate root smaller, temperature
    higher) or 'strictly_below'.
    """
    a,b=map(Q,ic); c,d=map(Q,ir)
    if not(0<a<=b<1 and 0<c<=d<1): raise Invalid("critical-weight interval outside (0,1)")
    if list(pc)==list(pr): return "equal"
    common=None; bits=0
    while True:
        if b<c: return "strictly_above"
        if a>d: return "strictly_below"
        if common is None: common=poly_gcd(pc,pr,budget)
        lo,hi=max(a,c),min(b,d)
        # A common root inside both isolating intervals is the unique critical
        # root of each polynomial, so the two critical points coincide.
        if len(common)>1 and has_root_in_closed_interval(common,lo,hi,budget):
            return "equal"
        if bits>=max_bits:
            raise Exhausted("critical roots not separated within the precision budget")
        a,b=refine_interval(pc,a,b,64,budget); c,d=refine_interval(pr,c,d,64,budget); bits+=64


def atanh_interval(x,bits,budget):
    if not(0<x<1): raise Invalid("atanh argument outside (0,1)")
    # Positive series and explicit geometric majorant for the remaining terms.
    s=Q(0); power=x; n=0; xx=x*x; eps=Q(1,1<<bits)
    while True:
        budget.tick(); s+=power/(2*n+1); n+=1; power*=xx
        tail=power/((2*n+1)*(1-xx))
        if tail<eps: return s,s+tail
        if max(s.numerator.bit_length(),s.denominator.bit_length())>2000000:
            raise Exhausted("transcendental arithmetic budget exhausted")


def dyadic_enclose(lo,hi,bits):
    den=1<<bits
    return Q(floor(lo*den),den),Q(ceil(hi*den),den)


def decimal_interval(lo,hi,digits=20):
    den=10**digits
    def text(n):
        return str(n//den)+"."+str(n%den).zfill(digits)
    return [text(floor(lo*den)),text(ceil(hi*den))]


def temperature_interval(a,b,bits,budget):
    alo,ahi=atanh_interval(a,bits,budget)
    blo,bhi=atanh_interval(b,bits,budget)
    return dyadic_enclose(1/bhi,1/alo,bits)


def sqrt_interval(x,bits):
    den=1<<bits; k=isqrt((x.numerator*den*den)//x.denominator)
    lo=Q(k,den)
    return lo,lo if lo*lo==x else Q(k+1,den)


def baseline(q,bits,budget):
    # Certified interval evaluation of the dyadic Apollonian construction.
    sl,su=sqrt_interval(Q(3),bits+24)
    lo,hi=2-su,2-sl
    n=0; degree=6
    while degree*2<=q:
        # Interval arithmetic for g(t)=2t/(1+t+sqrt(1+6t-7t^2)).
        rl=1+6*lo-7*hi*hi; ru=1+6*hi-7*lo*lo
        if rl<=0: raise Exhausted("baseline interval requires more precision")
        dl,du=sqrt_interval(rl,bits+24)[0],sqrt_interval(ru,bits+24)[1]
        lo,hi=dyadic_enclose(2*lo/(1+hi+du),2*hi/(1+lo+dl),bits+24)
        degree*=2; n+=1; budget.tick()
    tl,tu=temperature_interval(lo,hi,bits+16,budget)
    return {"name":"triangular-base Apollonian construction", "degree":degree,"iterations":n,
            "theta_interval":list(map(str,(tl,tu))),"scope":"named attainable baseline, not a claim of best-known performance at every q"},(lo,hi)


def verify(data,budget=None):
    budget=budget or Budget()
    vertices,edges,degrees,q=parse(data)
    bits=integer(data.get("precision_bits",80))
    if not 32<=bits<=1024: raise Invalid("precision_bits must be between 32 and 1024")
    adj,tree=topology(vertices,edges,budget)
    ff=geometry(vertices,edges,budget)
    coeff,computation=critical_polynomial(vertices,edges,adj,tree,budget)
    a,b=root_interval(coeff,bits,budget)
    tl,tu=temperature_interval(a,b,bits+16,budget)
    return {"status":"verified","valid":True,"q_budget":q,"actual_max_degree":max(degrees),
            "vertex_orbits":len(vertices),"edge_orbits":len(edges),"face_orbits":len(ff),
            "faces":ff,"polynomial_computation":computation,"critical_polynomial":coeff,
            "critical_weight_interval":list(map(str,(a,b))),
            "theta_interval":list(map(str,(tl,tu))),"theta_decimal_interval":decimal_interval(tl,tu),
            "work_used":budget.used}
