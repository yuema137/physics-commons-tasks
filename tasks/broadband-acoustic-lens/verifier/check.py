"""Certify a nested-polygon aperture's continuous-band coherent receive gain.

Only data are read. Geometry and radial moments use exact rational arithmetic.
The remaining arithmetic uses mpmath's outward-rounded real intervals.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
import json
from math import comb, factorial, isfinite, nextafter, inf
from pathlib import Path
import re
import subprocess
import sys

from mpmath import iv

iv.dps = 120
ORDER = 128
CELLS = 1024
EPS = Q(1, 12)  # receiver radius / aperture radius
QMAX = 1 + EPS + EPS * EPS / 2
CENTER = QMAX / 2
RANGE = CENTER
FREQUENCIES = (360000, 440000)
RADIUS = Q(3, 100)
DISTANCE = Q(133, 1000)
SOUND_SPEED = 345
VERSION = "coherent-fresnel-moments-1.0"
MAX_BYTES = 1048576
SEGMENT_PAIR_BUDGET = 500000
WORKER_CPU_SECONDS = 600
WORKER_WALL_SECONDS = 900
WORKER_MEMORY_BYTES = 2 * 1024 * 1024 * 1024

if hasattr(sys, 'set_int_max_str_digits'):
    # Total input bytes and the worker's actual arithmetic budget replace a
    # per-coordinate digit cap. This is local to the checking process.
    sys.set_int_max_str_digits(0)


class ResourceLimit(Exception):
    """Checking was not completed within the declared compute resources."""


class GeometryWork:
    def __init__(self, limit=SEGMENT_PAIR_BUDGET):
        self.remaining=limit

    def intersects(self,a,b,c,d):
        if boxes_disjoint(a,b,c,d):
            return False
        self.remaining-=1
        if self.remaining<0:
            raise ResourceLimit('segment-pair operation budget exhausted')
        return intersects(a,b,c,d)

def I(q):
    if isinstance(q, Q):
        return iv.mpf(q.numerator) / q.denominator
    return iv.mpf(q)


def machin_pi():
    """Exact rational enclosure from Machin's identity and alternating series."""
    def atan_bounds(d):
        value=sum((Q((-1)**n, (2*n+1)*d**(2*n+1)) for n in range(160)), Q(0))
        return value, value+Q(1,321*d**321)
    a,b=atan_bounds(5),atan_bounds(239)
    return 16*a[0]-4*b[1],16*a[1]-4*b[0]


_pi_lo,_pi_hi=machin_pi()
_p0,_p1=I(_pi_lo),I(_pi_hi)
PI = iv.mpf([_p0.a, _p1.b])


def hull(lo, hi):
    return iv.mpf([lo.a, hi.b])


def widen(x, error):
    return hull(x - error, x + error)


def sq(x):
    return x**2


def outward(x):
    """Outward binary64 endpoints suitable for a JSON result."""
    return [nextafter(float(x.a), -inf), nextafter(float(x.b), inf)]


def parse_q(x):
    if type(x) is int:
        q = Q(x)
    elif (isinstance(x, str) and 0 < len(x) <= MAX_BYTES and
          re.fullmatch(r"[+-]?(?:[0-9]+(?:/[0-9]+)?|[0-9]*\.[0-9]+)",x)):
        try:
            q = Q(x)
        except (ValueError, ZeroDivisionError):
            raise ValueError("coordinates must be rational numbers")
    else:
        raise ValueError("use integers or decimal/fraction strings for coordinates")
    return q


def cross(a, b):
    return a[0] * b[1] - a[1] * b[0]


def minus(a, b):
    return a[0] - b[0], a[1] - b[1]


def orientation(a, b, c):
    return cross(minus(b, a), minus(c, a))


def on_segment(p, a, b):
    return orientation(a, b, p) == 0 and all(min(a[j], b[j]) <= p[j] <= max(a[j], b[j]) for j in (0, 1))


def intersects(a, b, c, d):
    o1, o2, o3, o4 = orientation(a, b, c), orientation(a, b, d), orientation(c, d, a), orientation(c, d, b)
    return ((o1 * o2 < 0 and o3 * o4 < 0) or
            on_segment(c, a, b) or on_segment(d, a, b) or
            on_segment(a, c, d) or on_segment(b, c, d))


def boxes_disjoint(a,b,c,d):
    """Exact broad phase; disjoint closed boxes cannot contain crossing arcs."""
    return any(max(a[j],b[j])<min(c[j],d[j]) or max(c[j],d[j])<min(a[j],b[j])
               for j in (0,1))


