#!/usr/bin/env python3
"""Check the known no-hole response, not the open monotonicity statement."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from verifier.check_proof import PIN,LEAN_VERSION,command,axiom_audit


def check():
    library=Path(os.environ.get('VDP_MATHLIB_ROOT','/opt/mathlib'))
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=library,text=True).strip()
    if revision!=PIN:raise ValueError('Mathlib revision mismatch')
    lean=os.environ.get('VDP_LEAN',shutil.which('lean') or 'lean')
    version=subprocess.check_output([lean,'--version'],text=True).strip()
    if f'version {LEAN_VERSION},' not in version:raise ValueError('Lean version mismatch')
    prefix=Path(subprocess.check_output([lean,'--print-prefix'],text=True).strip())
    checker=os.environ.get('VDP_LEANCHECKER',str(prefix/'bin/leanchecker'))
    with tempfile.TemporaryDirectory(prefix='vdp-known-disk-') as directory:
        work=Path(directory)
        search=[work,library/'.lake/build/lib/lean',
                *sorted((library/'.lake/packages').glob('*/.lake/build/lib/lean'))]
        env=dict(os.environ,LEAN_PATH=os.pathsep.join(map(str,search)),TMPDIR=directory)
        shutil.copyfile(ROOT/'proof/Challenge.lean',work/'Challenge.lean')
        shutil.copyfile(ROOT/'trials/DiskControl.lean',work/'DiskControl.lean')
        logs=[]
        for name in ['Challenge','DiskControl']:
            logs.append(command([lean,'-j1','-M4096','-o',name+'.olean',name+'.lean'],work,env))
        first=axiom_audit(logs[-1],'knownDiskKernel')
        second=axiom_audit(logs[-1],'knownDiskResponse')
        replay=command([checker,'-v','Challenge','DiskControl'],work,env,timeout=600)
        if set(re.findall(r'^replaying (\S+)$',replay,re.M))!={'Challenge','DiskControl'}:
            raise ValueError('missing kernel replay module')
        return {'valid':True,'status':'known_disk_response_verified',
                'research_problem_resolved':False,
                'proved':['G(0,t)=sin(pi*t)','F(0;1/4,1/2,3/4)=1'],
                'scope':'Known no-hole model control; no growing-hole monotonicity claim.',
                'axioms':sorted(set(first+second)),'kernel_replay':replay.strip(),
                'lean':version,'mathlib_commit':revision,
                'challenge_sha256':hashlib.sha256((ROOT/'proof/Challenge.lean').read_bytes()).hexdigest(),
                'control_sha256':hashlib.sha256((ROOT/'trials/DiskControl.lean').read_bytes()).hexdigest(),
                'compiler_output':logs}


if __name__=='__main__':
    try: result=check()
    except (ValueError,OSError,subprocess.SubprocessError) as exc:
        result={'valid':False,'status':'known_disk_control_not_verified','reason':str(exc)}
    print(json.dumps(result,sort_keys=True))
