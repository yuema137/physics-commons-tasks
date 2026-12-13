"""Reproduce a published four-disc family; no optimization or new search."""
import json
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).parent


def write(name,data):
    p=ROOT/name;p.mkdir(exist_ok=True)
    (p/'packing.json').write_text(json.dumps(data,indent=2)+'\n')


def known_family(ratio):
    with localcontext() as ctx:
        ctx.prec=90
        r=D(ratio);h=(1+2*r).sqrt();q=(r*(r+2)).sqrt()
        x=2*(r+h*q)/(1+r)**2
        height=2*h+2*(-h+r*q)/(1+r)**2
        # Source family cell vectors (2x,0), (x,height), motif:
        # (0,0,r),(2r,0,r),(r,h,1),(r+x,height-h,1).
        # Expand centers and cell uniformly to give positive exact clearance;
        # keep physical radii fixed. Round fractional coordinates afterwards.
        scale=1+D('1e-25')
        def s(v):return format(v,'.60f')
        gram=[s((2*x*scale)**2),s(2*x*x*scale*scale),
              s((x*x+height*height)*scale*scale)]
        discs=[]
        for kind,px,py in [('small',D(0),D(0)),('small',2*r,D(0)),
                           ('large',r,h),('large',r+x,height-h)]:
            fy=py/height;fx=(px-x*fy)/(2*x)
            fx=fx % 1
            if fx<0:fx+=1
            discs.append([kind,s(fx),s(fy % 1)])
        return {'schema':1,'ratio':ratio,'gram':gram,'discs':discs}


if __name__=='__main__':
    base={'schema':1,'ratio':'0.4','gram':['4','0','4'],
          'discs':[['large','0','0'],['small','0.5','0.5']]}
    write('square-positive',base)
    equal=dict(base,gram=['4','0',str(3*(1+Q('0.4')**2)**2)])
    write('equal-density',equal)
    write('dilute',dict(base,gram=['9','0','9']))
    write('published-06456',known_family('0.6456'))
    write('published-near-endpoint',known_family('0.6457072159'))
