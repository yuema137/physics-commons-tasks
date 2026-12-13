"""Executed physical controls; creates docs/control-results.json.

Checks the task-resolution equations and certificates, not a claimed
continuum Navier–Stokes error bound.
"""
from pathlib import Path
import json
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from check import evaluate, read_design

results={}
prefix=sys.argv[1] if len(sys.argv)>1 else 'control'
if prefix not in ('control','docker-control'):raise ValueError('output prefix')
for name in ('straight','baffle','mirror','symmetric'):
    start=time.monotonic()
    print('certifying',name,flush=True)
    result=evaluate(read_design(ROOT/'examples'/name))
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    assert result['valid'],result
    results[name]=result
    (ROOT/f'docs/{prefix}-results.json').write_text(json.dumps(results,indent=2)+'\n')

def bound(name,quantity,key):
    from fractions import Fraction
    return Fraction(results[name][quantity][key+'_exact'])

assert bound('straight','diodicity','lower')<=1<=bound('straight','diodicity','upper')
assert bound('symmetric','diodicity','lower')<=1<=bound('symmetric','diodicity','upper')
assert bound('baffle','diodicity','lower')>1
assert bound('mirror','diodicity','upper')<1
for a,b in [('forward_pressure_drop','reverse_pressure_drop'),('reverse_pressure_drop','forward_pressure_drop')]:
    assert max(bound('baffle',a,'lower'),bound('mirror',b,'lower'))<=min(bound('baffle',a,'upper'),bound('mirror',b,'upper'))
print('all pressure, reciprocity, rectification and reflection controls passed',flush=True)
