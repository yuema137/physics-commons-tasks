#!/usr/bin/env python3
"""Kernel-check pressure bounds for the submitted continuum channel geometry."""
from __future__ import annotations
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)
from fractions import Fraction

ROOT = Path(__file__).resolve().parents[1]
PIN = 'de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'
VERSION = '4.34.0-rc1'
CLAIM_KIND = 'regular-primary-branch'
AXIOMS = {'propext','Classical.choice','Quot.sound'}
# Reviewed task-owned files only. Candidate files cannot add to this catalog.
FROZEN_MODULES = frozenset({
    'Definitions','PrimaryDefinitions','WeakVelocity','WeakPoiseuille','Poiseuille',
    'ChannelPoincare','ChannelPoincareLift','EnergyAlgebra','EnergyZero','CellZero',
    'RotationalCoercivity','PoiseuilleContinuity','VelocityDifference',
    'RelativeEnergy','StraightEnergy','GradientRecovery','PrimaryPoiseuille',
})

def local_imports(source):
    names=[]
    for line in source_code(source).splitlines():
        match=re.match(r'^\s*(?:public\s+)?import\s+(.+)$',line)
        if not match:continue
        for name in match.group(1).split():
            if name in FROZEN_MODULES or name=='Instance':names.append(name)
            elif not re.fullmatch(r'Mathlib(?:\.[A-Za-z_][A-Za-z_0-9]*)*',name):
                raise ValueError('import outside frozen target and pinned Mathlib: '+name)
    return names

def frozen_bundle(roots):
    ordered=[];snapshot={};visiting=set()
    def visit(name):
        if name=='Instance':return
        if name in snapshot:return
        if name in visiting:raise ValueError('cyclic frozen module dependency: '+name)
        if name not in FROZEN_MODULES:raise ValueError('unrecognized frozen module: '+name)
        path=ROOT/'lean'/(name+'.lean')
        if not path.is_file() or path.is_symlink():raise ValueError('missing frozen module: '+name)
        visiting.add(name);data=path.read_bytes()
        for dependency in local_imports(data.decode()):
            if dependency=='Instance':raise ValueError('frozen model cannot depend on candidate Instance')
            visit(dependency)
        visiting.remove(name);snapshot[name]=data;ordered.append(name)
    for root in roots:visit(root)
    return ordered,snapshot

def source_code(source):
    out=[];i=0;depth=0
    while i<len(source):
        if depth:
            if source.startswith('/-',i):depth+=1;i+=2
            elif source.startswith('-/',i):depth-=1;i+=2
            else:i+=1
        elif source.startswith('/-',i):depth=1;i+=2
        elif source.startswith('--',i):
            j=source.find('\n',i);i=len(source) if j<0 else j;out.append('\n')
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
    code=source_code(source)
    if '«' in code or '»' in code:raise ValueError('quoted command identifiers unsupported')
    forbidden=r'\b(axiom|sorry|sorryAx|admit|native_decide|ofReduceBool|ofReduceNat|unsafe|initialize|builtin_initialize|elab|elab_rules|macro|macro_rules|syntax|notation|infix|infixl|infixr|prefix|postfix|declare_syntax_cat|run_tac|run_meta|run_elab|run_cmd|meta|attribute|implemented_by|extern|Lean|IO|EIO|BaseIO|System|ST|EST)\b'
    found=re.search(forbidden,code)
    if found:raise ValueError('unsupported proof-source construct: '+found.group())
    if '#' in code or '@[' in code:raise ValueError('executable commands and registered attributes unsupported')
    # Imports are a single-line prelude. This also rejects continued imports
    # whose second module could otherwise escape the allow-list.
    prelude=True
    for line in code.splitlines():
        stripped=line.strip()
        if not stripped:continue
        if stripped.startswith('import '):
            if not prelude:raise ValueError('imports must precede declarations')
            for name in stripped.split()[1:]:
                if name not in FROZEN_MODULES and name!='Instance' and not re.fullmatch(r'Mathlib(?:\.[A-Za-z_][A-Za-z_0-9]*)*',name):
                    raise ValueError('import outside frozen target and pinned Mathlib: '+name)
        else:
            if re.search(r'\bimport\b',stripped):raise ValueError('imports must occupy one line')
            if re.fullmatch(r'[A-Za-z_][A-Za-z_0-9.]*',stripped) and prelude:
                raise ValueError('continued imports unsupported')
            prelude=False

def literal(q):
    q=Fraction(q)
    return f'(({q.numerator}:ℝ)/({q.denominator}:ℝ))'

