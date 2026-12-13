"""Reparametrize the known packing as a 20,000-disc supercell; do not optimize."""
import argparse
import json
import time
from fractions import Fraction as Q
from pathlib import Path

from verifier.check import evaluate,read_submission

ROOT=Path(__file__).resolve().parents[1]


def make_supercell(nx,ny):
    r,(a,b,c),motif=read_submission(ROOT/'examples/published-near-endpoint')
    discs=[((x+i)/nx,(y+j)/ny,rad)
           for i in range(nx) for j in range(ny) for x,y,rad in motif]
    gram=(nx*nx*a,nx*ny*b,ny*ny*c)
    data={'schema':1,'ratio':str(r),'gram':list(map(str,gram)),
          'discs':[['large' if rad==1 else 'small',str(x),str(y)] for x,y,rad in discs]}
    return data


def run(nx=100,ny=50):
    data=make_supercell(nx,ny)
    temporary=ROOT/'tests/large-motif-generated.json'
    encoded=json.dumps(data,separators=(',',':'))
    temporary.write_text(encoded)
    started=time.perf_counter()
    try:
        result=evaluate(*read_submission(temporary))
    finally:
        temporary.unlink(missing_ok=True)
    elapsed=time.perf_counter()-started
    reference=evaluate(*read_submission(ROOT/'examples/published-near-endpoint'))
    assert result['valid'] and result['meets_density_target']
    assert result['density_interval']==reference['density_interval']
    assert result['radius_ratio']==reference['radius_ratio']
    return {'discs':len(data['discs']),'input_bytes':len(encoded.encode()),
            'wall_seconds':elapsed,'result':result}


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--nx',type=int,default=100)
    parser.add_argument('--ny',type=int,default=50)
    args=parser.parse_args()
    result=run(args.nx,args.ny)
    (ROOT/'large-motif-validation.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,sort_keys=True))
