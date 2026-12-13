#!/usr/bin/env python3
"""Kernel-check a proof of existence or nonexistence of the parametric hybrid cluster question.

No numerical return residual is accepted as a proof. The pinned Mathlib library
is preinstalled; the checker does not download dependencies while checking.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
MATHLIB_COMMIT = 'de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'
LEAN_VERSION = '4.34.0-rc1'
ALLOWED_AXIOMS = {'propext','Classical.choice','Quot.sound'}
MAX_SOURCE = 2 * 1024**2


def stripped(source):
    # Nested Lean comments and strings are ignored by the
    # source admission scan. The actual transitive axiom audit is kernel-side.
    out=[];i=0;depth=0
    while i<len(source):
        if depth:
            if source.startswith('/-',i):depth+=1;i+=2
            elif source.startswith('-/',i):depth-=1;i+=2
            else:i+=1
        elif source.startswith('/-',i):depth=1;i+=2
        elif source.startswith('--',i):
            j=source.find('\n',i);i=len(source) if j<0 else j
            out.append('\n')
        elif source[i]=='"':
            i+=1
            while i<len(source):
                if source[i]=='\\':i+=2
                elif source[i]=='"':i+=1;break
                else:i+=1
            out.append(' ')
        else:out.append(source[i]);i+=1
    if depth:raise ValueError('unclosed Lean comment')
    return ''.join(out)


def admit_source(source):
    code=stripped(source)
    if '«' in code or '»' in code:
        raise ValueError('quoted command identifiers are outside the proof interface')
    forbidden=r'\b(axiom|sorry|sorryAx|admit|native_decide|ofReduceBool|ofReduceNat|unsafe|initialize|builtin_initialize|elab|elab_rules|macro|macro_rules|syntax|run_tac|run_meta|run_elab|run_cmd|meta|set_option|attribute|implemented_by|extern|Lean|IO|EIO|BaseIO|System|ST|EST)\b'
    hit=re.search(forbidden,code)
    if hit:raise ValueError('unsupported proof-source construct: '+hit.group())
    if '#' in code or '@[' in code:
        raise ValueError('submitted commands and registered attributes are not permitted')
    for line in code.splitlines():
        if re.match(r'^\s*import\b',line):
            for name in line.split()[1:]:
                if name!='Definitions' and not re.fullmatch(r'Mathlib(?:\.[A-Za-z_][A-Za-z_0-9]*)*',name):
                    raise ValueError('import outside Definitions or pinned Mathlib: '+name)


def run(args,cwd,env,timeout=600):
    result=subprocess.run(args,cwd=cwd,env=env,text=True,stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT,timeout=timeout)
    if len(result.stdout)>256000:raise ValueError('compiler output limit exceeded')
    return result.returncode,result.stdout


def environment():
    lib=Path(os.environ.get('IYPT_MATHLIB_ROOT','/opt/mathlib')).resolve()
    if not (lib/'lake-manifest.json').is_file():
        raise ValueError('pinned Mathlib is not installed; set IYPT_MATHLIB_ROOT')
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=lib,text=True).strip()
    if revision!=MATHLIB_COMMIT:raise ValueError('Mathlib revision mismatch')
    prefix=subprocess.check_output(['lean','--print-prefix'],cwd=lib,text=True).strip()
    lean=Path(prefix)/'bin/lean';checker=Path(prefix)/'bin/leanchecker'
    version=subprocess.check_output([str(lean),'--version'],cwd=lib,text=True)
    if 'version '+LEAN_VERSION+',' not in version:raise ValueError('Lean toolchain version mismatch')
    manifest=json.loads((lib/'lake-manifest.json').read_text())
    roots=[lib]+[lib/'.lake/packages'/p['name'] for p in manifest['packages']]
    paths=os.pathsep.join(str(root/'.lake/build/lib/lean') for root in roots)
    return lean,checker,paths,version.strip()


def audited_axioms(output,name='checked_result'):
    match=re.search(r"'"+re.escape(name)+r"' depends on axioms:\s*\[([^\]]*)\]",output,re.S)
    no_axioms="'"+name+"' does not depend on any axioms" in output
    if not match and not no_axioms:
        raise ValueError('trusted axiom audit did not produce a recognized result')
    axioms=set() if no_axioms else {a.strip() for a in match.group(1).split(',') if a.strip()}
    if not axioms<=ALLOWED_AXIOMS:
        raise ValueError('unapproved transitive axioms: '+','.join(sorted(axioms)))
    return axioms


def check_proof(source,kind):
    admit_source(source)
    if kind not in ('existence','nonexistence'):
        raise ValueError('claim_kind must be existence or nonexistence')
    lean,replay,paths,version=environment()
    goal='Metronome.NewClusterMotion'
    if kind=='nonexistence':goal='¬ '+goal
    with tempfile.TemporaryDirectory(prefix='metronome-proof-') as temp:
        work=Path(temp);env=dict(os.environ)
        env['LEAN_PATH']=str(work)+os.pathsep+paths
        shutil.copyfile(ROOT/'lean/Definitions.lean',work/'Definitions.lean')
        (work/'Solution.lean').write_text(source)
        (work/'Audit.lean').write_text('import Solution\n'
            f'theorem checked_result : {goal} := Candidate.solution\n'
            '#print axioms checked_result\n')
        logs=[]
        for module in ('Definitions','Solution','Audit'):
            args=[str(lean),'-j2','-M4096','-DmaxHeartbeats=0','-R',str(work),'-o',str(work/(module+'.olean')),str(work/(module+'.lean'))]
            rc,out=run(args,work,env)
            logs.append({'stage':module,'returncode':rc,'output':out})
            if rc:
                return {'valid':False,'claim_kind':kind,'message':'Lean rejected '+module,
                        'log':logs,'lean_version':version}
        last=logs[-1]['output']
        axioms=audited_axioms(last)
        # Replay each submitted/local module's declarations from its imported
        # environment. Mathlib itself is the pinned trusted dependency.
        rc,out=run([str(replay),'Definitions','Solution','Audit'],work,env)
        logs.append({'stage':'kernel_replay','returncode':rc,'output':out})
        if rc:
            return {'valid':False,'claim_kind':kind,'message':'kernel replay failed','log':logs}
        return {'valid':True,'claim_kind':kind,'result':
                'stable_motion_with_more_than_five_clusters_exists' if kind=='existence' else
                'no_such_motion_for_any_admitted_population_and_parameters',
                'axioms':sorted(axioms),'lean_version':version,'mathlib_commit':MATHLIB_COMMIT,
                'definitions_sha256':hashlib.sha256((ROOT/'lean/Definitions.lean').read_bytes()).hexdigest(),
                'solution_sha256':hashlib.sha256(source.encode()).hexdigest(),'log':logs}


def main():
    start=time.monotonic()
    try:
        if len(sys.argv)!=2:raise ValueError('usage: python verifier/check.py SUBMISSION_DIRECTORY')
        directory=Path(sys.argv[1])
        info=json.loads((directory/'claim.json').read_text())
        if set(info)!={'claim_kind'}:raise ValueError('claim.json must contain only claim_kind')
        path=directory/'Solution.lean'
        if not path.is_file() or path.is_symlink():raise ValueError('Solution.lean must be a regular file')
        if path.stat().st_size>MAX_SOURCE:raise ValueError('Solution.lean exceeds 2 MiB')
        result=check_proof(path.read_text(),info['claim_kind'])
    except (OSError,ValueError,KeyError,subprocess.SubprocessError) as exc:
        result={'valid':False,'message':str(exc)}
    result['elapsed_seconds']=round(time.monotonic()-start,3)
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