def instance_source(triangles,bounds,reynolds,*,endpoint=False):
    def point(p):return '('+literal(p[0])+','+literal(p[1])+')'
    ts=['('+','.join(point(p) for p in tri)+')' for tri in triangles]
    fLo,fHi=map(Fraction,bounds['forward']);rLo,rHi=map(Fraction,bounds['reverse'])
    model='Definitions' if endpoint else 'PrimaryDefinitions'
    claim='EndpointClaim' if endpoint else 'ContinuumClaim'
    return ('import '+model+'\nnamespace TeslaInstance\n'
            'noncomputable def obstacles : TeslaContinuum.Obstacles := ['+','.join(ts)+']\n'
            'def claim : Prop := TeslaContinuum.'+claim+' obstacles '+
            ' '.join(literal(q) for q in (reynolds,fLo,fHi,rLo,rHi))+'\n'
            'end TeslaInstance\n')

def run(args,cwd,env,timeout=600):
    proc=subprocess.run(args,cwd=cwd,env=env,text=True,stdout=subprocess.PIPE,
                        stderr=subprocess.STDOUT,timeout=timeout)
    output=proc.stdout.replace(str(cwd),'<proof-workdir>')
    if len(output)>262144:raise ValueError('compiler output budget exhausted')
    if proc.returncode:raise ValueError('Lean command failed ('+Path(args[0]).name+' '+ ' '.join(args[1:])+', exit '+str(proc.returncode)+'):\n'+output[-10000:])
    return output

