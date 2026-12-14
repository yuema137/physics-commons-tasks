"""Guaranteed CR lower enclosure for the unrestricted modified cell form.

Matrix entries are assembled rationally. An optional binary64 interval LDL
accelerator verifies their inertia; the exact Fraction fallback needs no compiler.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import struct
import subprocess
import time
from exact import Invalid, Unresolved, pi_bounds
from elasticity import MATERIALS


def interpolation_bound(mesh, shear, materials=MATERIALS):
    if not 0 < shear <= min(row[1] for row in materials):
        raise Invalid("cell bracket requires positive shear no larger than either material shear")
    pi_lo, _ = pi_bounds()
    if F(11,100) <= 1/(pi_lo*pi_lo)+F(1,120):
        raise Invalid("interpolation constant enclosure failed")
    weighted=F(0)
    for ids, mat, volume, gradients in mesh.tets:
        diameter2=max(sum((mesh.physical[i][d]-mesh.physical[j][d])**2 for d in range(3))
                      for i in ids for j in ids)
        weighted=max(weighted,materials[mat][2]*diameter2)
    return F(11,100)*weighted/shear


def cr_pencil(mesh, shear, threshold, budget, materials=MATERIALS):
    faces={}
    for ids, mat, volume, gradients in mesh.tets:
        for a in range(4):
            key=tuple(sorted(ids[i] for i in range(4) if i!=a))
            if key not in faces: faces[key]=len(faces)
    matrix={}
    cache={}
    for ids, mat, volume, gradients in mesh.tets:
        budget.tick(78)
        key=(mat,volume,tuple(tuple(row) for row in gradients))
        if key not in cache:
            lam,mu,density=materials[mat]
            g=[[-3*x for x in row] for row in gradients]
            local=[]
            for l in range(12):
                a,c=divmod(l,3)
                for h in range(l,12):
                    b,d=divmod(h,3)
                    stiffness=volume*((mu*sum((g[a][z]*g[b][z] for z in range(3)),F(0)) if c==d else 0)
                        +(mu-shear)*g[a][d]*g[b][c]+(lam+shear)*g[a][c]*g[b][d])
                    mass=volume*density*F(9*(a==b)-1,20) if c==d else F(0)
                    value=stiffness-threshold*mass
                    if value: local.append((l,h,value))
            cache[key]=local
        nodes=[faces[tuple(sorted(ids[i] for i in range(4) if i!=a))] for a in range(4)]
        dofs=[3*i+c for i in nodes for c in range(3)]
        for l,h,value in cache[key]:
            i,j=sorted((dofs[l],dofs[h]))
            matrix[i,j]=matrix.get((i,j),F(0))+value
    return 3*len(faces),{key:value for key,value in matrix.items() if value}


def checked_order(order,n):
    if order is None: return list(range(n))
    if type(order) is not list or len(order)!=n or any(type(i) is not int for i in order):
        raise Invalid("inertia order must list every matrix index once")
    if sorted(order)!=list(range(n)):
        raise Invalid("inertia order is not a permutation")
    return order


def exact_inertia(n,matrix,order,cap,budget):
    inverse=[0]*n
    for i,old in enumerate(order): inverse[old]=i
    rows=[{} for _ in range(n)]
    for (i,j),v in matrix.items():
        i,j=inverse[i],inverse[j]
        rows[i][j]=v; rows[j][i]=v
    negative=0; work=0
    for k in range(n):
        budget.tick()
        pivot=rows[k].get(k,F(0))
        if not pivot:
            raise Unresolved("zero exact pivot; change the order or narrow the submitted interval")
        if pivot<0: negative+=1
        if negative>cap:
            raise Invalid("free-CR pencil has too many negative directions for this bracket")
        neighbors=sorted((i,v) for i,v in rows[k].items() if i>k)
        for a,(i,x) in enumerate(neighbors):
            for j,y in neighbors[a:]:
                budget.tick(); work+=1
                value=rows[i].get(j,F(0))-x*y/pivot
                if value:
                    rows[i][j]=value;rows[j][i]=value
                else:
                    rows[i].pop(j,None);rows[j].pop(i,None)
        for i,_ in neighbors: rows[i].pop(k,None)
        rows[k].clear()
    return {"status":"verified","negative":negative,"pivots":n,"work":work,"backend":"exact-rational"}


def float_bounds(value):
    try:
        center=float(value)
    except OverflowError:
        raise Unresolved("matrix entry is outside the interval accelerator's range; use exact backend")
    if not math.isfinite(center):
        raise Unresolved("matrix entry is outside the interval accelerator's range; use exact backend")
    lo=hi=center
    if F.from_float(center)>value: lo=math.nextafter(center,-math.inf)
    if F.from_float(center)<value: hi=math.nextafter(center,math.inf)
    if not math.isfinite(lo) or not math.isfinite(hi):
        raise Unresolved("matrix entry enclosure is unbounded; use exact backend")
    if not F.from_float(lo)<=value<=F.from_float(hi):
        raise Unresolved("matrix conversion did not produce an enclosing binary interval")
    return lo,hi


def bits(x):
    return struct.unpack(">Q",struct.pack(">d",x))[0]


def native_inertia(n,matrix,order,cap,budget,backward=False,shift=F(1,100000)):
    executable=Path(__file__).with_name("inertia_native")
    if not executable.is_file():
        raise Unresolved("optional inertia accelerator is not built; build it or use the exact backend")
    inverse=[0]*n
    for i,old in enumerate(order): inverse[old]=i
    remaining=budget.seconds-(time.monotonic()-budget.start)
    if remaining<=0: raise Unresolved("verification time budget exhausted")
    entries=matrix
    if backward:
        if shift<=0:raise Invalid("backward-error shift must be positive")
        shift_lo,_=float_bounds(shift)
        if shift_lo<=0:raise Unresolved("backward-error shift is too small for the accelerator")
        entries=matrix.copy()
        for i in range(n):entries[i,i]=entries.get((i,i),F(0))-shift
    header=f"{n} {len(entries)} {cap} {budget.remaining} {max(1,int(remaining*1000))}"
    if backward:
        header+=f" {bits(shift_lo)}"
    lines=[header]
    for (i,j),value in entries.items():
        i,j=sorted((inverse[i],inverse[j]))
        lo,hi=float_bounds(value)
        lines.append(f"{i} {j} {bits(lo)} {bits(hi)}")
    payload="\n".join(lines)+"\n"
    del lines
    remaining=budget.seconds-(time.monotonic()-budget.start)
    if remaining<=0: raise Unresolved("verification time budget exhausted during matrix conversion")
    try:
        run=subprocess.run([str(executable)]+(["--backward"] if backward else []),input=payload,text=True,capture_output=True,timeout=remaining)
    except (OSError,subprocess.TimeoutExpired) as e:
        raise Unresolved("interval inertia accelerator unavailable or timed out") from e
    try:
        result=json.loads(run.stdout)
    except (ValueError,TypeError):
        raise Unresolved("interval inertia accelerator did not finish")
    if result.get("protocol")!=1:
        raise Unresolved("unknown interval inertia accelerator protocol")
    if result.get("status")=="too_many_negative":
        raise Invalid("free-CR pencil has too many negative directions for this bracket")
    if result.get("status")=="factor_negative_cap":
        raise Invalid("shifted numerical factor does not certify the requested bracket")
    if run.returncode!=0 or result.get("status")!="verified":
        detail=json.dumps(result,sort_keys=True)
        if run.stderr.strip():detail+="; "+run.stderr.strip()[:1500]
        raise Unresolved("inertia enclosure: "+detail)
    if result.get("pivots")!=n or type(result.get("negative")) is not int or not 0<=result["negative"]<=cap:
        raise Unresolved("interval inertia result is inconsistent")
    budget.tick(result.get("work",0))
    result["backend"]="one-sided-backward-error" if backward else "outward-binary64-interval"
    return result


def verify_inertia(n,matrix,order,cap,budget,backend="auto",shift=F(1,100000)):
    order=checked_order(order,n)
    if backend not in ("auto","exact","native","backward"):
        raise Invalid("unknown inertia backend")
    if backend=="exact" or (backend=="auto" and not Path(__file__).with_name("inertia_native").is_file()):
        return exact_inertia(n,matrix,order,cap,budget)
    return native_inertia(n,matrix,order,cap,budget,backend in ("auto","backward"),shift)
