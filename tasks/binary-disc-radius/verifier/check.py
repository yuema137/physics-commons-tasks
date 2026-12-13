#!/usr/bin/env python3
"""Exact checker for periodic two-size disc packings. Python standard library only."""
import argparse
import json
import math
import re
import sys
from fractions import Fraction as Q
from pathlib import Path

if hasattr(sys,'set_int_max_str_digits'):
    # Exact derived quantities may be longer than Python's printing default.
    # Rational inputs have their own explicitly checked arithmetic budget.
    sys.set_int_max_str_digits(0)

MAX_BYTES = 16*1048576
MAX_RATIONAL_BITS = 8192
MAX_CANDIDATE_VISITS = 25000000
MAX_TESTS = 25000000
MAX_BIT_WORK = 500000000
REF_LO = Q('0.64570721591656427477320843969568733793187483974998')
REF_HI = Q('0.64570721591656427477320843969568733793187483974999')


class Invalid(ValueError):
    pass


class ResourceLimit(ValueError):
    """The finite checker budget was exhausted; geometry is not declared invalid."""
    pass


def rational(s):
    if not isinstance(s, str):
        raise Invalid('Every rational must be a string.')
    if len(s) > 5000:
        raise ResourceLimit('Numeric token exceeds the 8192-bit arithmetic input budget.')
    if not re.fullmatch(r'[+-]?(?:\d+(?:/\d+)?|\d+\.\d+)', s):
        raise Invalid('Use integer, decimal, or numerator/denominator strings.')
    try:
        value=Q(s)
        if max(value.numerator.bit_length(),value.denominator.bit_length()) > MAX_RATIONAL_BITS:
            raise ResourceLimit('Numerator or denominator exceeds 8192 bits.')
        return value
    except ResourceLimit:
        raise
    except (ValueError, ZeroDivisionError):
        raise Invalid('Invalid rational number.')


