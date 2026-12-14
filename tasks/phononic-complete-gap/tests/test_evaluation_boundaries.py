"""Round-2 adversarial controls; real containers are replayed separately."""
import base64
from fractions import Fraction as F
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/'verifier'),str(ROOT/'tools')]
from exact import Invalid,Unresolved,q
from safe_io import read_json,read_bytes,decode_json
from evaluation_common import artifact_hash,canonical_snapshot
import evaluate_method as ev


def frame(files=None,**extra):
    data={'protocol':2,'method_exitcode':0,'files':files or {},'file_errors':{}};data.update(extra)
    return json.dumps(data).encode()


class InputTests(unittest.TestCase):
    def test_decimal_preflight_before_fraction_allocation(self):
        for text in ('1e1000000000000','-1e-99999999999999','1_0e+99999999999','1e٩٩٩٩٩٩٩٩٩٩٩٩'):
            with patch('exact.F',side_effect=AssertionError('Fraction must not run')):
                with self.assertRaises(Unresolved):q(text)
        self.assertEqual(q('1e3'),F(1000));self.assertEqual(q('1e-3'),F(1,1000))
        with self.assertRaises(Unresolved):decode_json(b'1'*3000)

    def test_regular_reader_rejects_special_files_and_symlink_parents(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'ok').write_text('{}')
            self.assertEqual(read_json(root/'ok',2),{})
            with self.assertRaises(Unresolved):read_json(root/'ok',1)
            (root/'link').symlink_to(root/'ok')
            with self.assertRaises(Invalid):read_json(root/'link')
            os.mkfifo(root/'fifo')
            with self.assertRaises(Invalid):read_json(root/'fifo')
            (root/'real').mkdir();(root/'real/x').write_text('{}');(root/'alias').symlink_to(root/'real',target_is_directory=True)
            with self.assertRaises(Invalid):read_json(root/'alias/x',root=root)

    def test_null_instance_rejected_through_public_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            null=Path(tmp)/'null.json';null.write_text('null')
            run=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(ROOT/'examples/classic-cube'),
                '--instance',str(null)],capture_output=True,text=True,timeout=10)
            self.assertEqual(run.returncode,1,run.stderr)
            self.assertFalse(json.loads(run.stdout)['valid'])


