"""Own geometry + continuous integral + evaluator-owned comparison.
The worker is trusted code; submitted files contain data only.
"""
from pathlib import Path
import argparse,json,sys,time,hashlib,subprocess,os
from fractions import Fraction as Q
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent
MAX_BYTES=1024*1024

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def unique_object(pairs):
 out={}
 for key,value in pairs:
  if key in out:raise ValueError('duplicate JSON field')
  out[key]=value
 return out
def reject_constant(value):raise ValueError('nonfinite JSON number')
def comparison():
 p=ROOT/'comparison.json';a=json.loads(p.read_text())
 for name,key in [('reference_control','reference_sha256'),('reference_polygon_data','reference_polygon_data_sha256'),('reference_continuum_receipt','reference_continuum_receipt_sha256'),('reference_point_upper_receipt','reference_point_upper_receipt_sha256')]:
  if sha(ROOT/a[name])!=a[key]:raise RuntimeError('trusted reference artifact changed: '+name)
 threshold=Q(a['comparison_upper_exact'])
 witness=json.loads((ROOT/a['reference_point_upper_receipt']).read_text())
 if threshold<=Q(witness['candidate_continuous_minimum_upper']):raise RuntimeError('comparison threshold below reference witness')
 return threshold,sha(p)

def worker(a):
 import resource
 if sys.platform.startswith('linux'):
  resource.setrlimit(resource.RLIMIT_AS,(2*1024**3,2*1024**3))
 resource.setrlimit(resource.RLIMIT_CPU,(600,601))
 files=[HERE/'check.py',HERE/'geometry.py',HERE/'integral.py',HERE/'arb_kernel.py',ROOT/'benchmarks/certify_pixel_control.py']
 before={str(p.relative_to(ROOT)):sha(p) for p in files}
 from geometry import geometry,Invalid,Limit
 from integral import enclose
 start=time.monotonic()
 if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
 try:
  with a.input.open('rb') as stream:raw=stream.read(MAX_BYTES+1)
  if len(raw)>MAX_BYTES:raise Limit('input byte budget')
  data=json.loads(raw,object_pairs_hook=unique_object,parse_constant=reject_constant);threshold,csha=comparison();g=geometry(data)
  result=enclose(g,nf=a.nf,nx=a.nx,ny=a.ny,budget=a.budget)
  if before!={str(p.relative_to(ROOT)):sha(p) for p in files} or comparison()[1]!=csha:raise RuntimeError('trusted source/comparison changed during evaluation')
  complete=result['status']=='continuous_minimum_enclosed'
  improved=bool(complete and result['J_lower'] is not None and Q(result['J_lower'])>threshold)
  result.update({'valid_geometry':True,'improvement_verified':improved,'task_completed':improved,'comparison_threshold_exact':str(threshold),'comparison_sha256':csha,'input_sha256':hashlib.sha256(raw).hexdigest(),'raw_open_area_exact':str(g['area']),'full_continuous_position_frequency_domain':complete,'source_files_sha256':before})
 except Invalid as e:result={'status':'invalid_geometry','valid_geometry':False,'improvement_verified':False,'task_completed':False,'reason':str(e)}
 except (Limit,MemoryError,RecursionError) as e:result={'status':'resource_limit','valid_geometry':None,'improvement_verified':False,'task_completed':False,'J_lower':None,'reason':str(e)}
 except (ValueError,KeyError,TypeError,ZeroDivisionError,json.JSONDecodeError) as e:result={'status':'invalid_input','valid_geometry':False,'improvement_verified':False,'task_completed':False,'reason':str(e)}
 except Exception as e:result={'status':'checker_error','valid_geometry':None,'improvement_verified':False,'task_completed':False,'J_lower':None,'reason':type(e).__name__+': '+str(e)}
 result['total_wall_seconds']=time.monotonic()-start
 print(json.dumps(result,indent=2));return 0 if result.get('task_completed') is True else(1 if result['status']=='continuous_minimum_enclosed' or result.get('valid_geometry') is False else 2)

def main():
 p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--nf',type=int,default=65);p.add_argument('--nx',type=int,default=81);p.add_argument('--ny',type=int,default=13);p.add_argument('--budget',type=float,default=600);p.add_argument('--worker',action='store_true');a=p.parse_args()
 if a.worker:return worker(a)
 args=[sys.executable,str(Path(__file__).resolve()),str(a.input.resolve()),'--worker','--nf',str(a.nf),'--nx',str(a.nx),'--ny',str(a.ny),'--budget',str(a.budget)]
 try:
  run=subprocess.run(args,capture_output=True,text=True,timeout=min(900,max(1,a.budget+120)))
  try:result=json.loads(run.stdout)
  except (ValueError,RecursionError):result={'status':'resource_limit' if run.returncode<0 else 'checker_error','valid_geometry':None,'task_completed':False,'improvement_verified':False,'reason':'worker produced no result','worker_exit':run.returncode,'stderr_tail':run.stderr[-1000:]}
 except subprocess.TimeoutExpired:result={'status':'resource_limit','valid_geometry':None,'task_completed':False,'improvement_verified':False,'reason':'worker wall-clock budget'}
 print(json.dumps(result,indent=2));return 0 if result.get('task_completed') is True else(1 if result['status']=='continuous_minimum_enclosed' or result.get('valid_geometry') is False else 2)
if __name__=='__main__':raise SystemExit(main())
