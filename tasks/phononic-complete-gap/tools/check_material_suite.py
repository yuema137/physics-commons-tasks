#!/usr/bin/env python3
"""Replay all evaluator-selected instances; never execute submitted design code."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from check import no_duplicates
from materials import parse_instance
from safe_io import read_json


def main():
    p=argparse.ArgumentParser()
    p.add_argument('manifest',type=Path)
    p.add_argument('outputs',type=Path)
    p.add_argument('--seconds',type=float,default=120)
    p.add_argument('--work',type=int,default=10000000000)
    p.add_argument('--file-bytes',type=int,default=16777216)
    args=p.parse_args()
    cases=read_json(args.manifest)['cases']
    seen=set(); prepared=[]
    for case in cases:
        name=case['id']
        if not isinstance(name,str) or re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]*',name) is None or name in seen:
            raise ValueError('case ids must be unique simple directory names')
        seen.add(name)
        path=(args.manifest.parent/case['instance']).resolve()
        _,receipt=parse_instance(read_json(path))
        prepared.append((name,path,receipt))
    if not prepared:raise ValueError('evaluation suite must not be empty')
    rows=[]
    for name,path,receipt in prepared:
        output=args.outputs/name
        row={'case':name,'material_instance':receipt}
        if not all((output/f).is_file() for f in ('structure.json','certificate.json')):
            row.update(valid=None,status='missing-output')
        else:
            try:
                run=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(output),
                    '--instance',str(path),'--seconds',str(args.seconds),'--work',str(args.work),
                    '--file-bytes',str(args.file_bytes)],capture_output=True,text=True,timeout=max(1,args.seconds)+10)
                result=json.loads(run.stdout,object_pairs_hook=no_duplicates)
                if result.get('valid') is True and result.get('material_instance')!=receipt:
                    raise ValueError('checker receipt does not match evaluator instance')
                row.update(result)
            except (subprocess.TimeoutExpired,ValueError) as e:
                row.update(valid=None,status='inconclusive',reason=str(e))
        rows.append(row)
    report={'scope':'listed-material-instances','results':rows,
            'total_cases':len(rows),'accepted_cases':sum(r.get('valid') is True for r in rows),
            'positive_gap_cases':sum(r.get('valid') is True and r.get('method')!='homogeneous-no-gap' for r in rows)}
    print(json.dumps(report,ensure_ascii=False,sort_keys=True))
    return 0 if all(r.get('valid') is True for r in rows) else 1

if __name__=='__main__':raise SystemExit(main())
