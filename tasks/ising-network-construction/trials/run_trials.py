#!/usr/bin/env python3
"""Create trial inputs and run each through the public command, not an internal mock."""
import copy
import json
import subprocess
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from ising import verify,add,sub,floor


def supercell(data,nx,ny):
    result={'schema':1,'q_budget':data['q_budget'],'vertices':[],'edges':[]}
    n=len(data['vertices']); vv=[tuple(map(Q,p)) for p in data['vertices']]
    def index(i,x,y): return (y*nx+x)*n+i
    for y in range(ny):
        for x in range(nx):
            result['vertices'] += [[str((p[0]+x)/nx),str((p[1]+y)/ny)] for p in vv]
            for e in data['edges']:
                dx,dy=e['shift'];tx,ty=x+dx,y+dy
                bends=[[str((Q(p[0])+x)/nx),str((Q(p[1])+y)/ny)] for p in e.get('bends',[])]
                result['edges'].append({'u':index(e['u'],x,y),'v':index(e['v'],tx%nx,ty%ny),
                                        'shift':[tx//nx,ty//ny],'bends':bends})
    return result


def stellar(data):
    result=copy.deepcopy(data);result['q_budget']*=2
    checked=verify(data);vv=[tuple(map(Q,p)) for p in data['vertices']]
    for f in checked['faces']:
        if len(f['darts'])!=3: raise ValueError('stellar control requires triangular faces')
        corners=[];shift=(0,0)
        for d in f['darts']:
            e=data['edges'][d//2];forward=d%2==0
            u=e['u'] if forward else e['v'];s=tuple(e['shift'])
            corners.append((u,shift,add(vv[u],shift)))
            shift=add(shift,s if forward else (-s[0],-s[1]))
        centre=tuple(sum(c[2][i] for c in corners)/3 for i in (0,1));offset=tuple(map(floor,centre))
        new=len(result['vertices']);result['vertices'].append(list(map(str,sub(centre,offset))))
        for u,s,p in corners:result['edges'].append({'u':new,'v':u,'shift':list(sub(s,offset))})
    return result


def main():
    examples={n:json.loads((ROOT/'examples'/n/'network.json').read_text()) for n in ('square','triangular','laves-star')}
    cases=[]
    def addcase(name,data,status='verified',args=()): cases.append((name,data,status,args))
    for n,d in examples.items():addcase(n,d)
    addcase('triangular-supercell-2x2',supercell(examples['triangular'],2,2))
    addcase('apollonian-degree24',stellar(examples['laves-star']))
    curved=copy.deepcopy(examples['square']);curved['edges'][0]['bends']=[['1/2','1/10']]
    addcase('curved-square',curved)
    leaf=copy.deepcopy(examples['square']);leaf['vertices'].append(['1/3','1/3']);leaf['edges'].append({'u':0,'v':1,'shift':[0,0]})
    addcase('square-with-leaf',leaf)
    crossing=copy.deepcopy(examples['triangular']);crossing['edges'].append({'u':0,'v':0,'shift':[1,-1]})
    addcase('crossing-diagonals',crossing,'invalid')
    disconnected=copy.deepcopy(examples['square']);disconnected['edges'][0]['shift']=[2,0]
    addcase('disconnected-infinite-lift',disconnected,'invalid')
    duplicate=copy.deepcopy(examples['square']);duplicate['edges'].append({'u':0,'v':0,'shift':[-1,0]})
    addcase('reversed-duplicate',duplicate,'invalid')
    degree=copy.deepcopy(examples['laves-star']);degree['q_budget']=11
    addcase('degree-budget',degree,'invalid')
    addcase('resource-control',examples['square'],'inconclusive',('--work-limit','1'))
    huge=copy.deepcopy(examples['square']);huge['q_budget']=int('1'+'0'*2499)
    addcase('large-budget-token',huge,'inconclusive') # exceeds 8192-bit integer budget
    results=[];inputroot=ROOT/'trials'/'inputs';inputroot.mkdir(exist_ok=True)
    for name,data,expected,args in cases:
        folder=inputroot/name;folder.mkdir(exist_ok=True);(folder/'network.json').write_text(json.dumps(data,indent=2)+'\n')
        command=[sys.executable,str(ROOT/'verifier/check.py'),str(folder),*args]
        start=time.monotonic();run=subprocess.run(command,capture_output=True,text=True,timeout=150)
        output=json.loads(run.stdout)
        results.append({'name':name,'command':['python3','verifier/check.py','trials/inputs/'+name,*args],
                        'expected_status':expected,'observed':output,'exit_code':run.returncode,
                        'elapsed_seconds':time.monotonic()-start,'matches':output['status']==expected})
    report={'all_match':all(r['matches'] for r in results),'trials':results}
    (ROOT/'trials/results.json').write_text(json.dumps(report,indent=2)+'\n')
    print(json.dumps({'all_match':report['all_match'],'count':len(results),'cases':[{k:r[k] for k in ('name','expected_status','matches','elapsed_seconds')} for r in results]},indent=2))
    return 0 if report['all_match'] else 1

if __name__=='__main__':sys.exit(main())
