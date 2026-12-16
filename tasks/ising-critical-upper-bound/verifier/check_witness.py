#!/usr/bin/env python3
"""Exact counterexample witness. A witness alone never establishes minimality."""
import argparse
from fractions import Fraction
import json
import math
from pathlib import Path
from ising import verify, Budget, Invalid, Exhausted
from ising_curve import reciprocal_curve_interval

PUBLISHED_UPPER_BOUND=8

def unique(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise Invalid('duplicate JSON field')
        d[k]=v
    return d

def integer(token):
    if len(token)>2500: raise Exhausted('integer token budget')
    return int(token)

def read_json(path,limit=16777216):
    if not path.is_file() or path.is_symlink(): raise Invalid(path.name+' must be a regular file')
    if path.stat().st_size>limit: raise Exhausted(path.name+' byte limit')
    with path.open('rb') as stream:
        raw=stream.read(limit+1)
    if len(raw)>limit: raise Exhausted(path.name+' byte limit')
    return parse_json_bytes(raw)

def parse_json_bytes(raw):
    return json.loads(raw.decode('utf-8'),object_pairs_hook=unique,parse_int=integer,
      parse_constant=lambda _: (_ for _ in ()).throw(Invalid('nonfinite JSON constant')))

def parse_claim(data):
    if not isinstance(data,dict) or set(data)!={'schema','q0'} or type(data['schema']) is not int or data['schema']!=1:
        raise Invalid('claim must contain schema:1 and q0 only')
    q=data['q0']
    # Revision 3: Gowda (Zenodo 10.5281/zenodo.25194727, 14 Dec 2026) gives an exact
    # degree-8 counterexample, so the open range is 7 <= q_min <= 8.
    if type(q) is not int or q not in (7,PUBLISHED_UPPER_BOUND): raise Invalid('q0 must be 7 or 8')
    return q

def witness(data,q0,budget=None):
    if not isinstance(data,dict):raise Invalid('network.json must be a JSON object')
    if data.get('q_budget')!=q0 or type(data.get('q_budget')) is not int:
        raise Invalid('network q_budget must equal claimed q0')
    result=verify(data,budget)
    if result['actual_max_degree']!=q0:
        raise Invalid('actual maximum degree must equal claimed q0')
    iterations=data.get('curve_iterations',4096)
    if type(iterations) is not int or not 1<=iterations<=200000: raise Exhausted('curve iteration budget')
    bits=max(96,data.get('precision_bits',80)+48)
    try: reciprocal,method=reciprocal_curve_interval(q0,iterations=iterations,bits=bits,budget=budget)
    except ValueError as e: raise Exhausted('curve precision unresolved: '+str(e)) from e
    lower,upper=Fraction(1)/reciprocal.hi,Fraction(1)/reciprocal.lo
    a,b=map(Fraction,result['critical_weight_interval'])
    if b<lower: status='counterexample_upper_bound_verified';is_witness=True
    elif a>=upper: status='not_a_counterexample';is_witness=False
    else: status='inconclusive';is_witness=None
    result.update(status=status,network_valid=result.get('valid'),valid=is_witness,witness_verified=is_witness,q0=q0,
      minimum_degree_verified=False,minimum_degree_upper_bound=q0 if is_witness else None,
      improves_published_upper_bound=bool(is_witness and q0<PUBLISHED_UPPER_BOUND),
      curve_weight_interval=list(map(str,(lower,upper))),curve_method=method,
      total_work_used=budget.used if budget is not None else None,
      scope='one exact counterexample establishes only an upper bound, not minimality')
    return result

def main():
    p=argparse.ArgumentParser();p.add_argument('submission',type=Path)
    p.add_argument('--seconds',type=float,default=120);p.add_argument('--work-limit',type=int,default=5000000)
    a=p.parse_args()
    try:
        if not math.isfinite(a.seconds) or a.seconds<=0 or a.work_limit<1: raise Invalid('positive budgets required')
        q=parse_claim(read_json(a.submission/'claim.json',4096))
        out=witness(read_json(a.submission/'network.json'),q,Budget(a.work_limit,a.seconds))
    except Exhausted as e: out={'status':'inconclusive','witness_verified':None,'minimum_degree_verified':False,'reason':str(e)}
    except (Invalid,ValueError,KeyError,TypeError,OSError,ArithmeticError,RecursionError) as e:
        out={'status':'invalid_submission','witness_verified':False,'minimum_degree_verified':False,'reason':str(e)}
    print(json.dumps(out,sort_keys=True))
    return 0 if out.get('witness_verified') is True else 2 if out.get('status')=='inconclusive' else 1

if __name__=='__main__':raise SystemExit(main())
