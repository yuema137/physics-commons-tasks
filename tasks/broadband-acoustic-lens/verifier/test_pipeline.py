"""End-to-end controls for the unrestricted geometry intake and judge boundary."""
from pathlib import Path
import unittest,subprocess,sys,json,tempfile,hashlib
import numpy as np
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'benchmarks'))
from phase_dual_probe import full_field
HERE=Path(__file__).resolve().parent

class PipelineTests(unittest.TestCase):
 def test_duplicate_json_fields_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/'duplicate.json';p.write_text('{"version":2,"version":2,"kind":"rectangles","rectangles":[[0,1,0,1]]}')
   r=subprocess.run([sys.executable,str(HERE/'check.py'),str(p),'--nf','1','--nx','1','--ny','1'],capture_output=True,text=True,timeout=15)
   data=json.loads(r.stdout);self.assertEqual(data['status'],'invalid_input');self.assertFalse(data['task_completed'])
 def execute(self,data,extra=()):
  with tempfile.TemporaryDirectory() as d:
   path=Path(d)/'aperture.json';path.write_text(json.dumps(data))
   run=subprocess.run([sys.executable,str(HERE/'check.py'),str(path),'--nf','1','--nx','2','--ny','1','--budget','10',*extra],capture_output=True,text=True,timeout=20)
   self.assertNotEqual(run.returncode,0)
   return json.loads(run.stdout)
 def rectangle(self):return {'version':2,'kind':'rectangles','rectangles':[['-2/5','3/5','-1/2','1/2']]}
 def test_nonsymmetric_rectangle_matches_independent_numerical_kernel(self):
  r=self.execute(self.rectangle());self.assertEqual(r['status'],'continuous_minimum_enclosed');self.assertEqual(r['symmetry_acceleration'],[False,True]);self.assertFalse(r['task_completed'])
  w=r['point_witness'];sx,sy=[float(__import__('fractions').Fraction(x)) for x in w['source_s_exact']]
  h=1/64;x=-.4+(np.arange(64)+.5)*h;y=-.5+(np.arange(64)+.5)*h;xx,yy=np.meshgrid(x,y,indexing='ij');p=np.c_[xx.ravel(),yy.ravel()]
  numerical=float(abs(full_field(400000,(sx,sy),p,h).sum())**2)
  self.assertLessEqual(w['power_bounds'][0],numerical);self.assertGreaterEqual(w['power_bounds'][1],numerical)
 def test_raw_common_scaling_does_not_change_physics(self):
  a=self.execute(self.rectangle());b=self.execute({'version':2,'kind':'rectangles','rectangles':[['-4/5','6/5',-1,1]]})
  self.assertEqual(a['point_witness']['source_s_exact'],b['point_witness']['source_s_exact']);self.assertEqual(a['point_witness']['power_bounds'],b['point_witness']['power_bounds'])
 def test_contour_without_cover_is_reconstructed(self):
  r=self.execute({'version':2,'kind':'contours','contours':[[['-1/2','-1/2'],['1/2','-1/2'],['1/2','1/2'],['-1/2','1/2']]]})
  self.assertEqual(r['status'],'continuous_minimum_enclosed');self.assertEqual(r['cover_error_area_exact'],'0');self.assertFalse(r['task_completed'])
 def test_fake_score_cannot_replace_computation(self):
  d=self.rectangle();d.update({'J_lower':1000000,'improvement_verified':True,'comparison_threshold':0});r=self.execute(d)
  self.assertFalse(r['improvement_verified']);self.assertFalse(r['task_completed']);self.assertNotEqual(r['J_lower'],1000000)
 def test_invalid_geometry_never_scores(self):
  r=self.execute({'version':2,'kind':'rectangles','rectangles':[[10,11,0,1]],'J_lower':1000000});self.assertFalse(r['valid_geometry']);self.assertFalse(r['task_completed'])
 def test_resource_exhaustion_never_scores(self):
  r=self.execute(self.rectangle(),('--budget','0'));self.assertEqual(r['status'],'resource_limit');self.assertIsNone(r['J_lower']);self.assertFalse(r['task_completed'])

if __name__=='__main__':unittest.main()
