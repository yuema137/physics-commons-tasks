"""Run finite benchmark-revision controls; creates no new scientific result."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent

def run(name,args,expected_code,expected_valid):
    command=[sys.executable,'verifier/check_uniform.py',*args]
    start=time.monotonic()
    p=subprocess.run(command,cwd=ROOT,text=True,capture_output=True,timeout=300)
    elapsed=time.monotonic()-start
    (OUT/(name+'.stdout.json')).write_text(p.stdout)
    (OUT/(name+'.stderr.txt')).write_text(p.stderr)
    data=json.loads(p.stdout)
    expected=p.returncode==expected_code and data.get('valid') is expected_valid
    if name=='benchmark-M-rejects-smoke':
        expected=expected and 'transport' in data.get('reason','')
    if name=='two-reference-default-budget':
        expected=expected and data['work_units']>10000000000 and len(data['verified_references'])==2
    result={'name':name,'arguments':args,'returncode':p.returncode,
            'elapsed_seconds':elapsed,'expected_outcome':expected,'result':data}
    (OUT/(name+'.json')).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(name,expected,round(elapsed,2),flush=True)
    if not expected:raise RuntimeError('control failed: '+name)
    return {k:v for k,v in result.items() if k!='result'}

results=[]
results.append(run('resource-exhaustion',['examples/uniform-cube','--domain','instances/uniform-cube-domain.json','--work','1'],2,None))
results.append(run('smoke-positive',['examples/uniform-cube','--domain','instances/uniform-cube-domain.json'],0,True))
results.append(run('benchmark-M-rejects-smoke',['examples/uniform-cube','--domain','instances/uniform-benchmark-M.json'],1,False))
with tempfile.TemporaryDirectory(prefix='uniform-two-references-') as tmp:
    family=Path(tmp)
    for i in (0,1):shutil.copytree(ROOT/'examples/uniform-cube/references/cube',family/('reference-'+str(i)))
    data=json.loads((ROOT/'examples/uniform-cube/family.json').read_text())
    data['references']=['reference-0','reference-1'];data['cover']['right']['reference']=1
    (family/'family.json').write_text(json.dumps(data))
    (OUT/'two-reference-family.json').write_text(json.dumps(data,indent=2)+'\n')
    results.append(run('two-reference-default-budget',[str(family),'--domain','instances/uniform-cube-domain.json'],0,True))
(OUT/'controls-summary.json').write_text(json.dumps(results,indent=2)+'\n')
