#!/usr/bin/env python3
"""Event-resolved numerical diagnostic. Never certifies an orbit or stability."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verifier.model import Parameters, rhs, events, right_mode_consistent


def rk4(y, modes, p, h):
    a=rhs(y,modes,p)
    b=rhs([v+h*w/2 for v,w in zip(y,a)],modes,p)
    c=rhs([v+h*w/2 for v,w in zip(y,b)],modes,p)
    d=rhs([v+h*w for v,w in zip(y,c)],modes,p)
    return [v+h*(aa+2*bb+2*cc+dd)/6 for v,aa,bb,cc,dd in zip(y,a,b,c,d)]


def integrate(y,modes,p,duration,max_step=0.002):
    y=list(y); modes=list(modes); time=0.; history=[]; sections=[]
    if any(not right_mode_consistent(a,w,q,p) for a,w,q in zip(y[2::2],y[3::2],modes)):
        raise ValueError("initialize after a transverse switch with the outgoing mode")
    steps=0
    while time < duration:
        h=min(max_step,duration-time)
        yn=rk4(y,modes,p,h)
        possible=[]
        for event in events(modes,p):
            i,level,direction,_=event; index=2+2*i
            old=direction*(y[index]-level); new=direction*(yn[index]-level)
            if old < -1e-13 and new >= 0:
                lo,hi=0.,h
                for _ in range(36):
                    mid=(lo+hi)/2
                    if direction*(rk4(y,modes,p,mid)[index]-level) >= 0:
                        hi=mid
                    else:
                        lo=mid
                possible.append((hi,event))
        if possible:
            dt=min(z[0] for z in possible)
            y=rk4(y,modes,p,dt);time+=dt
            chosen=[event for tau,event in possible if abs(tau-dt)<1e-10]
            previous=list(modes)
            for i,level,direction,new_mode in chosen:
                y[2+2*i]=level;modes[i]=new_mode
            history.append({'time':time,'events':[list(e) for e in chosen],
                            'modes_before':previous,'modes_after':list(modes)})
            if any(i==0 and level==0 and direction==1 for i,level,direction,_ in chosen):
                sections.append({'time':time,'state':list(y),'modes':list(modes)})
        else:
            y=yn;time+=h
        steps+=1
        if steps>2000000:
            raise ValueError('diagnostic step budget exceeded')
    return {'time':time,'state':y,'modes':modes,'events':history,
            'upward_zero_sections':sections,'certified':False}


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('input',type=Path);ap.add_argument('--duration',type=float,default=20)
    ap.add_argument('--step',type=float,default=.002);ap.add_argument('--output',type=Path)
    a=ap.parse_args();z=json.loads(a.input.read_text())
    p=Parameters(n=z['n']);result=integrate(z['state'],z['modes'],p,a.duration,a.step)
    if len(result['upward_zero_sections'])>1:
        prev,last=result['upward_zero_sections'][-2:]
        result['diagnostic_return_residual']=max(abs(x-y) for x,y in zip(prev['state'],last['state']))
        result['diagnostic_period']=last['time']-prev['time']
    result['notice']='Floating-point diagnostic only; not an existence or stability certificate.'
    text=json.dumps(result,indent=2)
    if a.output:a.output.write_text(text+'\n')
    else:print(text)


if __name__=='__main__':main()
