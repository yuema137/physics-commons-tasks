import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'verifier'))
from check_witness import parse_claim,witness,read_json,Invalid,Exhausted,Budget,parse_json_bytes
from check import combine,check

class ClaimTests(unittest.TestCase):
 def test_claim_domain(self):
  for bad in [True,6,9,192,193,7.0,'7']:
   with self.assertRaises(Invalid):parse_claim({'schema':1,'q0':bad})
  self.assertEqual(parse_claim({'schema':1,'q0':7}),7)
 def test_duplicate_json(self):
  with self.assertRaises(Invalid):parse_json_bytes(b'{"schema":1,"q0":7,"q0":8}')
 def test_budget_and_actual_degree_binding(self):
  square={'schema':1,'q_budget':7,'vertices':[['0','0']],
   'edges':[{'u':0,'v':0,'shift':[1,0]},{'u':0,'v':0,'shift':[0,1]}]}
  with self.assertRaisesRegex(Invalid,'q_budget'):witness(square,8)
  with self.assertRaisesRegex(Invalid,'actual maximum degree'):witness(square,7)
 def test_same_q_and_frozen_target_required(self):
  w={'witness_verified':True,'minimum_degree_verified':False}
  p={'proof_verified':True,'q0':7,'challenge_sha256':'frozen'}
  self.assertTrue(combine(w,p,7,'frozen')['minimum_degree_verified'])
  self.assertFalse(combine(w,p,8,'frozen')['minimum_degree_verified'])
  self.assertFalse(combine(w,p,7,'changed')['minimum_degree_verified'])
  self.assertFalse(combine({'witness_verified':None},p,7,'frozen')['minimum_degree_verified'])
 def test_witness_never_minimality_without_proof(self):
  self.assertFalse(combine({'witness_verified':True},{'proof_verified':False},192,'x')['minimum_degree_verified'])
 def test_exact_published_witness(self):
  graph=read_json(ROOT/'examples/published-he-192/network.json')
  out=witness(graph,192,Budget(5000000,60))
  self.assertEqual(out['actual_max_degree'],192)
  self.assertTrue(out['witness_verified'])
  self.assertEqual(out['minimum_degree_upper_bound'],192)
  self.assertFalse(out['minimum_degree_verified'])
  self.assertFalse(out['improves_published_upper_bound'])
 def test_published_gowda_q8_witness(self):
  q=parse_claim(read_json(ROOT/'examples/published-gowda-q8/claim.json'))
  out=witness(read_json(ROOT/'examples/published-gowda-q8/network.json'),q,Budget(5000000,120))
  self.assertEqual(out['actual_max_degree'],8)
  self.assertEqual(out['vertex_orbits'],16)
  self.assertTrue(out['witness_verified'])
  self.assertEqual(out['status'],'counterexample_upper_bound_verified')
  self.assertFalse(out['improves_published_upper_bound'])
  self.assertFalse(out['minimum_degree_verified'])
  self.assertTrue(out['theta_decimal_interval'][0].startswith('4.2234612738'))
 def test_best_published_q7_is_not_a_witness(self):
  out=witness(read_json(ROOT/'examples/q7-7773-below/network.json'),7,Budget(5000000,120))
  self.assertEqual(out['status'],'not_a_counterexample')
  self.assertTrue(out['theta_decimal_interval'][0].startswith('3.9106680867'))
 def test_published_q7_below_is_not_a_witness(self):
  graph=read_json(ROOT/'examples/published-q7-below/network.json')
  out=witness(graph,7,Budget(5000000,60))
  self.assertFalse(out['witness_verified'])
  self.assertFalse(out['minimum_degree_verified'])
  self.assertEqual(out['status'],'not_a_counterexample')
 def test_saved_proof_receipt_is_not_an_input(self):
  import tempfile,shutil
  with tempfile.TemporaryDirectory() as t:
   folder=Path(t)
   for name in ['claim.json','network.json']:
    shutil.copyfile(ROOT/'examples/published-gowda-q8'/name,folder/name)
   (folder/'proof.json').write_text(json.dumps({'proof_verified':True,'q0':8,'minimum_degree_verified':True}))
   out=check(folder)
   self.assertTrue(out['witness_verified'])
   self.assertFalse(out['minimum_degree_verified'])
   self.assertFalse(out['valid'])
   self.assertEqual(out['proof']['status'],'proof_missing')
 def test_main_cli_partial_has_nonzero_exit(self):
  import subprocess
  p=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(ROOT/'examples/published-gowda-q8'),'--witness-only'],text=True,stdout=subprocess.PIPE,timeout=120)
  out=json.loads(p.stdout)
  self.assertNotEqual(p.returncode,0)
  self.assertFalse(out['valid'])
  self.assertTrue(out['network_valid'])
  self.assertTrue(out['witness_verified'])
  self.assertFalse(out['minimum_degree_verified'])
 def test_null_network_public_cli_is_structured_rejection(self):
  import tempfile,subprocess
  with tempfile.TemporaryDirectory() as t:
   folder=Path(t);(folder/'claim.json').write_text('{"schema":1,"q0":7}');(folder/'network.json').write_text('null')
   p=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(folder)],text=True,stdout=subprocess.PIPE,timeout=5)
   self.assertNotEqual(p.returncode,0)
   out=json.loads(p.stdout)
   self.assertEqual(out['status'],'invalid_submission')
   self.assertFalse(out['minimum_degree_verified'])
 def test_resource_failure_is_not_a_result(self):
  graph=read_json(ROOT/'examples/published-he-192/network.json')
  with self.assertRaises(Exhausted):witness(graph,192,Budget(1,60))

if __name__=='__main__':unittest.main()