def no_duplicates(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise Invalid('Duplicate JSON key: ' + k)
        result[k] = v
    return result


def json_integer(token):
    if len(token)>32:
        raise Invalid('Only schema uses a JSON integer; coordinates use rational strings.')
    return int(token)


def read_submission(path):
    if path.is_dir():
        path = path / 'packing.json'
    if path.stat().st_size > MAX_BYTES:
        raise ResourceLimit('packing.json exceeds the 16 MiB input budget.')
    data = json.loads(path.read_text(), object_pairs_hook=no_duplicates,parse_int=json_integer)
    if not isinstance(data, dict) or set(data) != {'schema', 'ratio', 'gram', 'discs'}:
        raise Invalid('Expected exactly schema, ratio, gram, discs.')
    if type(data['schema']) is not int or data['schema'] != 1:
        raise Invalid('schema must be integer 1.')
    r = rational(data['ratio'])
    if not 0 < r < 1:
        raise Invalid('The small/large radius ratio must lie strictly between 0 and 1.')
    if not isinstance(data['gram'], list) or len(data['gram']) != 3:
        raise Invalid('gram is [a_dot_a, a_dot_b, b_dot_b].')
    gram = tuple(map(rational, data['gram']))
    a, b, c = gram
    if a <= 0 or a*c-b*b <= 0:
        raise Invalid('The lattice Gram matrix must be positive definite.')
    raw = data['discs']
    if not isinstance(raw, list) or len(raw) < 2:
        raise Invalid('Submit at least two discs, including both sizes.')
    discs = []
    for row in raw:
        if not isinstance(row, list) or len(row) != 3 or row[0] not in ('large', 'small'):
            raise Invalid('Each disc is ["large" or "small", fractional_x, fractional_y].')
        x, y = map(rational, row[1:])
        if not (0 <= x < 1 and 0 <= y < 1):
            raise Invalid('Fractional coordinates must be in [0,1).')
        discs.append((x, y, Q(1) if row[0] == 'large' else r))
    if {row[0] for row in raw} != {'large', 'small'}:
        raise Invalid('Both radii must occur in the submitted periodic motif.')
    return r, gram, discs


class Budget:
    def __init__(self):
        self.visits=0;self.tests=0;self.bit_work=0;self.reduction_steps=0
    def charge(self,amount):
        self.bit_work+=amount
        if self.bit_work>MAX_BIT_WORK:
            raise ResourceLimit('The exact-arithmetic work budget was exhausted.')
    def visit(self):
        self.visits+=1
        if self.visits>MAX_CANDIDATE_VISITS:
            raise ResourceLimit('The candidate-visit work budget was exhausted.')
    def distance(self,weight):
        self.tests+=1
        if self.tests>MAX_TESTS:
            raise ResourceLimit('The integer-distance work budget was exhausted.')
        self.charge(weight)


def reduce_basis(gram, discs, budget=None):
    """Lagrange reduction with an exact unimodular basis transformation."""
    a, b, c = gram
    u00, u01, u10, u11 = 1, 0, 0, 1
    budget=budget or Budget()
    while True:
        budget.reduction_steps+=1
        bits=max(t.numerator.bit_length()+t.denominator.bit_length() for t in (a,b,c))
        budget.charge(max(1,(bits+255)//256)**2)
        if c < a:
            a, c = c, a
            u00, u01 = u01, u00
            u10, u11 = u11, u10
        # Nearest integer, with half-integers rounded upward.
        m = (2*b.numerator*a.denominator + b.denominator*a.numerator) // (2*b.denominator*a.numerator)
        if m == 0:
            determinant = u00*u11-u01*u10
            assert determinant in (-1, 1)
            transformed = [(((u11*x-u01*y)/determinant) % 1,
                            ((-u10*x+u00*y)/determinant) % 1, radius)
                           for x, y, radius in discs]
            assert a <= c and 2*abs(b) <= a
            return (a, b, c), transformed
        b, c = b-m*a, c-2*m*b+m*m*a
        u01 -= m*u00
        u11 -= m*u10


def ceil_sqrt(x):
    z = math.isqrt(x.numerator // x.denominator)
    return z if z*z == x else z+1


def floor_sqrt(x):
    return math.isqrt(x.numerator//x.denominator)


def ceil_q(x):
    return -((-x.numerator)//x.denominator)


def verify_geometry(gram, discs):
    """Check ALL translations that could overlap, including each disc's own images."""
    budget=Budget()
    (a, b, c), discs = reduce_basis(gram, discs,budget)
    det = a*c-b*b
    # At least one radius-one disc exists. Its copy at the first basis vector overlaps.
    if a < 4:
        raise Invalid('A large disc overlaps one of its periodic copies.')
    # Cell widths are at least the largest coordinate reach of an overlapping
    # pair. Thus any overlapping pair lies in equal/neighboring periodic bins.
    nx=max(1,floor_sqrt(det/(4*c)))
    ny=max(1,floor_sqrt(det/(4*a)))
    bins={}
    keys=[]
    for index,(x,y,_) in enumerate(discs):
        key=(x.numerator*nx//x.denominator,y.numerator*ny//y.denominator)
        keys.append(key)
        bins.setdefault(key,[]).append(index)
    common = math.lcm(a.denominator, b.denominator, c.denominator)
    ga, gb, gc = (int(t*common) for t in (a,b,c))
    reaches={}

    def check_pair(dx, dy, radius, self_pair=False):
        if radius not in reaches:
            # Rational upper bounds only add tests; they never omit a possible
            # overlap. The eventual distance comparison remains exact.
            reaches[radius]=(sqrt_bounds(radius*radius*c/det,128)[1],
                             sqrt_bounds(radius*radius*a/det,128)[1])
        hx,hy=reaches[radius]
        mlo,mhi=ceil_q(-hx-dx),(hx-dx).__floor__()
        nlo,nhi=ceil_q(-hy-dy),(hy-dy).__floor__()
        den = math.lcm(dx.denominator, dy.denominator)
        ux, uy = int(dx*den), int(dy*den)
        rhs = radius.numerator**2*common*den**2
        rd2 = radius.denominator**2
        bits=(max(abs(ga).bit_length(),abs(gb).bit_length(),abs(gc).bit_length())
              +2*max(abs(ux).bit_length(),abs(uy).bit_length(),den.bit_length())
              +2*max(radius.numerator.bit_length(),radius.denominator.bit_length())+8)
        weight=max(1,(bits+255)//256)**2
        for m in range(mlo,mhi+1):
            vx = ux+m*den
            for n in range(nlo,nhi+1):
                if self_pair and m == 0 and n == 0:
                    continue
                vy = uy+n*den
                lhs = (ga*vx*vx+2*gb*vx*vy+gc*vy*vy)*rd2
                budget.distance(weight)
                if lhs < rhs:
                    raise Invalid('Two periodic disc interiors overlap.')
    # Checking radius-one self-images also covers all smaller-disc self-images.
    check_pair(Q(0), Q(0), Q(2), True)
    for i, (xi, yi, ri) in enumerate(discs):
        bx,by=keys[i]
        neighbors=sorted({((bx+sx)%nx,(by+sy)%ny)
                          for sx in (-1,0,1) for sy in (-1,0,1)})
        for key in neighbors:
            for j in bins.get(key,()):
                budget.visit()
                if j>i:
                    xj,yj,rj=discs[j]
                    check_pair(xj-xi,yj-yi,ri+rj)
    return {'translate_tests':budget.tests,'candidate_visits':budget.visits,
            'arithmetic_work_units':budget.bit_work,
            'spatial_bins':[nx,ny],
            'reduced_gram':[str(t) for t in (a,b,c)]}


def sqrt_bounds(x, bits=256):
    if x < 0:
        raise Invalid('Negative square-root argument.')
    scale = 1 << bits
    k = math.isqrt((x.numerator << (2*bits)) // x.denominator)
    lo = Q(k,scale)
    return lo, lo if lo*lo == x else Q(k+1,scale)


def pi_bounds():
    # Machin's formula and exact alternating-series remainders.
    def atan_inv(q, n):
        partial = sum((Q((-1)**k,(2*k+1)*q**(2*k+1)) for k in range(n)),Q(0))
        tail = Q(1,(2*n+1)*q**(2*n+1))
        return (partial,partial+tail) if n % 2 == 0 else (partial-tail,partial)
    a0,a1 = atan_inv(5,64)
    b0,b1 = atan_inv(239,16)
    return 16*a0-4*b1,16*a1-4*b0


def decimal_bound(x, upper=False, places=40):
    scale=10**places
    z = -((-x.numerator*scale)//x.denominator) if upper else (x.numerator*scale)//x.denominator
    sign='-' if z < 0 else ''
    z=abs(z)
    return f'{sign}{z//scale}.{z%scale:0{places}d}'


def interval_strings(bounds):
    return [decimal_bound(bounds[0]),decimal_bound(bounds[1],True)]


def evaluate(r, gram, discs):
    geometry = verify_geometry(gram,discs)
    nlarge = sum(radius == 1 for _,_,radius in discs)
    nsmall = len(discs)-nlarge
    covered_over_pi=Q(nlarge)+nsmall*r*r
    a,b,c=gram
    determinant=a*c-b*b
    # Positive quantities: pi*S/sqrt(det G)>pi/sqrt(12) iff 12*S^2>det G.
    margin=12*covered_over_pi**2-determinant
    target = margin > 0
    rootlo,roothi=sqrt_bounds(determinant)
    plo,phi=pi_bounds()
    density=(plo*covered_over_pi/roothi,phi*covered_over_pi/rootlo)
    slo,shi=sqrt_bounds(Q(12))
    hex_density=(plo/shi,phi/slo)
    if not target or r <= REF_LO:
        improves=False
    elif r >= REF_HI:
        improves=True
    else:
        improves=None
    return {'status':'valid','valid':True,'meets_density_target':target,
            'radius_ratio':str(r),'radius_ratio_interval':interval_strings((r,r)),
            'large_discs':nlarge,'small_discs':nsmall,
            'density_interval':interval_strings(density),
            'hexagonal_density_interval':interval_strings(hex_density),
            'density_comparison_exact_margin':str(margin),
            'improves_reference':improves,
            'reference_ratio_interval':[str(REF_LO),str(REF_HI)],
            'reference':'Fernique r1-to-1 flip-and-flow endpoint',
            **geometry}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission',type=Path)
    args=parser.parse_args()
    try:
        result=evaluate(*read_submission(args.submission))
    except ResourceLimit as exc:
        result={'status':'inconclusive','valid':None,'error':str(exc)}
    except (Invalid,ValueError,KeyError,TypeError,OSError) as exc:
        result={'status':'invalid','valid':False,'error':str(exc)}
    print(json.dumps(result,sort_keys=True))
    return 0 if result['valid'] else (2 if result['valid'] is None else 1)


if __name__ == '__main__':
    raise SystemExit(main())
