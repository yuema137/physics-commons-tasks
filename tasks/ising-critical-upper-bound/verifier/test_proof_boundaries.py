"""Small host-boundary controls; no Docker/proof search is performed here."""
import base64,json,os,pathlib,subprocess,tempfile,unittest
from unittest.mock import patch
import safe_proof_worker as w
P=pathlib.Path
class Boundaries(unittest.TestCase):
 def intake(self,create):
  with tempfile.TemporaryDirectory() as d:
   root=P(d);src=root/'source';out=root/'out';src.mkdir();out.mkdir();(src/'Solution.lean').write_text('theorem submittedProof : True := True.intro\n');create(src)
   return w.snapshot_sources(src,out)
 def test_fifo_does_not_block(self):
  with self.assertRaises(w.Unverified):self.intake(lambda p:os.mkfifo(p/'blocked.lean'))
 def test_symlink_rejected(self):
  with self.assertRaises(OSError):self.intake(lambda p:(p/'alias').symlink_to('/tmp',target_is_directory=True))
 def test_precompiled_artifact_rejected(self):
  with self.assertRaises(w.Unverified):self.intake(lambda p:(p/'Solution.olean').write_bytes(b'x'))
 def test_source_byte_budget(self):
  with self.assertRaises(w.Unverified):self.intake(lambda p:(p/'Big.lean').write_bytes(b'x'*(1024**2+1)))
 def test_ignored_entries_consume_budget(self):
  def create(p):
   for i in range(257):(p/('ignored'+str(i))).write_text('')
  with self.assertRaises(w.Unverified):self.intake(create)
 def test_duplicate_carrier_rejected(self):
  with self.assertRaises(w.Unverified):w.decode(b'{"ok":true,"ok":false}')
 def test_nonascii_carrier_rejected(self):
  with self.assertRaises(UnicodeDecodeError):w.decode('{"ok":true}'.encode('utf-16'))
 def test_deep_carrier_rejected_before_json(self):
  with self.assertRaises(w.Unverified):w.decode(b'['*9+b'0'+b']'*9)
 def test_integer_and_nonfinite_carrier_rejected(self):
  for raw in [b'{"n":'+b'9'*25+b'}',b'{"n":NaN}',b'{"n":1e999}']:
   with self.assertRaises(w.Unverified):w.decode(raw)
 def test_carrier_cannot_export_trusted_module(self):
  with tempfile.TemporaryDirectory() as d:
   r={'artifacts':{'Challenge.olean':base64.b64encode(b'fake').decode()}}
   with self.assertRaises(w.Unverified):w.stage_artifacts(r,['Solution'],P(d))
 def test_artifact_traversal_and_native_library_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   for name in ['../Solution.olean','Solution.so','Solution.olean/../../Challenge.olean']:
    with self.assertRaises(w.Unverified):w.stage_artifacts({'artifacts':{name:'eA=='}},['Solution'],P(d))
 def test_uncertain_create_blocks_following_launch(self):
  old=w._BLOCKED_CLEANUP;w._BLOCKED_CLEANUP=None
  try:
   replies=[subprocess.CompletedProcess([],1,b'',b'transport error'),subprocess.CompletedProcess([],1,b'',b'no such container'),subprocess.CompletedProcess([],0,b'',b'')]
   with patch.object(w.subprocess,'run',side_effect=replies) as run:
    with self.assertRaises(w.Unverified) as caught:w.phase({'phase':'compile'},[],1)
    self.assertFalse(caught.exception.phase_receipt['terminated_and_removed']);self.assertTrue(w._BLOCKED_CLEANUP)
    with self.assertRaises(w.Unverified):w.phase({'phase':'compile'},[],1)
    self.assertEqual(run.call_count,3)
  finally:w._BLOCKED_CLEANUP=old
if __name__=='__main__':unittest.main()
