#!/usr/bin/env python3
"""Verify continuum fluidic-diode geometry and a Lean pressure certificate."""
import importlib.util
import json
from pathlib import Path
import signal
import sys
import subprocess
import time
from geometry import load_design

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

def evaluate(submission):
    previous=signal.signal(signal.SIGALRM,timeout);signal.alarm(GEOMETRY_SECONDS)
    try:design=load_design(submission)
    finally:signal.alarm(0);signal.signal(signal.SIGALRM,previous)
    evidence=backend()(Path(submission),design['triangles'],design['bounds'],reynolds=design['reynolds'])
    if not isinstance(evidence,dict):raise RuntimeError('proof backend returned an unsupported result')
    if not evidence.get('valid',False):return {'valid':False,'status':'proof_not_verified','proof':evidence}
    f=design['bounds']['forward'];r=design['bounds']['reverse']
    return {'valid':True,'status':'continuum_certificate_verified','model':'periodic-continuum-navier-stokes-v1',
            'reynolds':rational_text(design['reynolds']),
            'forward_pressure_drop':{'lower_exact':rational_text(f[0]),'upper_exact':rational_text(f[1])},
            'reverse_pressure_drop':{'lower_exact':rational_text(r[0]),'upper_exact':rational_text(r[1])},
            'diodicity':{'lower_exact':rational_text(r[0]/f[1]),'upper_exact':rational_text(r[1]/f[0])},
            'improves_reciprocal_channel':r[0]>f[1],
            'instance_sha256':design['instance_sha256'],'obstacle_count':len(design['polygons']),
            'triangle_count':len(design['triangles']),'proof':evidence}

def main():
    start=time.monotonic()
    if len(sys.argv)!=2:
        print(json.dumps({'valid':False,'status':'invalid_input','reason':'usage: check.py SUBMISSION_DIRECTORY'}));return 2
    try:result=evaluate(sys.argv[1])
    except TimeoutError as e:result={'valid':False,'status':'resource_limit','reason':str(e)}
    except (ValueError,OSError,RuntimeError,ArithmeticError,subprocess.SubprocessError) as e:result={'valid':False,'status':'not_verified','reason':str(e)}
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    print(json.dumps(result,sort_keys=True))
    return 0 if result['valid'] else 1

if __name__=='__main__':raise SystemExit(main())
