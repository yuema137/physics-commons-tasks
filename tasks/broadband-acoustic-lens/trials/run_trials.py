"""Build three public-format submissions and run the unmodified public CLI.

This script uses only the standard library and never imports the verifier.
Run with a Python environment containing the task's pinned requirements.
"""
import argparse
import datetime
import json
import math
from pathlib import Path
import platform
import subprocess
import sys
import time

TASK=Path(__file__).resolve().parents[1]
TRIALS=Path(__file__).resolve().parent


def write_json(path,value):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(value,indent=2,ensure_ascii=False)+'\n')


def build_submissions():
    """Make fixed controls, with no parameter search or optimization."""
    generated=TRIALS/'generated'
    # An 80-sided opening surrounds an off-center 48-sided opaque oval. The
    # coordinates describe a legitimate free-contour design, not round rings.
    outer=[[round(1000*math.cos(2*math.pi*j/80)),
            round(1000*math.sin(2*math.pi*j/80))] for j in range(80)]
    inner=[[120+round(380*math.cos(2*math.pi*j/48)),
            -80+round(260*math.sin(2*math.pi*j/48))] for j in range(48)]
    write_json(generated/'free-contours/aperture.json',
               {'version':1,'contours':[outer,inner]})
    write_json(generated/'crossed-contour/aperture.json',
               {'version':1,'contours':[[[0,0],[1,1],[0,1],[1,0]]]})
    # A geometrically valid public-format square padded with JSON whitespace.
    # Only its size exceeds the stated 1 MiB checking budget.
    oversized=generated/'over-byte-budget/aperture.json'
    oversized.parent.mkdir(parents=True,exist_ok=True)
    base=json.dumps({'version':1,'contours':[[[-1,-1],[1,-1],[1,1],[-1,1]]]})
    oversized.write_text(base+' '*(1048577-len(base)))
    return [
        {'id':'free-contours','kind':'research_submission',
         'purpose':'Evaluate one fixed nonconcentric aperture; no search or optimization.',
         'expected':{'returncode':0,'valid':True,'continuous_band_certified':True}},
        {'id':'crossed-contour','kind':'input_validation',
         'purpose':'A bow-tie boundary violates the simple-contour requirement.',
         'expected':{'returncode':1,'valid':False}},
        {'id':'over-byte-budget','kind':'input_validation',
         'purpose':'A valid square exceeds only the 1 MiB input budget.',
         'expected':{'returncode':2,'valid':None,'status':'resource_limit'}},
    ]


def run_trials(python):
    cases=[]
    for spec in build_submissions():
        relative=Path('trials/generated')/spec['id']
        # This is exactly the entry point documented in task.md. Neither the
        # checker nor its resource constants are changed for these trials.
        command=[python,'verifier/check.py',str(relative)]
        start=time.perf_counter()
        run=subprocess.run(command,cwd=TASK,capture_output=True,text=True,timeout=930)
        elapsed=time.perf_counter()-start
        stdout=run.stdout.strip()
        try:
            verdict=json.loads(stdout.splitlines()[-1])
        except (ValueError,IndexError):
            verdict={'parse_error':'public CLI did not return a JSON verdict'}
        actual={'returncode':run.returncode,**verdict}
        expected=spec['expected']
        matched=all(actual.get(key)==value for key,value in expected.items())
        if actual.get('valid') is True:
            bounds=actual.get('worst_band_receive_power_gain',[])
            matched=(matched and len(bounds)==2 and
                     all(math.isfinite(value) for value in bounds) and
                     bounds[0]<=bounds[1] and bounds[1]>=0)
        entry={**spec,'expected':expected,'actual':actual,'matched':matched,
               'elapsed_seconds':elapsed,
               'command':['python','verifier/check.py',str(relative)]}
        cases.append(entry)
        (TRIALS/(spec['id']+'.stdout.log')).write_text(run.stdout)
        (TRIALS/(spec['id']+'.stderr.log')).write_text(run.stderr)
        print(json.dumps({'id':spec['id'],'expected':expected,'actual':actual,
                          'matched':matched,'elapsed_seconds':elapsed},sort_keys=True),flush=True)
    checker_version=subprocess.run([python,'--version'],capture_output=True,text=True,check=True).stdout.strip()
    result={'cases':cases,'created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
            'working_directory':'task root','runner_python_version':platform.python_version(),
            'checker_python_version':checker_version,
            'meaning_of_matched':'The CLI behaved as expected; it does not mean a research improvement.',
            'research_optimization_performed':False}
    write_json(TRIALS/'results.json',result)
    return all(case['matched'] for case in cases)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--python',default=sys.executable,
                        help='Python executable with requirements.txt installed')
    args=parser.parse_args()
    return 0 if run_trials(args.python) else 1


if __name__=='__main__':
    sys.exit(main())
