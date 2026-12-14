#!/usr/bin/env python3
"""Verify a concrete strict counterexample to the universal Ising upper curve."""
import argparse
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
# Self-contained package snapshots of the reviewed shared implementations.
from ising import verify, Budget, Invalid, Exhausted
from ising_curve import reciprocal_curve_interval
from fractions import Fraction



def unique_object(pairs):
    result={}
    for key,value in pairs:
        if key in result:
            raise Invalid('duplicate JSON field')
        result[key]=value
    return result


def parse_integer_token(token):
    if len(token)>2500:
        raise Exhausted('integer token exceeds arithmetic budget')
    return int(token)


def reject_constant(token):
    raise Invalid('nonfinite JSON constant')


def check(data,budget=None):
    result = verify(data,budget)
    iterations = data.get('curve_iterations', 4096)
    if type(iterations) is not int or not 1 <= iterations <= 200000:
        raise Exhausted('curve_iterations must be an integer from 1 to 200000')
    bits = max(96, data.get('precision_bits', 80) + 48)
    try:
        reciprocal, method = reciprocal_curve_interval(result['q_budget'], iterations=iterations, bits=bits)
    except ValueError as exc:
        raise Exhausted('curve calculation needs additional resources: '+str(exc)) from exc
    curve_weight_lo = Fraction(1, 1) / reciprocal.hi
    curve_weight_hi = Fraction(1, 1) / reciprocal.lo
    a,b = map(Fraction, result['critical_weight_interval'])
    # theta=1/artanh(x) strictly decreases; above curve iff x_c<t*(q).
    if b < curve_weight_lo:
        status, valid = 'counterexample_verified', True
    elif a >= curve_weight_hi:
        status, valid = 'not_a_counterexample', False
    else:
        status, valid = 'inconclusive', None
    result.update(status=status, valid=valid, network_valid=True,
                  candidate_weight_interval=list(map(str, (curve_weight_lo, curve_weight_hi))),
                  curve_method=method, curve_iterations=iterations,
                  conjecture_resolved=(status=='counterexample_verified'))
    return result


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission', type=Path)
    parser.add_argument('--work-limit', type=int, default=5000000)
    parser.add_argument('--seconds', type=float, default=120)
    args=parser.parse_args()
    try:
        if args.work_limit<1 or args.seconds<=0:
            raise Invalid('positive resource budgets required')
        path = args.submission/'network.json'
        if not path.is_file() or path.is_symlink():
            raise Invalid('network.json must be a regular file')
        if path.stat().st_size > 16777216:
            raise Exhausted('input exceeds 16 MiB file budget')
        data=json.loads(path.read_text(),object_pairs_hook=unique_object,
                        parse_int=parse_integer_token,parse_constant=reject_constant)
        result=check(data,Budget(args.work_limit,args.seconds))
    except Exhausted as exc:
        result={'status':'inconclusive','valid':None,'reason':str(exc),'conjecture_resolved':False}
    except (Invalid, ValueError, TypeError, KeyError, OSError, ArithmeticError, RecursionError) as exc:
        result={'status':'invalid_submission','valid':False,'reason':str(exc),'conjecture_resolved':False}
    print(json.dumps(result,sort_keys=True))

if __name__=='__main__':main()
