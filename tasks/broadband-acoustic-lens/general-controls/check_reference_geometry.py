"""Independent exact readback of exported rectangles against all NPZ cells."""
from pathlib import Path
from fractions import Fraction as Q
import numpy as np,json,hashlib
R=Path(__file__).resolve().parents[1];B=R/'benchmarks'
n=B/'192-sequential_phase_lp_from_cylindrical_elliptic_rank.npz';p=B/'reference-aperture.json';g=R/'general-controls/reference192.json'
d=np.load(n);h=Q(float(d['h'])).limit_denominator(4096);expected=set()
for (x,y),on in zip(d['centres'],d['mask']):
 if on!=1:continue
 ix=Q(float(x)).limit_denominator(8192)/h-Q(1,2);iy=Q(float(y)).limit_denominator(8192)/h-Q(1,2)
 if ix.denominator!=1 or iy.denominator!=1:raise ValueError('non-cell centre')
 for i in (int(ix),-int(ix)-1):
  for j in (int(iy),-int(iy)-1):expected.add((i,j))
def cells(rectangles):
 out=set()
 for a,b,c,e in rectangles:
  endpoints=[Q(v)/h for v in (a,b,c,e)]
  if any(v.denominator!=1 for v in endpoints):raise ValueError('off grid export')
  a,b,c,e=map(int,endpoints)
  for i in range(a,b):
   for j in range(c,e):
    if (i,j) in out:raise ValueError('duplicate exported cell')
    out.add((i,j))
 return out
poly=json.loads(p.read_text())['open_polygons'];rect=[]
for P in poly:
 v=[tuple(map(Q,t)) for t in P];xs=sorted(set(t[0] for t in v));ys=sorted(set(t[1] for t in v))
 if len(v)!=4 or len(xs)!=2 or len(ys)!=2 or set(v)!={(x,y) for x in xs for y in ys}:raise ValueError('not exact rectangle')
 rect.append([xs[0],xs[1],ys[0],ys[1]])
actual=cells(rect);generic=cells(json.loads(g.read_text())['rectangles'])
if actual!=expected or generic!=expected:raise ValueError('reference geometry mismatch')
receipt={'all_equal':True,'cell_count':len(expected),'h_exact':str(h),'area_exact':str(len(expected)*h*h),'artifacts_sha256':{str(f.relative_to(R)):hashlib.sha256(f.read_bytes()).hexdigest() for f in (n,p,g)},'method':'Exact rational cell readback from exported polygons and general JSON, independently compared to all four reflected NPZ cells.'}
(R/'general-controls/reference-geometry-equivalence.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(receipt))