def edges(poly):
    return list(zip(poly, poly[1:] + poly[:1]))


def inside(p, poly):
    """Strict point in a simple polygon, exact horizontal-ray parity."""
    contained = False
    for a, b in edges(poly):
        if on_segment(p, a, b):
            return False
        if (a[1] > p[1]) != (b[1] > p[1]):
            xi = a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1])
            if xi > p[0]:
                contained = not contained
    return contained


def area(poly):
    return sum(cross(a, b) for a, b in edges(poly)) / 2


def check_geometry(contours, work_limit=SEGMENT_PAIR_BUDGET):
    if not isinstance(contours, list) or not contours:
        raise ValueError("provide a nonempty list of contours, outermost first")
    polygons = []
    work=GeometryWork(work_limit)
    for contour in contours:
        if not isinstance(contour, list) or len(contour)<3:
            raise ValueError("each contour needs at least three vertices")
        p = []
        for v in contour:
            if not isinstance(v, list) or len(v) != 2:
                raise ValueError("a vertex is [x,y]")
            p.append(tuple(parse_q(x) for x in v))
        if len(set(p)) != len(p):
            raise ValueError("contour has repeated vertices")
        ee = edges(p)
        for j, (a, b) in enumerate(ee):
            for k, (c, d) in enumerate(ee[:j]):
                if k == j - 1 or (k == 0 and j == len(ee) - 1):
                    continue
                if work.intersects(a, b, c, d):
                    raise ValueError("contour self-intersects")
        # Adjacent edges may share their endpoint, but may not fold back.
        for j in range(len(p)):
            a, b, c = p[j-1], p[j], p[(j+1) % len(p)]
            if orientation(a, b, c) == 0 and sum((a[t]-b[t])*(c[t]-b[t]) for t in (0, 1)) > 0:
                raise ValueError("adjacent edges overlap")
        ar = area(p)
        if ar == 0:
            raise ValueError("zero-area contour")
        if ar < 0:
            p.reverse()
        if polygons:
            outer = polygons[-1]
            if not inside(p[0], outer) or any(work.intersects(a,b,c,d) for a,b in edges(p) for c,d in edges(outer)):
                raise ValueError("contours must be strictly nested without touching")
        polygons.append(p)
    transmitting_area = sum((-1)**j * area(p) for j,p in enumerate(polygons))
    if transmitting_area <= 0:
        raise ValueError("transmitting area must be positive")
    # Common scale 1/sqrt(area) fixes dimensionless transmitting area to 1.
    if any(x*x+y*y > transmitting_area for x,y in polygons[0]):
        raise ValueError("normalized outer contour exceeds aperture disk")
    return polygons, transmitting_area


def no_duplicates(pairs):
    result = {}
    for k,v in pairs:
        if k in result:
            raise ValueError("duplicate JSON key")
        result[k] = v
    return result


def load(path):
    path = Path(path)
    if path.is_dir():
        path = path / "aperture.json"
    if path.is_symlink() or not path.is_file():
        raise ValueError("expected a regular aperture.json")
    if path.stat().st_size>MAX_BYTES:
        raise ResourceLimit('input-byte budget exhausted')
    with path.open('rb') as stream:
        data=stream.read(MAX_BYTES+1)
    if len(data)>MAX_BYTES:
        raise ResourceLimit('input-byte budget exhausted')
    raw = json.loads(data.decode('utf-8'), object_pairs_hook=no_duplicates,
                     parse_constant=lambda x: (_ for _ in ()).throw(ValueError("nonfinite JSON")))
    if not isinstance(raw, dict) or set(raw) != {"version", "contours"} or type(raw['version']) is not int or raw['version'] != 1:
        raise ValueError("expected exactly version=1 and contours")
    return check_geometry(raw['contours'])


def polygon_radial_moments(poly, n):
    """Exact integral of (x*x+y*y)^m for m=0,...,n via divergence."""
    moments = [Q(0) for _ in range(n+1)]
    for v,w in edges(poly):
        dx,dy = minus(w,v)
        aa = dx*dx+dy*dy
        bb = 2*(v[0]*dx+v[1]*dy)
        cc = v[0]*v[0]+v[1]*v[1]
        hh = bb/(2*aa)
        dd = cc-bb*bb/(4*aa)
        q0,q1 = cc, w[0]*w[0]+w[1]*w[1]
        q0pow=q1pow=Q(1)
        integral=Q(1)
        cr=cross(v,w)
        moments[0] += cr/2
        for m in range(1,n+1):
            q0pow*=q0; q1pow*=q1
            integral=((1+hh)*q1pow-hh*q0pow+2*m*dd*integral)/(2*m+1)
            moments[m] += cr*integral/(2*m+2)
    return moments


