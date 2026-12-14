"""Negative/resource controls through the real uniform-proof CLI."""
import copy
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
ROOT=Path(__file__).resolve().parents[1]


def main():
    family=json.loads((ROOT/'examples/uniform-cube/family.json').read_text())
    cases=[]
    bad=copy.deepcopy(family)
    for key in ('left','right'):
        bad['cover'][key]['omega_lower']='49/10';bad['cover'][key]['omega_upper']='51/10'
    cases.append(('overclaimed-uniform-gap',bad,[],False,'transport',False))
    bad=copy.deepcopy(family);bad['cover']['split']='1000'
    cases.append(('partition-outside-domain',bad,[],False,'split',False))
    cases.append(('resource-exhaustion',family,['--work','0'],None,'budget',False))
    cases.append(('tampered-continuum-anchor',family,[],False,'volumes',True))
    rows=[]
    for name,data,flags,expected,reason,tamper in cases:
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/'family';shutil.copytree(ROOT/'examples/uniform-cube',out)
            (out/'family.json').write_text(json.dumps(data))
            if tamper:
                path=out/'references/cube/structure.json';structure=json.loads(path.read_text())
                structure['tetrahedra'].pop();path.write_text(json.dumps(structure))
            run=subprocess.run([sys.executable,str(ROOT/'verifier/check_uniform.py'),str(out),
                '--domain',str(ROOT/'instances/uniform-cube-domain.json')]+flags,capture_output=True,text=True,timeout=260)
            result=json.loads(run.stdout)
            passed=result.get('valid') is expected and reason in result.get('reason','')
            rows.append({'case':name,'expected_valid':expected,'result':result,'passed':passed})
    report={'results':rows,'passed':sum(r['passed'] for r in rows),'total':len(rows)}
    (ROOT/'trials/uniform-negative-controls.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps(report))
    return 0 if all(r['passed'] for r in rows) else 1

if __name__=='__main__':raise SystemExit(main())
