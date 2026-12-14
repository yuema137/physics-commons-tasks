#!/usr/bin/env python3
"""Compile a proof of the frozen statement, audit axioms, then replay its kernel terms."""
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
PIN = 'de5ce8a9a66a4aa68a9bdbb35b63a06d34d9ca11'
LEAN_VERSION = '4.34.0-rc1'
PERMITTED = {'propext','Classical.choice','Quot.sound'}


def command(args,work,env,timeout=180):
    result = subprocess.run(args,cwd=work,env=env,text=True,
                            stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    if result.returncode:
        display = [Path(args[0]).name,*args[1:]]
        raise ValueError('command failed (returncode='+str(result.returncode)+'): '+' '.join(display)+'\n'+result.stdout[-6000:])
    return result.stdout


def axiom_audit(output,name):
    escaped = re.escape(name)
    patterns = [rf"'{escaped}' depends on axioms: \[([^\]]*)\]",
                rf"'{escaped}' does not depend on any axioms"]
    found = re.search(patterns[0],output)
    if found:
        names = {x.strip() for x in found[1].split(',') if x.strip()}
    elif re.search(patterns[1],output):
        names = set()
    else:
        raise ValueError('missing axiom diagnostic for '+name)
    if names-PERMITTED:
        raise ValueError('unapproved axioms: '+', '.join(sorted(names-PERMITTED)))
    return sorted(names)


def proof_check(submission=None,self_test=False):
    library = Path(os.environ.get('ISING_MATHLIB_ROOT','/opt/mathlib'))
    revision = subprocess.check_output(['git','rev-parse','HEAD'],cwd=library,text=True).strip()
    if revision != PIN:
        raise ValueError('Mathlib checkout does not match pinned revision')
    lean = os.environ.get('ISING_LEAN',shutil.which('lean') or 'lean')
    # PATH can resolve to an elan proxy rather than the actual toolchain.
    lean_bin = Path(subprocess.check_output([lean,'--print-prefix'],text=True).strip())/'bin'
    checker = os.environ.get('ISING_LEANCHECKER',str(lean_bin/'leanchecker'))
    version = subprocess.check_output([lean,'--version'],text=True).strip()
    if f'version {LEAN_VERSION},' not in version:
        raise ValueError('Lean version does not match '+LEAN_VERSION)
    with tempfile.TemporaryDirectory(prefix='ising-proof-') as directory:
        work = Path(directory)
        challenge = ROOT/'proof/Challenge.lean'
        shutil.copyfile(challenge,work/'Challenge.lean')
        paths = [work,library/'.lake/build/lib/lean',
                 *sorted((library/'.lake/packages').glob('*/.lake/build/lib/lean'))]
        env = dict(os.environ,LEAN_PATH=os.pathsep.join(map(str,paths)),TMPDIR=directory)
        logs=[]
        logs.append(command([lean,'-j1','-M4096','-o','Challenge.olean','Challenge.lean'],work,env))
        if self_test:
            name='infrastructureControl'
            shutil.copyfile(ROOT/'proof/Controls.lean',work/'Controls.lean')
            logs.append(command([lean,'-j1','-M4096','-o','Controls.olean','Controls.lean'],work,env))
            source=('import Controls\n'
                    'theorem infrastructureControl : IsingUpperBound.Admissible IsingUpperBound.square 12 :=\n'
                    ' IsingUpperBound.square_admissible\n'
                    '#print axioms infrastructureControl\n')
            (work/'Audit.lean').write_text(source)
            modules=['Challenge','Controls','Audit']
        else:
            source = Path(submission)/'Solution.lean'
            if not source.is_file() or source.is_symlink() or source.stat().st_size > 1048576:
                raise ValueError('Solution.lean must be a regular file of at most 1 MiB')
            for helper in sorted(Path(submission).rglob('*.lean')):
                relative=helper.relative_to(Path(submission))
                if helper.name == 'Solution.lean' and len(relative.parts)==1:
                    continue
                if helper.is_symlink() or helper.stat().st_size>1048576 or '..' in relative.parts:
                    raise ValueError('helper sources must be regular files of at most 1 MiB')
                if relative.parts[0] in {'Challenge.lean','Controls.lean','Audit.lean','Mathlib','Lean','Init','Std','Batteries','Aesop','Qq','Plausible','ImportGraph','ProofWidgets','Cli'}:
                    raise ValueError('helper source would shadow frozen or pinned library module')
                target=work/relative
                target.parent.mkdir(parents=True,exist_ok=True)
                shutil.copyfile(helper,target)
            shutil.copyfile(source,work/'Solution.lean')
            helpers=[p for p in work.rglob('*.lean') if p.name not in {'Challenge.lean','Solution.lean'}]
            pending=list(helpers)
            helper_modules=[]
            # Compile in dependency order; a pass must make progress.
            while pending:
                progress=False
                errors=[]
                for helper in list(pending):
                    relative=helper.relative_to(work)
                    try:
                        logs.append(command([lean,'-j1','-M4096','-o',str(relative.with_suffix('.olean')),str(relative)],work,env))
                    except ValueError as exc:
                        errors.append(str(exc)); continue
                    helper_modules.append('.'.join(relative.with_suffix('').parts))
                    pending.remove(helper); progress=True
                if not progress:
                    raise ValueError('helper modules failed to compile: '+'\n'.join(errors))
            output=command([lean,'-j1','-M4096','-o','Solution.olean','Solution.lean'],work,env)
            logs.append(output)
            name='acceptedUniversalUpperBound'
            (work/'Audit.lean').write_text(
                'import Challenge\nimport Solution\n'
                'theorem acceptedUniversalUpperBound : IsingUpperBound.UniversalUpperBound := submittedProof\n'
                '#print axioms acceptedUniversalUpperBound\n')
            modules=['Challenge',*helper_modules,'Solution','Audit']
        audit=command([lean,'-j1','-M4096','-o','Audit.olean','Audit.lean'],work,env)
        logs.append(audit)
        axioms=axiom_audit(audit,name)
        replay='\n'.join(command([checker,'-v',module],work,env,timeout=600) for module in modules)
        if set(re.findall(r'^replaying (\S+)$',replay,re.M)) != set(modules):
            raise ValueError('kernel replay did not report all requested modules')
        unchanged = hashlib.sha256(challenge.read_bytes()).digest() == hashlib.sha256((work/'Challenge.lean').read_bytes()).digest()
        if not unchanged:
            raise ValueError('frozen statement changed')
        return {'valid':True,'status':'infrastructure_control_passed' if self_test else 'upper_bound_proved',
                'conjecture_resolved':not self_test,'lean':version,'mathlib_commit':revision,
                'challenge_sha256':hashlib.sha256(challenge.read_bytes()).hexdigest(),
                'axioms':axioms,'kernel_replay':replay.strip(),'compiler_output':logs}


def main():
    self_test = len(sys.argv)==2 and sys.argv[1]=='--self-test'
    try:
        if len(sys.argv)!=2:
            raise ValueError('usage: python verifier/check_proof.py SUBMISSION_DIR | --self-test')
        result=proof_check(None if self_test else sys.argv[1],self_test)
    except (ValueError,OSError,subprocess.SubprocessError) as exc:
        result={'valid':False,'status':'proof_not_verified','reason':str(exc)}
    print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