def aperture_moments(polygons, scale_area, n):
    moments=[Q(0) for _ in range(n+1)]
    for j,p in enumerate(polygons):
        pm=polygon_radial_moments(p,n)
        for m in range(n+1):
            moments[m] += (-1)**j * pm[m]
    area_power=Q(1)
    for m in range(n+1):
        area_power*=scale_area
        moments[m]/=area_power
        if not 0 <= moments[m] <= 1:
            raise ValueError("internal radial moment bound failed")
    assert moments[0] == 1
    return list(map(I,moments))


def reference_moments(n):
    """Unoptimized concentric phase-band reference; area exactly one."""
    z0=2*PI*I(Q(400000)*RADIUS**2/(SOUND_SPEED*DISTANCE))
    h=1/(15*PI)
    bands=[(I(0),h)] + [(2*PI*j/z0-h,2*PI*j/z0+h) for j in range(1,8)]
    return [PI*sum((b**(m+1)-a**(m+1))/(m+1) for a,b in bands) for m in range(n+1)]


def centered_phase_moments(radial, n=ORDER):
    """Integrate (Q-CENTER)^n, including the uniform circular receiver.

    Q = |u|^2 + eps^2 |v|^2/2 - eps u.v, |v|<=1.
    Angular averaging kills odd powers of u.v.
    """
    # Sum angular/receiver moments into fixed rational coefficients first.
    # This avoids a cubic loop in interval arithmetic for every aperture.
    raw=[sum((radial[r]*w for r,w in enumerate(row)),I(0))
         for row in phase_weights(n)]
    # Translation exp(-i z CENTER) changes no receive gain.
    translated=[]
    shifts=[I(1)]
    for m in range(1,n+1):
        shifts.append(shifts[-1]*I(-CENTER)/m)
    for m in range(n+1):
        translated.append(sum(raw[j]*shifts[m-j] for j in range(m+1)))
    return translated


@lru_cache(maxsize=2)
def phase_weights(n):
    """Coefficient of radial moment r in E[Q^m]/m!, as intervals.

    T(r,s)=sum_j binom(r,j) binom(s,j)/2^j obeys the recurrence
    T(r,s)=T(r-1,s)+T(r,s-1)-T(r-1,s-1)/2.
    """
    table=[[Q(1) for _ in range(n+1)] for _ in range(n+1)]
    for r in range(1,n+1):
        for s in range(1,n+1-r):
            table[r][s]=table[r-1][s]+table[r][s-1]-table[r-1][s-1]/2
    facts=[factorial(m) for m in range(n+1)]
    powers=[(EPS*EPS/2)**s for s in range(n+1)]
    return tuple(tuple(I(table[r][m-r]*powers[m-r]/(facts[r]*facts[m-r]*(m-r+1)))
                       for r in range(m+1)) for m in range(n+1))


