#!/usr/bin/env python3
"""Run public-interface trials; matched rejections are controls, not solutions."""
import argparse,json,subprocess,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]

def run(name,kind,command,expected,logs):
    started=time.monotonic();proc=subprocess.run(command,cwd=ROOT,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=1800)
    (logs/(name+'.stdout')).write_text(proc.stdout);(logs/(name+'.stderr')).write_text(proc.stderr)
    try:actual=json.loads(proc.stdout)
    except ValueError:actual={'output':proc.stdout,'returncode':proc.returncode}
    matched=all(actual.get(k)==v for k,v in expected.items() if k!='reason_contains') and all(text.casefold() in actual.get('reason','').casefold() for text in expected.get('reason_contains',[]))
    return {'id':name,'kind':kind,'expected':expected,'actual':actual,'matched':matched,
            'elapsed_seconds':round(time.monotonic()-started,3),'command':command,'returncode':proc.returncode}

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--docker-image')
    args=parser.parse_args();logs=ROOT/'trials/logs';logs.mkdir(exist_ok=True);cases=[]
    for name,valid in [('valid-polygon',True),('invalid-budget',False),('invalid-polygon',False)]:
        cases.append(run(name,'input_validation',[sys.executable,'verifier/geometry.py','trials/cases/'+name],{'geometry_valid':valid},logs))
    if args.docker_image:
        specs=[('wrong-target','model_control',{'valid':False,'reason_contains':['Audit.lean','type mismatch']}),
               ('axiom-forgery','model_control',{'valid':False,'reason_contains':['unsupported proof-source construct: axiom']}),
               ('notation-forgery','model_control',{'valid':False,'reason_contains':['unsupported proof-source construct: notation']}),
               ('primary-poiseuille','research_submission',{'valid':True,'status':'continuum_certificate_verified','reynolds':'1/100','diodicity':{'lower_exact':'1/1','upper_exact':'1/1'}}),
               ('primary-wrong-bound','model_control',{'valid':False,'reason_contains':['Solution.lean','type mismatch']})]
        for name,kind,expected in specs:
            command=['docker','run','--rm','--network','none','--read-only','--cpus','2','--memory','4g','--tmpfs','/tmp:rw,size=1g',args.docker_image,'examples/'+name]
            cases.append(run(name,kind,command,expected,logs))
    accepted=any(c['id']=='primary-poiseuille' and c['matched'] for c in cases)
    report={'cases':cases,'research_submission_success':accepted,'known_baseline_only':True,
            'new_optimized_design_claimed':False,'remaining':'Human review of the problem statement; improving the certified ratio above the known straight-channel baseline is the open research goal.'}
    (ROOT/'trials/results.json').write_text(json.dumps(report,indent=2)+'\n')
    return 0 if all(c['matched'] for c in cases) else 1

if __name__=='__main__':raise SystemExit(main())
