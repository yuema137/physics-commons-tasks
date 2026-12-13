#!/usr/bin/env python3
"""Certify a passive fluidic-diode design in the fixed finite Galerkin model."""
import os
for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','VECLIB_MAXIMUM_THREADS'):
    os.environ[key]='1'
import json
from fractions import Fraction as F
from pathlib import Path
import sys
import time
from model import Model
from certify import certify

INERTIA=10
REFINE=2
MAX_FORWARD_DROP=F(80)


def fraction_text(q):return f'{q.numerator}/{q.denominator}'


def decimal(q,digits=12,upper=False):
    den=10**digits
    a=q.numerator*den
    n=-((-a)//q.denominator) if upper else a//q.denominator
    sign='-' if n<0 else '';n=abs(n)
    return f'{sign}{n//den}.{n%den:0{digits}d}'


def enclosure(bounds):
    lo,hi=bounds
    return {'lower':decimal(lo),'upper':decimal(hi,upper=True),'lower_exact':fraction_text(lo),'upper_exact':fraction_text(hi)}


def read_design(directory):
    path=Path(directory)/'design.json'
    if path.is_symlink() or not path.is_file():raise ValueError('design.json must be a regular file')
    if path.stat().st_size>8192:raise ValueError('design.json exceeds 8192 bytes')
    def pairs(items):
        out={}
        for k,v in items:
            if k in out:raise ValueError('duplicate JSON key')
            out[k]=v
        return out
    data=json.loads(path.read_text(),object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON number')))
    if not isinstance(data,dict) or set(data)!={'schema','rows'} or type(data['schema']) is not int or data['schema']!=1:
        raise ValueError('expected exactly schema=1 and rows')
    return data['rows']


def evaluate(rows):
    model=Model(rows,REFINE)
    forward=certify(model,INERTIA,1)
    reverse=certify(model,INERTIA,-1)
    pf=tuple(4*x for x in forward['gradient']);pr=tuple(4*x for x in reverse['gradient'])
    ratio=(pr[0]/pf[1],pr[1]/pf[0])
    if pf[0]>MAX_FORWARD_DROP:valid=False;status='forward_budget_exceeded'
    elif pf[1]>MAX_FORWARD_DROP:valid=False;status='budget_not_certified'
    else:valid=True;status='certified'
    return {'valid':valid,'status':status,'model':'periodic-p2p1-galerkin-v1','unknowns':model.n,
            'forward_pressure_drop':enclosure(pf),'reverse_pressure_drop':enclosure(pr),
            'diodicity':enclosure(ratio),'improves_reciprocal_channel':ratio[0]>1,
            'published_record_comparison':None,
            'certificates':{'forward':{'radius':fraction_text(forward['root_radius']),'contraction_bound':fraction_text(forward['contraction_bound']),'positive_energy_pivots':forward['energy']['positive_pivots']},
                            'reverse':{'radius':fraction_text(reverse['root_radius']),'contraction_bound':fraction_text(reverse['contraction_bound']),'positive_energy_pivots':reverse['energy']['positive_pivots']}}}


def main():
    start=time.monotonic()
    if len(sys.argv)!=2:
        print(json.dumps({'valid':False,'status':'invalid_input','reason':'usage: check.py SUBMISSION_DIRECTORY'}));return 2
    try:
        rows=read_design(sys.argv[1]);result=evaluate(rows)
    except (ValueError,KeyError,TypeError,OSError,RuntimeError,ArithmeticError) as err:
        result={'valid':False,'status':'not_certified','reason':str(err)}
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    print(json.dumps(result,sort_keys=True))
    return 0 if result['valid'] else 1


if __name__=='__main__':raise SystemExit(main())
