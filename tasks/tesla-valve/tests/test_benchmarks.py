"""Binding and reporting controls; the Lean baseline is replayed separately."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
import check

class BenchmarkTests(unittest.TestCase):
    def benchmark(self,d,value):
        p=Path(d)/'benchmark.json';p.write_text(json.dumps(value));return p

    def test_mismatch_rejected_before_proof(self):
        with patch.object(check,'backend') as proof:
            with self.assertRaisesRegex(ValueError,'external benchmark'):
                check.evaluate(ROOT/'examples/primary-poiseuille',ROOT/'benchmarks/re10.json')
            proof.assert_not_called()

    def test_invalid_external_input_never_defaults(self):
        for value in [None,{}, {'schema':'tesla-reynolds-benchmark-v1','id':'bad','reynolds':'0'},
                      {'schema':'tesla-reynolds-benchmark-v1','id':'bad','reynolds':'-1'}]:
            with self.subTest(value=value),tempfile.TemporaryDirectory() as d:
                with self.assertRaises(ValueError):check.load_benchmark(self.benchmark(d,value))

    def test_duplicate_benchmark_key_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'benchmark.json';p.write_text('{"schema":"tesla-reynolds-benchmark-v1","id":"x","id":"y","reynolds":"10"}')
            with self.assertRaisesRegex(ValueError,'duplicate'):check.load_benchmark(p)

    def test_equivalent_rationals_identify_same_instance(self):
        with tempfile.TemporaryDirectory() as d:
            a=check.load_benchmark(self.benchmark(d,{'schema':'tesla-reynolds-benchmark-v1','id':'x','reynolds':'10'}))
            b=check.load_benchmark(self.benchmark(d,{'schema':'tesla-reynolds-benchmark-v1','id':'x','reynolds':'20/2'}))
            self.assertEqual(a,b)

    def test_valid_control_does_not_meet_existence_target(self):
        with patch.object(check,'backend',return_value=lambda *args,**kwargs:{'valid':True}):
            result=check.evaluate(ROOT/'examples/primary-poiseuille')
        self.assertTrue(result['valid']);self.assertFalse(result['existence_target_met'])
        self.assertEqual(result['evaluation_track'],'strict_rectification_existence')
        self.assertIsNone(result['certified_optimization_score']);self.assertIsNone(result['benchmark'])

    def test_external_re_is_bound_in_receipt(self):
        with patch.object(check,'backend',return_value=lambda *args,**kwargs:{'valid':True}):
            result=check.evaluate(ROOT/'examples/primary-poiseuille',ROOT/'benchmarks/control-re1-100.json')
        self.assertEqual(result['benchmark']['reynolds'],'1/100')
        self.assertEqual(result['evaluation_track'],'fixed_re_optimization')
        self.assertEqual(result['certified_optimization_score'],'1/1')

    def test_failed_proof_never_earns_score(self):
        with patch.object(check,'backend',return_value=lambda *args,**kwargs:{'valid':False}):
            result=check.evaluate(ROOT/'examples/primary-poiseuille',ROOT/'benchmarks/control-re1-100.json')
        self.assertFalse(result['valid']);self.assertNotIn('certified_optimization_score',result)

if __name__=='__main__':unittest.main()