def verify_claim(submission,triangles,bounds,reynolds=Fraction(10),*,control=False):
    started=time.monotonic()
    library=Path(os.environ.get('TESLA_MATHLIB_ROOT',os.environ.get('IYPT_MATHLIB_ROOT','/opt/mathlib'))).resolve()
    revision=subprocess.check_output(['git','rev-parse','HEAD'],cwd=library,text=True).strip()
    if revision!=PIN:raise ValueError('Mathlib revision mismatch')
    prefix=os.environ.get('IYPT_LEAN_PREFIX')
    if not prefix:
        guesses=[Path('/opt/lean'),Path.home()/('.elan/toolchains/leanprover--lean4---v'+VERSION)]
        prefix=next((str(p) for p in guesses if (p/'bin/lean').is_file()),None)
    if not prefix:raise ValueError('set IYPT_LEAN_PREFIX to the pinned Lean installation')
    lean=Path(prefix)/'bin/lean';checker=Path(prefix)/'bin/leanchecker'
    version=subprocess.check_output([str(lean),'--version'],text=True).strip()
    if f'version {VERSION},' not in version:raise ValueError('Lean version mismatch')
    paths=os.pathsep.join(str(p.resolve()) for p in [library/'.lake/build/lib/lean', *sorted((library/'.lake/packages').glob('*/.lake/build/lib/lean'))])
    with tempfile.TemporaryDirectory(prefix='tesla-continuum-') as directory:
        work=Path(directory)
        env=dict(os.environ,LEAN_PATH=str(work)+os.pathsep+paths,TMPDIR=directory)
        instance=instance_source(triangles,bounds,reynolds,endpoint=control)
        (work/'Instance.lean').write_text(instance)
        if control:
            source=('import Instance\nimport Poiseuille\nnamespace Candidate\n'
                    'theorem solution : TeslaInstance.claim := by\n'
                    '  simpa only [TeslaInstance.claim, TeslaInstance.obstacles, div_one] using\n'
                    '    TeslaContinuum.straightClaim 10 (by norm_num)\n'
                    'end Candidate\n')
        else:
            path=Path(submission)/'Solution.lean'
            if not path.is_file() or path.is_symlink() or path.stat().st_size>8*1024**2:
                raise ValueError('Solution.lean must be a regular file of at most 8 MiB')
            source=path.read_text()
            admit_source(source)
        (work/'Solution.lean').write_text(source)
        roots=local_imports(instance)+local_imports(source)
        if control:roots+=['PrimaryDefinitions','Poiseuille']
        frozen_modules,snapshot=frozen_bundle(roots)
        for name,data in snapshot.items():(work/(name+'.lean')).write_bytes(data)
        modules=frozen_modules+['Instance']
        logs={}
        for module in modules:
            logs[module]=run([str(lean),'-j2','-M4096','-o',module+'.olean',module+'.lean'],work,env)
        if control:
            negative=('import Poiseuille\nopen TeslaContinuum\n'
                      'example : ClassicalSteady [] 10 1 { poiseuille 1 with gradient := 2 } := by\n'
                      '  exact poiseuille_steady 1 10\n')
            (work/'FalsePDE.lean').write_text(negative)
            try:
                run([str(lean),'-j2','-M4096','FalsePDE.lean'],work,env)
            except ValueError as exc:
                if 'type mismatch' not in str(exc).lower():raise
                logs['FalsePDE']='Rejected: Poiseuille velocity with wrong pressure gradient.'
            else:raise ValueError('false PDE negative control unexpectedly accepted')
            (work/'PrimaryInstance.lean').write_text(instance_source(triangles,bounds,reynolds))
            logs['PrimaryInstance']=run([str(lean),'-j2','-M4096','-o','PrimaryInstance.olean','PrimaryInstance.lean'],work,env)
            (work/'FalsePrimary.lean').write_text(
                'import PrimaryInstance\nimport Poiseuille\n'
                'example : TeslaInstance.claim := by\n'
                '  exact TeslaContinuum.straightClaim 10 (by norm_num)\n')
            try:
                run([str(lean),'-j2','-M4096','FalsePrimary.lean'],work,env)
            except ValueError as exc:
                if 'type mismatch' not in str(exc).lower():raise
                logs['FalsePrimary']='Rejected: endpoint PDE proof does not establish primary branch.'
            else:raise ValueError('endpoint-only proof unexpectedly established primary branch')
        logs['Solution']=run([str(lean),'-j2','-M4096','-o','Solution.olean','Solution.lean'],work,env)
        (work/'Audit.lean').write_text(
            'import Instance\nimport Solution\n'
            'theorem checkedPressureClaim : TeslaInstance.claim := Candidate.solution\n'
            '#print axioms checkedPressureClaim\n')
        audit=run([str(lean),'-j2','-M4096','-o','Audit.olean','Audit.lean'],work,env)
        logs['Audit']=audit
        matches=re.findall(r"'checkedPressureClaim' depends on axioms:\s*\[([^\]]*)\]",audit,re.S)
        no_axioms="'checkedPressureClaim' does not depend on any axioms" in audit
        if len(matches)+(1 if no_axioms else 0)!=1:raise ValueError('ambiguous or missing axiom audit')
        axioms=set() if no_axioms else {a.strip() for a in matches[0].split(',') if a.strip()}
        if not axioms<=AXIOMS:raise ValueError('unapproved axioms: '+', '.join(sorted(axioms-AXIOMS)))
        replay_modules=modules+['Solution','Audit']
        # leanchecker spawns one independent import environment per argument.
        # Sequential calls preserve all checks without multiplying peak memory.
        replay_started=time.monotonic()
        replay_parts=[]
        for module in replay_modules:
            remaining=600-(time.monotonic()-replay_started)
            if remaining<=0:raise ValueError('kernel replay total wall-time budget exhausted')
            replay_parts.append(run([str(checker),'-v',module],work,env,timeout=remaining))
        replay='\n'.join(replay_parts)
        if re.findall(r'^replaying (\S+)$',replay,re.M)!=replay_modules:
            raise ValueError('kernel replay did not report all target modules')
        if (work/'Instance.lean').read_bytes()!=instance.encode():raise ValueError('generated instance changed')
        for name,data in snapshot.items():
            if (ROOT/'lean'/(name+'.lean')).read_bytes()!=data or (work/(name+'.lean')).read_bytes()!=data:
                raise ValueError('frozen module changed: '+name)
        return {'valid':True,'status':('endpoint_pde_control_verified' if control else 'primary_branch_pressure_bounds_verified'),
                'lean_version':version,'mathlib_commit':PIN,'axioms':sorted(axioms),
                'definition_sha256':hashlib.sha256(snapshot['Definitions']).hexdigest(),
                'model_module_sha256':{name:hashlib.sha256(data).hexdigest() for name,data in snapshot.items()},
                'kernel_modules':replay_modules,
                'instance_sha256':hashlib.sha256((work/'Instance.lean').read_bytes()).hexdigest(),
                'kernel_replay':replay,'compiler_log':logs,
                'elapsed_seconds':round(time.monotonic()-started,3)}

if __name__=='__main__':
    try:
        result=verify_claim(None,[],{'forward':['6','6'],'reverse':['6','6']},control=True)
    except (ValueError,OSError,subprocess.SubprocessError) as exc:
        result={'valid':False,'status':'proof_not_verified','reason':str(exc)}
    print(json.dumps(result,ensure_ascii=False,sort_keys=True))
