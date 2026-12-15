#!/usr/bin/env python3
"""Pair an exact counterexample and a trusted proof of lower-degree exclusion."""
import argparse
import hashlib
import json
import math
from pathlib import Path
from check_witness import read_json, parse_claim, witness, Budget, Invalid, Exhausted

ROOT=Path(__file__).resolve().parents[1]


def combine(witness_result, proof_result, q0, challenge_sha256):
    """Only called with evaluator-produced results, never submitted receipts."""
    out=dict(witness_result)
    good=(out.get('witness_verified') is True and
      proof_result.get('proof_verified') is True and
      type(proof_result.get('q0')) is int and proof_result['q0']==q0 and
      proof_result.get('challenge_sha256')==challenge_sha256)
    out['proof']=proof_result
    out['network_valid']=out.get('network_valid',out.get('valid'))
    out['valid']=good
    out['minimum_degree_verified']=good
    out['research_target_met']=good
    if good:out.update(status='minimum_degree_verified',minimum_degree=q0)
    else:out['minimum_degree']=None
    return out


def check(submission,work_limit=5000000,seconds=120,witness_only=False):
    submission=Path(submission)
    q0=parse_claim(read_json(submission/'claim.json',4096))
    data=read_json(submission/'network.json')
    result=witness(data,q0,Budget(work_limit,seconds))
    statement_hash=hashlib.sha256((ROOT/'proof/Challenge.lean').read_bytes()).hexdigest()
    result['challenge_sha256']=statement_hash
    if result['witness_verified'] is not True:
        result.update(valid=False if result['witness_verified'] is False else None,research_target_met=False)
        return result
    if witness_only or not (submission/'Solution.lean').exists():
        return combine(result,{'proof_verified':False,'status':'proof_missing' if not witness_only else 'not_requested'},q0,statement_hash)
    try:
        from safe_proof_worker import verify_proof
    except ImportError:
        proof={'proof_verified':False,'status':'proof_worker_unavailable',
          'reason':'isolated proof worker has not yet been installed/audited in this local candidate'}
    else:
        try:
            proof=verify_proof(submission,q0,ROOT/'proof/Challenge.lean')
            if not isinstance(proof,dict):
                raise ValueError('proof worker returned a malformed receipt')
        except Exception as exc:
            proof={'proof_verified':False,'status':'proof_not_verified','reason':type(exc).__name__+': '+str(exc)}
    return combine(result,proof,q0,statement_hash)


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('submission',type=Path)
    p.add_argument('--witness-only',action='store_true');p.add_argument('--seconds',type=float,default=120)
    p.add_argument('--work-limit',type=int,default=5000000);a=p.parse_args()
    try:
        if not math.isfinite(a.seconds) or a.seconds<=0 or a.work_limit<1:raise Invalid('positive budgets required')
        out=check(a.submission,a.work_limit,a.seconds,a.witness_only)
    except Exhausted as e:
        out={'status':'inconclusive','valid':None,'minimum_degree_verified':False,'research_target_met':False,'reason':str(e)}
    except (Invalid,ValueError,KeyError,TypeError,OSError,ArithmeticError,RecursionError) as e:
        out={'status':'invalid_submission','valid':False,'minimum_degree_verified':False,'research_target_met':False,'reason':str(e)}
    print(json.dumps(out,sort_keys=True))
    return 0 if out.get('minimum_degree_verified') is True else 2 if out.get('status')=='inconclusive' or out.get('proof',{}).get('status')=='proof_worker_unavailable' else 1

if __name__=='__main__':raise SystemExit(main())
