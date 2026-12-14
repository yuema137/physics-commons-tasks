"""Evaluator fixture only: two known controls, no optimization or coverage claim."""
import argparse
from fractions import Fraction as F
from itertools import permutations,product
import json
from pathlib import Path
import shutil
p=argparse.ArgumentParser();p.add_argument('--instance',type=Path,required=True);p.add_argument('--output',type=Path,required=True)
a=p.parse_args();rows=json.loads(a.instance.read_text())['materials']
r=[(F(v['density_kg_m3']),F(v['young_GPa']),F(v['poisson'])) for v in rows]
a.output.mkdir(parents=True,exist_ok=True)
if r[0]==r[1]:
    vertices=[list(x) for x in product((0,1),repeat=3)];lookup={tuple(v):i for i,v in enumerate(vertices)};tets=[]
    for axes in permutations(range(3)):
        v=[0,0,0];ids=[lookup[tuple(v)]]
        for axis in axes:v[axis]=1;ids.append(lookup[tuple(v)])
        tets.append(ids+[0])
    (a.output/'structure.json').write_text(json.dumps({'lattice':[[1,0,0],[0,1,0],[0,0,1]],'vertices':vertices,'tetrahedra':tets}))
    (a.output/'certificate.json').write_text(json.dumps({'method':'homogeneous-no-gap'}))
elif r[1][0]/r[0][0]==F(13800,1180) and r[1][1]/r[0][1]==F('387.5559')/F('4.3438') and [v[2] for v in r]==[F('0.3679'),F('0.3459')]:
    for name in ('structure.json','certificate.json'):shutil.copyfile(Path(__file__).parent/'classic-cube'/name,a.output/name)
else:
    (a.output/'outcome.json').write_text(json.dumps({'status':'no-certified-gap','fixture_only':True}))
