#!/usr/bin/env python3
"""Run python3 verifier/check.py SUBMISSION_DIRECTORY."""
import argparse
import json
import sys
from pathlib import Path
from ising import Budget, Invalid, Exhausted, verify

def unique_object(pairs):
    d={}
    for k,v in pairs:
        if k in d: raise Invalid("duplicate JSON field")
        d[k]=v
    return d

def parse_integer_token(token):
    if len(token)>2500: raise Exhausted("integer token exceeds arithmetic budget")
    return int(token)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submission",type=Path)
    parser.add_argument("--work-limit",type=int,default=5000000)
    parser.add_argument("--seconds",type=float,default=120)
    args=parser.parse_args()
    try:
        if args.work_limit<1 or args.seconds<=0: raise Invalid("positive resource budgets required")
        path=args.submission/"network.json"
        if path.stat().st_size>16777216: raise Exhausted("input exceeds 16 MiB file budget")
        data=json.loads(path.read_text(),object_pairs_hook=unique_object,parse_int=parse_integer_token,parse_constant=lambda token: (_ for _ in ()).throw(Invalid("nonfinite JSON constant")))
        result=verify(data,Budget(args.work_limit,args.seconds))
    except Exhausted as e: result={"status":"inconclusive","valid":None,"reason":str(e)}
    except (Invalid,ValueError,KeyError,TypeError,OSError,OverflowError,RecursionError) as e:
        result={"status":"invalid","valid":False,"reason":str(e)}
    print(json.dumps(result,indent=2))
    return 0 if result["status"]=="verified" else 2 if result["status"]=="inconclusive" else 1

if __name__=="__main__": sys.exit(main())