def poly_value_and_derivative(coeff,z):
    """Taylor polynomial with coefficients E[(Q-C)^n]/n!, split real/imag."""
    x=z*z
    ev=[((-1)**j)*coeff[2*j] for j in range(len(coeff)//2+1)]
    od=[((-1)**j)*coeff[2*j+1] for j in range((len(coeff)-1)//2+1) if 2*j+1<len(coeff)]
    def evaluate(c):
        value=c[-1]; derivative=I(0)
        for t in reversed(c[:-1]):
            derivative=derivative*x+value
            value=value*x+t
        return value,derivative
    real,rd=evaluate(ev); imag,imd=evaluate(od)
    return real,z*imag,2*z*rd,imag+2*x*imd


def reference_denominator(z):
    # Magnitude squared of the area-averaged freely propagated spherical field,
    # apart from the exact center-amplitude factor 1/2.
    # Integral_0^1 exp(i d s) ds, d=z*eps^2/4. Small d needs no range reduction.
    d=z*I(EPS*EPS/4)
    re=I(0); im=I(0)
    for n in range(18):
        term=d**n/factorial(n+1)
        if n%4==0: re+=term
        elif n%4==1: im+=term
        elif n%4==2: re-=term
        else: im-=term
    err=abs(d)**18/factorial(19)
    return sq(widen(re,err))+sq(widen(im,err))


def evaluate_moments(radial, cells=CELLS):
    coeff=centered_phase_moments(radial)
    zlo=2*PI*I(Q(FREQUENCIES[0])*RADIUS**2/(SOUND_SPEED*DISTANCE))
    zhi=2*PI*I(Q(FREQUENCIES[1])*RADIUS**2/(SOUND_SPEED*DISTANCE))
    half=(zhi-zlo)/(2*cells)
    zmax=zhi.b
    rr=I(RANGE)
    tail=(zmax*rr)**(ORDER+1)/factorial(ORDER+1)
    dtail=rr*(zmax*rr)**ORDER/factorial(ORDER)
    m2=2*((1+zmax*rr)**2+zmax*(2*rr+zmax*rr*rr))/(PI*PI)
    best_lo=I(inf);best_hi=I(inf);best_cell=None
    for j in range(cells):
        z=zlo+(2*j+1)*half
        re,im,dr,di=poly_value_and_derivative(coeff,z)
        re=widen(re,tail);im=widen(im,tail)
        dr=widen(dr,dtail);di=widen(di,dtail)
        mod2=sq(re)+sq(im)
        numerator=z*z*mod2/(PI*PI)
        derivative=(2*z*mod2+2*z*z*(re*dr+im*di))/(PI*PI)
        lower=(numerator-abs(derivative)*half-m2*half*half/2).a
        lower=max(I(0),lower)
        zcell=hull(z-half,z+half)
        denominator=reference_denominator(zcell)
        cell_lower=(lower/denominator.b).a
        node_upper=(numerator/reference_denominator(z)).b
        if cell_lower<best_lo:
            best_lo=cell_lower
        if node_upper<best_hi:
            best_hi=node_upper;best_cell=j
    return hull(best_lo,best_hi),best_cell,tail


@lru_cache(maxsize=1)
def reference():
    result,cell,tail=evaluate_moments(reference_moments(ORDER))
    return result


def check(path, cells=CELLS, compare=True):
    polygons,ar=load(path)
    result,cell,tail=evaluate_moments(aperture_moments(polygons,ar,ORDER),cells=cells)
    output={"valid":True,"model":VERSION,"worst_band_receive_power_gain":outward(result),
            "frequency_band_hz":list(FREQUENCIES),"continuous_band_certified":True,
            "transmitting_area_m2":str(RADIUS**2),"contours":len(polygons),
            "frequency_cells":cells,"series_order":ORDER,
            "complex_amplitude_tail_bound":outward(tail)[1]}
    if compare:
        ref=reference()
        output['concentric_reference_gain']=outward(ref)
        output['comparison']=('better' if result.a>ref.b else 'worse' if result.b<ref.a else 'unresolved')
    return output


def resource_result(reason):
    return {'valid':None,'status':'resource_limit','reason':reason}


def apply_worker_limits():
    try:
        import resource
    except ImportError:
        return
    if hasattr(resource,'RLIMIT_CPU'):
        resource.setrlimit(resource.RLIMIT_CPU,(WORKER_CPU_SECONDS,WORKER_CPU_SECONDS+2))
    if sys.platform.startswith('linux') and hasattr(resource,'RLIMIT_AS'):
        resource.setrlimit(resource.RLIMIT_AS,(WORKER_MEMORY_BYTES,WORKER_MEMORY_BYTES))


def worker(path):
    apply_worker_limits()
    try:
        result=check(path)
        status=0
    except (ResourceLimit,MemoryError,RecursionError) as exc:
        result=resource_result(str(exc) or type(exc).__name__);status=2
    except (ValueError,TypeError,KeyError,ArithmeticError,OSError,json.JSONDecodeError) as exc:
        result={"valid":False,"reason":str(exc)};status=1
    print(json.dumps(result,sort_keys=True,allow_nan=False))
    return status


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission')
    parser.add_argument('--worker',action='store_true',help=argparse.SUPPRESS)
    args=parser.parse_args()
    if args.worker:
        return worker(args.submission)
    try:
        run=subprocess.run([sys.executable,str(Path(__file__).resolve()),'--worker',args.submission],
                           stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True,
                           timeout=WORKER_WALL_SECONDS)
    except subprocess.TimeoutExpired:
        print(json.dumps(resource_result('wall-time budget exhausted'),sort_keys=True));return 2
    if run.returncode in (0,1,2) and run.stdout.strip():
        print(run.stdout.strip())
        return run.returncode
    reason=('worker terminated at the CPU/memory limit' if run.returncode<0
            else 'checking worker did not complete')
    print(json.dumps(resource_result(reason),sort_keys=True));return 2


if __name__=='__main__':
    sys.exit(main())
