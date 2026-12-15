#!/usr/bin/env python3
"""Verify continuum fluidic-diode geometry and a Lean pressure certificate."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import signal
import sys
import subprocess
import time
from geometry import load_design, rational

ROOT=Path(__file__).resolve().parents[1]
GEOMETRY_SECONDS=300

def rational_text(x):return f'{x.numerator}/{x.denominator}'
def timeout(signum,frame):raise TimeoutError('geometry processing exceeded its 300 second compute budget')

def backend():
    path=ROOT/'tools/check_continuum_proof.py'
    if not path.is_file():raise RuntimeError('continuum proof backend has not been installed')
    spec=importlib.util.spec_from_file_location('tesla_continuum_backend',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    if getattr(module,'CLAIM_KIND',None)!='regular-primary-branch':
        raise RuntimeError('the regular-primary-branch continuum proof backend is not yet installed')
    return module.verify_claim

def load_benchmark(path):
    """Read an evaluator-selected operating condition, separate from the candidate."""
    path=Path(path)
    if not path.is_file() or path.is_symlink() or path.stat().st_size>65536:
        raise ValueError('benchmark must be a regular JSON file of at most 64 KiB')
    def pairs(items):
        result={}
        for key,value in items:
            if key in result:raise ValueError('duplicate benchmark JSON key')
            result[key]=value
        return result
    data=json.loads(path.read_text(encoding='utf-8'),object_pairs_hook=pairs)
    if not isinstance(data,dict) or set(data)!={'schema','id','reynolds'} or data['schema']!='tesla-reynolds-benchmark-v1':
        raise ValueError('expected benchmark schema, id and reynolds')
    if not isinstance(data['id'],str) or not data['id'] or len(data['id'])>128 or not data['id'].isascii():
        raise ValueError('benchmark id must be a nonempty ASCII string of at most 128 characters')
    re=rational(data['reynolds'])
    if re<=0:raise ValueError('benchmark Reynolds number must be positive')
    canonical={'schema':data['schema'],'id':data['id'],'reynolds':rational_text(re)}
    canonical['sha256']=hashlib.sha256(json.dumps(canonical,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    return re,canonical

def evaluate(submission,benchmark=None):
    previous=signal.signal(signal.SIGALRM,timeout);signal.alarm(GEOMETRY_SECONDS)
    try:
        selected=load_benchmark(benchmark) if benchmark is not None else None
        design=load_design(submission)
        if selected is not None and design['reynolds']!=selected[0]:
            raise ValueError('submitted Reynolds parameter does not match the external benchmark')
    finally:signal.alarm(0);signal.signal(signal.SIGALRM,previous)
    evidence=backend()(Path(submission),design['triangles'],design['bounds'],reynolds=design['reynolds'])
    if not isinstance(evidence,dict):raise RuntimeError('proof backend returned an unsupported result')
    if not evidence.get('valid',False):return {'valid':False,'status':'proof_not_verified','proof':evidence}
    f=design['bounds']['forward'];r=design['bounds']['reverse']
    return {'valid':True,'status':'continuum_certificate_verified','model':'periodic-continuum-navier-stokes-v1',
            'reynolds':rational_text(design['reynolds']),
            'evaluation_track':'fixed_re_optimization' if selected else 'strict_rectification_existence',
            'benchmark':selected[1] if selected else None,
            'existence_target_met':r[0]>f[1],
            'certified_optimization_score':rational_text(r[0]/f[1]) if selected else None,
            'forward_pressure_drop':{'lower_exact':rational_text(f[0]),'upper_exact':rational_text(f[1])},
            'reverse_pressure_drop':{'lower_exact':rational_text(r[0]),'upper_exact':rational_text(r[1])},
            'diodicity':{'lower_exact':rational_text(r[0]/f[1]),'upper_exact':rational_text(r[1]/f[0])},
            'improves_reciprocal_channel':r[0]>f[1],
            'instance_sha256':design['instance_sha256'],'obstacle_count':len(design['polygons']),
            'triangle_count':len(design['triangles']),'proof':evidence}

def main():
    start=time.monotonic()
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission')
    parser.add_argument('--benchmark',help='evaluator-selected fixed-Re benchmark JSON; omit for the existence target')
    args=parser.parse_args()
    try:result=evaluate(args.submission,args.benchmark)
    except TimeoutError as e:result={'valid':False,'status':'resource_limit','reason':str(e)}
    except (ValueError,OSError,RuntimeError,ArithmeticError,subprocess.SubprocessError) as e:result={'valid':False,'status':'not_verified','reason':str(e)}
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    print(json.dumps(result,sort_keys=True))
    return 0 if result['valid'] else 1

if __name__=='__main__':raise SystemExit(main())
