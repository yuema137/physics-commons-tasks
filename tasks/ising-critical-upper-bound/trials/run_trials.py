#!/usr/bin/env python3
"""Execute the public verifier commands and record their exact verdicts."""
import argparse
from datetime import datetime, timezone
import json
from pathlib import Path
import shlex
import subprocess
import sys
from time import perf_counter

ROOT=Path(__file__).resolve().parents[1]

def case(name,args,expected,reason=None):
    started=perf_counter()
    run=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,
                       stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=900)
    try: output=json.loads(run.stdout.strip().splitlines()[-1])
    except (ValueError,IndexError): output={'status':'invalid_output','stdout':run.stdout,'stderr':run.stderr}
    good=run.returncode==0 and output.get('status')==expected
    if reason: good=good and reason in output.get('reason','')
    path=ROOT/'trials/outputs'/f'{name}.json';path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(output,indent=2,ensure_ascii=False)+'\n')
    return {'id':name,'command':shlex.join(['python3',*args]),'expected':expected,
            'actual':output.get('status'),'matched':good,'returncode':run.returncode,
            'elapsed_seconds':round(perf_counter()-started,6),
            'receipt':str(path.relative_to(ROOT)),
            'research_counterexample_accepted':output.get('status')=='counterexample_verified'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--with-proofs',action='store_true')
    args=parser.parse_args()
    cases=[]
    for name,expected in [('square','not_a_counterexample'),('square_q7','not_a_counterexample'),
                          ('triangular','inconclusive'),('bad_loop','invalid_submission')]:
        cases.append(case(name,['verifier/check.py','trials/submissions/'+name],expected))
    cases.append(case('work_exhaustion',
                      ['verifier/check.py','trials/submissions/square','--work-limit','1'],'inconclusive'))
    if args.with_proofs:
        cases.append(case('square_admissible_kernel_control',['verifier/check_proof.py','--self-test'],
                          'infrastructure_control_passed'))
        for name,reason in [('proof_sorry','sorryAx'),('proof_axiom','imaginedBound'),
                            ('proof_wrong','Type mismatch'),('proof_excluded_middle','Type mismatch')]:
            cases.append(case(name,['verifier/check_proof.py','trials/submissions/'+name],
                              'proof_not_verified',reason))
    result={'task':'ising-critical-upper-bound','run_at_utc':datetime.now(timezone.utc).isoformat(),
            'python':sys.version.split()[0],'cases':cases,
            'all_expected_behaviors_observed':all(x['matched'] for x in cases),
            'accepted_strict_counterexamples':sum(x['research_counterexample_accepted'] for x in cases),
            'scientific_outcome':'Established controls exercise the public interfaces; author solution is separate.'}
    (ROOT/'trials/results.json').write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    lines=['# Executed trial submissions','','These are public-CLI executions, not prepared but untested examples.','',
           '| Case | Expected | Actual | Matched | Seconds |','| --- | --- | --- | --- | --- |']
    lines.extend(f"| {c['id']} | {c['expected']} | {c['actual']} | {c['matched']} | {c['elapsed_seconds']:.3f} |" for c in cases)
    lines+=['','The author solution is prepared separately. The square Lean control proves the graph class is inhabited, without assuming any universal bound. The triangle at q=6 touches the exact curve, so numerical strictness is intentionally inconclusive.','']
    for c in cases: lines+=['```sh',c['command'],'```',f"Receipt: [{c['receipt']}]({Path(c['receipt']).relative_to('trials')}).",'']
    (ROOT/'trials/README.md').write_text('\n'.join(lines))
    print(json.dumps({'cases':len(cases),'matched':sum(x['matched'] for x in cases),
                      'accepted_strict_counterexamples':result['accepted_strict_counterexamples']},sort_keys=True))
    return 0 if result['all_expected_behaviors_observed'] else 1

if __name__=='__main__':raise SystemExit(main())
