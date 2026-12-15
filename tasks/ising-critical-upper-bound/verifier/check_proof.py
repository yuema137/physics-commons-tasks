#!/usr/bin/env python3
"""Verify only lower-degree exclusion; a proof alone does not establish a minimum."""
import argparse,json,hashlib
from pathlib import Path
from check_witness import parse_claim,read_json
ROOT=Path(__file__).resolve().parents[1]

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('submission',type=Path);a=p.parse_args()
    try:
        q0=parse_claim(read_json(a.submission/'claim.json',4096))
        try:
            from safe_proof_worker import verify_proof
        except ImportError:result={'proof_verified':False,'status':'proof_worker_unavailable'}
        else:result=verify_proof(a.submission,q0,ROOT/'proof/Challenge.lean')
        expected=hashlib.sha256((ROOT/'proof/Challenge.lean').read_bytes()).hexdigest()
        good=(result.get('proof_verified') is True and type(result.get('q0')) is int and result['q0']==q0 and result.get('challenge_sha256')==expected)
        result.update(valid=good,minimum_degree_verified=False,research_target_met=False,minimum_degree_lower_bound=q0 if good else None)
    except Exception as e:
        result={'proof_verified':False,'minimum_degree_verified':False,'research_target_met':False,'status':'proof_not_verified','reason':type(e).__name__+': '+str(e)}
    print(json.dumps(result,sort_keys=True))
    return 0 if result.get('valid') is True else 2 if result.get('status')=='proof_worker_unavailable' else 1
if __name__=='__main__':raise SystemExit(main())
