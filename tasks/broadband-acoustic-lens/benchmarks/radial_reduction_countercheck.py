"""Same exact radial moments do not determine the new off-axis objective."""
import os
for k in ('OMP_NUM_THREADS','OPENBLAS_NUM_THREADS','MKL_NUM_THREADS'):os.environ[k]='1'
from pathlib import Path
import numpy as np,json,hashlib
from explore import kernel,R
ROOT=Path(__file__).resolve().parent
D=np.load(ROOT/'128-cylindrical_elliptic_rank.npz');p=D['centres'];a=D['mask'];h=float(D['h']);lookup={tuple(xy):i for i,xy in enumerate(p)}
b=np.array([a[lookup[(y,x)]] for x,y in p]);assert a.sum()==b.sum()
rows=[]
for f in (360000,400000,440000):
 for s in ((0.,0.),(.15,0.),(0.,.15)):
  K=kernel(f,np.array([s]),p,h,5)[0];ga=float(abs(np.sum(K*a))**2);gb=float(abs(np.sum(K*b))**2)
  rows.append({'f_Hz':f,'source_mm':[30*s[0],30*s[1]],'original_gain':ga,'rotated_90deg_gain':gb})
result={'status':'numerical_offaxis_regression','radial_moments_exactly_identical':'The second open set is the first rotated by 90 degrees; integration of every radial function is invariant under this rotation. Both controls are exact rational cell unions.','rows':rows,'onaxis_max_numeric_difference':max(abs(r['original_gain']-r['rotated_90deg_gain']) for r in rows if r['source_mm']==[0.,0.]),'source_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'scope':'Distinct off-axis response proves the old radial-moment-only checker is insufficient for the new objective; does not establish hardness or a global optimum.'}
(ROOT/'radial-reduction-countercheck.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
