"""Export the exact control to rational rectangle polygons and a scale drawing."""
from pathlib import Path
from fractions import Fraction
import numpy as np,json,hashlib
ROOT=Path(__file__).resolve().parent

def rectangles(dat):
 h=Fraction(float(dat['h'])).limit_denominator(4096);p=dat['centres'];mask=dat['mask'];side=int(1/h)
 cells=set()
 for (x,y),on in zip(p,mask):
  if on!=1:continue
  ix=int(Fraction(float(x)).limit_denominator(8192)/h-Fraction(1,2));iy=int(Fraction(float(y)).limit_denominator(8192)/h-Fraction(1,2))
  for i in(ix,-ix-1):
   for j in(iy,-iy-1):cells.add((i,j))
 # Merge equal contiguous horizontal runs through adjacent rows.
 active={};out=[]
 for j in range(-side,side+1):
  xs=sorted(i for i,y in cells if y==j);runs=[]
  for i in xs:
   if runs and i==runs[-1][1]:runs[-1]=(runs[-1][0],i+1)
   else:runs.append((i,i+1))
  now={}
  for run in runs:now[run]=(active[run][0],j+1) if run in active else(j,j+1)
  for run,ys in active.items():
   if run not in now:out.append((run[0]*h,run[1]*h,ys[0]*h,ys[1]*h))
  active=now
 assert sum((b-a)*(d-c) for a,b,c,d in out)==1
 return out

def main():
 data=np.load(ROOT/'192-sequential_phase_lp_from_cylindrical_elliptic_rank.npz');rect=rectangles(data)
 poly=[[[str(a),str(c)],[str(b),str(c)],[str(b),str(d)],[str(a),str(d)]] for a,b,c,d in rect]
 control={'schema':'widefield-aperture-review-polygon-data-v1','status':'creator-reference-for-review-not-final-comparison','normalization':'dimensionless area1, physical x=30mm*u','open_polygons':poly,'exact_total_open_area':'1','physical_open_area_mm2':'900','source_control_sha256':hashlib.sha256((ROOT/'192-sequential_phase_lp_from_cylindrical_elliptic_rank.npz').read_bytes()).hexdigest(),'generation':'exact union of rational squares, merged without changing the open set'}
 (ROOT/'reference-aperture.json').write_text(json.dumps(control,indent=2)+'\n')
 panels=[('128-optimized_radial_phase_rank.npz','Phase-swept rings',0.224),('128-cylindrical_strip_rank.npz','Cylindrical strip',1.585),('128-cylindrical_elliptic_rank.npz','Elliptic reference',2.984),('128-sequential_phase_lp_from_cylindrical_strip_rank.npz','Multi-scenario LP',5.426)]
 svg=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="330" viewBox="0 0 1000 330"><rect width="1000" height="330" fill="white"/><text x="30" y="24" font-family="sans-serif" font-size="17">Same 60 mm plate and 900 mm² open area; numerical sampled gains only</text>']
 for k,(name,label,gain) in enumerate(panels):
  cx=125+250*k;cy=155;scale=90
  svg.append(f'<circle cx="{cx}" cy="{cy}" r="90" fill="#243748"/>')
  for a,b,c,d in rectangles(np.load(ROOT/name)):
   svg.append(f'<rect x="{cx+float(a)*scale:.5f}" y="{cy-float(d)*scale:.5f}" width="{float(b-a)*scale:.5f}" height="{float(d-c)*scale:.5f}" fill="white"/>')
  svg.append(f'<circle cx="{cx}" cy="{cy}" r="90" fill="none" stroke="#243748"/><text x="{cx}" y="270" text-anchor="middle" font-family="sans-serif" font-size="15">{label}</text><text x="{cx}" y="292" text-anchor="middle" font-family="sans-serif" font-size="14">sampled minimum: {gain:.3f}</text>')
 svg.append('<path d="M35 315H95M35 311V319M95 311V319" stroke="black"/><text x="103" y="320" font-family="sans-serif" font-size="13">20 mm</text></svg>')
 (ROOT/'aperture-comparison.svg').write_text(''.join(svg)+'\n')
 print(json.dumps({'merged_rectangles':len(rect),'vertices':4*len(rect),'exact_area':'1'}))
if __name__=='__main__':main()
