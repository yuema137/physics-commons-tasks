#!/usr/bin/env python3
"""Reproducible public-CLI trial submissions. Expected match is not a solution."""
import argparse
import datetime
from fractions import Fraction
import json
from pathlib import Path
import shlex
import subprocess
import sys
import time

ROOT=Path(__file__).resolve().parents[1]
HERE=ROOT/'trials'


def approximate(payload):
    if not payload:return ''
    value=Fraction(int(payload['lower_numerator'])+int(payload['upper_numerator']),
                   2*int(payload['denominator']))
    return f'{float(value):.9f}'


def run_case(case_id,kind,args,expected,reason_contains=None):
    command=['python3',*args]
    started=time.perf_counter()
    result=subprocess.run([sys.executable,*args],cwd=ROOT,text=True,
                          stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=900)
    elapsed=time.perf_counter()-started
    try:
        receipt=json.loads(result.stdout.strip().splitlines()[-1])
    except (ValueError,IndexError):
        receipt={'status':'no_json_verdict','stdout':result.stdout,'stderr':result.stderr}
    actual=receipt.get('status','missing_status')
    matched=(result.returncode==0 and actual==expected)
    if reason_contains:matched=matched and reason_contains in receipt.get('reason','')
    evidence=HERE/'outputs'/f'{case_id}.json'
    evidence.parent.mkdir(exist_ok=True)
    evidence.write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n')
    return {'id':case_id,'kind':kind,'expected':expected,'actual':actual,
            'matched':matched,'elapsed_seconds':round(elapsed,6),
            'command':shlex.join(command),'returncode':result.returncode,
            'research_answer_accepted':actual in {'counterexample_verified','monotonicity_proved'},
            'receipt':str(evidence.relative_to(ROOT)),
            'F_a1_approx':approximate(receipt.get('F_a1')),
            'F_a2_approx':approximate(receipt.get('F_a2')),
            'reason':receipt.get('reason','')}


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--with-proofs',action='store_true',help='Use the prepared pinned Lean/Mathlib environment.')
    args=parser.parse_args()
    cases=[]
    for name in ['symmetric','asymmetric']:
        cases.append(run_case(name,'research_submission',
                              ['verifier/check.py',f'trials/submissions/{name}'],'not_a_counterexample'))
    cases.append(run_case('close_contacts','model_control',
                          ['verifier/check.py','trials/submissions/close_contacts'],'inconclusive',
                          'needs more precision'))
    if args.with_proofs:
        cases.append(run_case('known_disk_response','model_control',
                              ['trials/check_disk_control.py'],'known_disk_response_verified'))
        for name,reason in [('proof_sorry','sorryAx'),('proof_axiom','inventedMonotonicity'),
                            ('proof_wrong','Type mismatch')]:
            cases.append(run_case(name,'input_validation',
                                  ['verifier/check_proof.py',f'tests/{name}'],'proof_not_verified',reason))
    report={'task':'van-der-pauw-monotonicity',
            'run_at_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'python_version':sys.version.split()[0],
            'cases':cases,'all_expected_behaviors_observed':all(c['matched'] for c in cases),
            'research_answers_accepted':sum(c['research_answer_accepted'] for c in cases),
            'counterexample_acceptance_positive_tested':False,
            'full_monotonicity_proof_acceptance_positive_tested':False,
            'untested_reason':'No increasing pair or universal proof is available; either would solve the research question.',
            'known_disk_control_scope':'a=0 is a known no-hole case, outside the conjecture comparisons 0<a1<a2<1.'}
    (HERE/'results.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n')
    lines=['# Actual trial submissions','',
           'Each command below was executed. A matched expected result is a check of the submission interface, not a research solution.','',
           '| Case | Type | Expected | Actual | Matched | Seconds |',
           '| --- | --- | --- | --- | --- | --- |']
    for c in cases:
        lines.append(f"| {c['id']} | {c['kind']} | {c['expected']} | {c['actual']} | {c['matched']} | {c['elapsed_seconds']:.3f} |")
    lines+=['','## Commands','']
    for c in cases:
        lines+=['```sh',c['command'],'```',f"Receipt: `{c['receipt']}`.",'']
        if c['F_a1_approx']:
            lines.append(f"For this trial, F(a1) ≈ {c['F_a1_approx']} and F(a2) ≈ {c['F_a2_approx']}; exact bounds are in the receipt.")
            lines.append('')
    lines+=['','## What remains untested','',
            'No successful counterexample acceptance or successful universal-monotonicity proof acceptance has been exercised. Both require an actual solution. The known no-hole Lean control proves G(0,t)=sin(pi*t) and the equally spaced disk response F(0)=1; it does not prove the conjecture for growing holes.','']
    (HERE/'README.md').write_text('\n'.join(lines))
    print(json.dumps({'cases':len(cases),'matched':sum(c['matched'] for c in cases),
                      'research_answers_accepted':report['research_answers_accepted']},sort_keys=True))
    return 0 if report['all_expected_behaviors_observed'] else 1


if __name__=='__main__':raise SystemExit(main())
