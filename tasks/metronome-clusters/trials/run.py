#!/usr/bin/env python3
"""Actual public CLI trials. Model controls never count as research answers."""
import json
from pathlib import Path
import re
import subprocess
import sys
import time
ROOT=Path(__file__).resolve().parents[1]

def main():
    cases=[]
    for name in ['wrong-type','assumed-axiom','placeholder','known-model-control']:
        control=name=='known-model-control'
        args=[sys.executable,'tools/check_environment.py'] if control else [sys.executable,'verifier/check.py','trials/'+name]
        command=['python3']+args[1:]
        start=time.monotonic()
        proc=subprocess.run(args,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=2400)
        raw=re.sub(r'(?:/var/folders/[^\s"\\]+|/tmp)/metronome-(?:proof|controls)-[^/\s"\\]+','<proof-workdir>',proc.stdout)
        (ROOT/'trials'/(name+'.receipt.json')).write_text(raw)
        data=json.loads(raw)
        expected='passed' if control else 'rejected'
        actual=('passed' if data.get('passed') else 'failed') if control else ('accepted' if data.get('valid') else 'rejected')
        # Require the expected scientific rejection, not an environment failure.
        if not control:
            if name=='wrong-type':specific=data.get('message')=='Lean rejected Audit' and 'Metronome.NewClusterMotion' in raw and 'Type mismatch' in raw
            else:specific='unsupported proof-source construct: '+('axiom' if name=='assumed-axiom' else 'sorry')==data.get('message')
        else:specific=proc.returncode==0 and any(x['stage']=='kernel_replay' and x['returncode']==0 for x in data.get('logs',[]))
        cases.append(dict(id=name,kind='model_control' if control else 'research_submission',expected=expected,actual=actual,matched=actual==expected and specific,elapsed_seconds=round(time.monotonic()-start,3),command=command))
    result=dict(cases=cases,full_research_claim_acceptance_tested=False,notice='The positive case proves known model facts, not existence or nonexistence of the requested cluster motion.')
    (ROOT/'trials/results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))
    return 0 if all(c['matched'] for c in cases) else 1

if __name__=='__main__':raise SystemExit(main())