class SnapshotTests(unittest.TestCase):
    def test_canonical_snapshot_freezes_empty_dirs_permissions_and_times(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';source.mkdir();(source/'design.py').write_text('pass')
            (source/'empty').mkdir();before=artifact_hash(source)[0]
            digest,_=canonical_snapshot(source,root/'frozen')
            self.assertEqual(before,digest)
            self.assertEqual((root/'frozen/design.py').stat().st_mtime_ns,0)
            (source/'later').mkdir();self.assertNotEqual(artifact_hash(source)[0],digest)
            self.assertFalse((root/'frozen/later').exists())
            (source/'later').rmdir();(source/'design.py').chmod(0o755)
            self.assertNotEqual(artifact_hash(source)[0],digest)

    def test_fresh_sampling_retains_snapshot_and_frozen_configuration(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);source=root/'source';source.mkdir();(source/'design.py').write_text('pass')
            command=[sys.executable,str(ROOT/'tools/sample_material_suite.py'),'--domain',str(ROOT/'instances/fresh-test-domain.json'),
                '--method',str(source),'--image-id','sha256:'+'0'*64,'--verifier-image-id','sha256:'+'1'*64,
                '--seed','173','--count','2','--output',str(root/'sample')]
            run=subprocess.run(command,capture_output=True,text=True)
            self.assertEqual(run.returncode,0,run.stderr)
            manifest=json.loads((root/'sample/suite.json').read_text())
            self.assertEqual(manifest['snapshot_format'],'canonical-method-v2')
            self.assertEqual(manifest['evaluation_config']['repeats'],2)
            self.assertEqual(artifact_hash(root/'sample/method-snapshot')[0],manifest['method_sha256'])
            (source/'design.py').write_text('changed')
            self.assertNotEqual(artifact_hash(source)[0],manifest['method_sha256'])


class ProtocolTests(unittest.TestCase):
    def test_export_does_not_authorize_filenames_or_verdicts(self):
        code,files,errors=ev.decode_export(frame({'structure.json':base64.b64encode(b'{}').decode()}),2)
        self.assertEqual(files,{'structure.json':b'{}'})
        for raw in (frame({'../../check.py':'e30='}),frame({},valid=True),frame({'structure.json':'A'*20}),
                    b'{"protocol":2,"protocol":2,"method_exitcode":0,"files":{},"file_errors":{}}'):
            with self.assertRaises((ValueError,Invalid)):ev.decode_export(raw,2)

    def test_export_structure_is_bounded_before_json_allocation(self):
        for raw in (b'{"x":'+b'['*2000+b'0'+b']'*2000+b'}', b'{"a":{"b":{"c":0}}}',
                    b'{'+b','.join(b'"x%d":0'%i for i in range(50))+b'}'):
            with self.assertRaises(ValueError):ev.decode_export(raw,1024)
        with self.assertRaises(Unresolved):ev.decode_export(b'{"protocol":'+b'1'*3000+b'}',10000)

    def test_intake_budget_rejects_sparse_assets_and_fifo(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'design.py').write_text('pass')
            with (root/'large').open('wb') as file:file.truncate(100000000)
            with self.assertRaisesRegex(ValueError,'budget'):artifact_hash(root,max_bytes=10000)
            (root/'large').unlink();os.mkfifo(root/'pipe')
            with self.assertRaises(ValueError):artifact_hash(root)

    def test_create_transport_failure_stays_uncertain(self):
        with patch('evaluate_method.bounded_process',side_effect=OSError('transport dropped')),patch('evaluate_method.cleanup_container',return_value={'confirmed':False}) as cleanup:
            result=ev.container_run(['docker','create','--name','case'],1,1024)
            self.assertTrue(cleanup.call_args.args[1])
            self.assertFalse(result['cleanup']['confirmed'])

    def test_export_requires_one_utf8_character_stream(self):
        encoded=frame({'outcome.json':base64.b64encode(b'{}').decode()})
        self.assertEqual(ev.decode_export(encoded,2)[1],{'outcome.json':b'{}'})
        for encoding in ('utf-16','utf-32'):
            with self.assertRaises((UnicodeError,ValueError)):
                ev.decode_export(encoded.decode().encode(encoding),1000)

    def test_ignored_cache_names_still_consume_intake_scan_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);(root/'design.py').write_text('pass')
            for i in range(20):(root/('cache'+str(i)+'.pyc')).write_text('')
            with self.assertRaisesRegex(ValueError,'entry intake budget'):
                artifact_hash(root,max_entries=10)

    def test_capped_process_drains_without_unbounded_capture(self):
        result=ev.bounded_process([sys.executable,'-c','import sys;sys.stdout.write("x"*1000000)'],3,1000)
        self.assertEqual(result['status'],'stream-limit');self.assertLessEqual(len(result['stdout']),1000)
        result=ev.bounded_process([sys.executable,'-c','import time;time.sleep(2)'],.05,1000)
        self.assertEqual(result['status'],'timeout')

    def test_declared_volumes_rejected(self):
        result={'status':'completed','returncode':0,'stdout':b'[{"Id":"x","Config":{"Volumes":{"/escape":{}}}}]'}
        with patch('evaluate_method.bounded_process',return_value=result):
            with self.assertRaisesRegex(ValueError,'VOLUME'):ev.inspect_image('candidate')

    def test_cleanup_requires_successful_daemon_query_and_settled_create(self):
        okay={'status':'completed','returncode':0,'stdout':b''}
        failed={'status':'completed','returncode':1,'stdout':b''}
        with patch('evaluate_method.bounded_process',side_effect=[okay,failed]):
            self.assertFalse(ev.cleanup_container('case')['confirmed'])
        with patch('evaluate_method.bounded_process',return_value=okay):
            self.assertFalse(ev.cleanup_container('case',creation_uncertain=True)['confirmed'])
            self.assertTrue(ev.cleanup_container('case')['confirmed'])

    def test_unavailable_comparisons_are_null(self):
        report={'cases':[{'runs':[{'verification':{'valid':None},'output_sha256':{'outcome.json':'same'}} for _ in range(2)]}]}
        ev.metrics(report);case=report['cases'][0]
        self.assertIsNone(case['certificate_bytes_identical']);self.assertIsNone(case['certified_score_identical'])
        self.assertTrue(case['outcome_bytes_identical'])

    def test_cleanup_failure_retains_whole_schedule_without_reading_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);method=root/'method';method.mkdir();(method/'design.py').write_text('raise RuntimeError("never host")')
            manifest=root/'suite.json';manifest.write_text(json.dumps({'cases':[
                {'id':name,'instance':str(ROOT/'instances/identical.json')} for name in ('a','b')]}))
            argv=['evaluate_method.py',str(manifest),'--method',str(method),'--image','candidate',
                '--verifier-image','trusted','--output',str(root/'run')]
            result={'status':'completed','returncode':0,'stdout':frame(), 'cleanup':{'confirmed':False}}
            with patch.object(sys,'argv',argv),patch('evaluate_method.inspect_image',side_effect=['candidate-id','trusted-id']),patch('evaluate_method.container_run',return_value=result):
                self.assertEqual(ev.main(),1)
            report=json.loads((root/'run/report.json').read_text())
            self.assertEqual(len(report['cases']),2)
            self.assertEqual(report['cases'][1]['runs'][0]['generation_status'],'not-run-cleanup-unconfirmed')
            self.assertFalse(any('output_sha256' in row for row in report['cases'][1]['runs']))

if __name__=='__main__':unittest.main(verbosity=2)
