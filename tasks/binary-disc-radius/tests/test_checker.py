import copy
import json
import math
import random
import tempfile
import unittest
from fractions import Fraction as Q
from pathlib import Path

from verifier.check import (Invalid,ResourceLimit,REF_LO, REF_HI, evaluate, read_submission,
                            sqrt_bounds, pi_bounds, verify_geometry,rational)
from tests.reference_endpoint import certify

ROOT=Path(__file__).resolve().parents[1]


def example(name):
    return read_submission(ROOT/'examples'/name)


def transformed(gram,discs,k):
    a,b,c=gram
    return ((a,b+k*a,c+2*k*b+k*k*a),
            [((x-k*y)%1,y,r) for x,y,r in discs])


class GeometryTests(unittest.TestCase):
    def test_published_family(self):
        for name in ('published-06456','published-near-endpoint'):
            result=evaluate(*example(name))
            self.assertTrue(result['valid'])
            self.assertTrue(result['meets_density_target'])
            self.assertFalse(result['improves_reference'])

    def test_exact_equal_density_is_not_strict_improvement(self):
        result=evaluate(*example('equal-density'))
        self.assertTrue(result['valid'])
        self.assertEqual(result['density_comparison_exact_margin'],'0')
        self.assertFalse(result['meets_density_target'])

    def test_valid_but_dilute(self):
        result=evaluate(*example('dilute'))
        self.assertTrue(result['valid'])
        self.assertFalse(result['meets_density_target'])

    def test_simple_known_positive(self):
        result=evaluate(*example('square-positive'))
        self.assertTrue(result['meets_density_target'])
        self.assertAlmostEqual(float(result['density_interval'][0]),1.16*math.pi/4)

    def test_overlap_within_cell(self):
        r,g,ps=example('square-positive')
        ps[1]=(Q('0.1'),Q('0.1'),r)
        with self.assertRaises(Invalid):verify_geometry(g,ps)

    def test_overlap_across_cell_boundary(self):
        r,g,ps=example('dilute')
        ps[1]=(Q('0.99'),Q(0),r)
        with self.assertRaises(Invalid):verify_geometry(g,ps)

    def test_self_image_overlap(self):
        r,g,ps=example('square-positive')
        with self.assertRaises(Invalid):verify_geometry((Q(3),Q(0),Q(4)),ps)

    def test_tangency_is_accepted(self):
        r,g,ps=example('square-positive')
        ps[1]=(Q('0.7'),Q(0),r)
        # Contact with x=0 across x=1 is too close: use an isolated bigger cell.
        g=(Q(16),Q(0),Q(16));ps[1]=(Q('0.35'),Q(0),r)
        self.assertTrue(evaluate(r,g,ps)['valid'])

    def test_extremely_skew_basis_preserves_answer(self):
        r,g,ps=example('published-near-endpoint')
        original=evaluate(r,g,ps)
        newg,newps=transformed(g,ps,10**8)
        result=evaluate(r,newg,newps)
        self.assertEqual(original['density_interval'],result['density_interval'])
        self.assertEqual(original['meets_density_target'],result['meets_density_target'])

    def test_skew_self_image_far_outside_adjacent_cells(self):
        r,g,ps=example('square-positive')
        badg,badps=transformed((Q(4),Q(0),Q(1)),ps,1000)
        with self.assertRaises(Invalid):verify_geometry(badg,badps)

    def test_skew_interdisc_collision_far_outside_adjacent_cells(self):
        r,g,ps=example('dilute')
        ps[1]=(Q('0.99'),Q(0),r)
        newg,newps=transformed(g,ps,1000)
        with self.assertRaises(Invalid):verify_geometry(newg,newps)

    def test_supercell_has_same_density(self):
        r,(a,b,c),ps=example('published-near-endpoint')
        doubled=[((x+u)/2,y,radius) for x,y,radius in ps for u in (0,1)]
        original=evaluate(r,(a,b,c),ps)
        result=evaluate(r,(4*a,2*b,c),doubled)
        self.assertEqual(original['density_interval'],result['density_interval'])

    def test_distinct_entries_same_periodic_center_rejected(self):
        r,g,ps=example('square-positive')
        ps[1]=(ps[0][0],ps[0][1],r)
        with self.assertRaises(Invalid):verify_geometry(g,ps)

    def test_reflection_of_lattice(self):
        r,(a,b,c),ps=example('published-06456')
        reflected=[(x,(-y)%1,rad) for x,y,rad in ps]
        self.assertEqual(evaluate(r,(a,-b,c),reflected)['density_interval'],
                         evaluate(r,(a,b,c),ps)['density_interval'])

    def test_no_new_record_from_rounded_paper_endpoint(self):
        r,g,ps=example('published-near-endpoint')
        self.assertGreater(r,Q('0.6456'))
        self.assertFalse(evaluate(r,g,ps)['improves_reference'])


class ArithmeticTests(unittest.TestCase):
    def test_sqrt_bounds_exact(self):
        for x in (Q(0),Q(1),Q(2),Q(12),Q(17,31),Q(10**40,13)):
            lo,hi=sqrt_bounds(x)
            self.assertLessEqual(lo*lo,x)
            self.assertGreaterEqual(hi*hi,x)
            self.assertLessEqual(hi-lo,Q(1,2**256))

    def test_pi_known_decimal_control(self):
        lo,hi=pi_bounds()
        knownlo=Q('3.14159265358979323846264338327950288419716939937510')
        knownhi=Q('3.14159265358979323846264338327950288419716939937511')
        self.assertGreater(lo,knownlo)
        self.assertLess(hi,knownhi)

    def test_reference_is_certified_not_rounded(self):
        result=certify()
        self.assertGreater(Q(result['derivative_lower']),0)
        self.assertLess(REF_HI-REF_LO,Q(1,10**48))


class InputTests(unittest.TestCase):
    def write_then_read(self,data):
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'packing.json';p.write_text(json.dumps(data))
            return read_submission(p)

    def test_missing_species_rejected(self):
        data=json.loads((ROOT/'examples/square-positive/packing.json').read_text())
        data['discs'][1][0]='large'
        with self.assertRaises(Invalid):self.write_then_read(data)

    def test_nondegenerate_lattice_required(self):
        data=json.loads((ROOT/'examples/square-positive/packing.json').read_text())
        data['gram']=['4','4','4']
        with self.assertRaises(Invalid):self.write_then_read(data)

    def test_floating_point_tokens_rejected(self):
        data=json.loads((ROOT/'examples/square-positive/packing.json').read_text())
        data['ratio']=0.4
        with self.assertRaises(Invalid):self.write_then_read(data)

    def test_more_than_96_digits_are_supported(self):
        value='0.'+'1234567890'*20
        self.assertEqual(rational(value),Q(value))

    def test_precision_resource_limit_is_inconclusive_exception(self):
        with self.assertRaises(ResourceLimit):rational(str(2**9000))

    def test_distance_resource_limit_is_inconclusive_exception(self):
        from unittest.mock import patch
        with patch('verifier.check.MAX_TESTS',0):
            with self.assertRaises(ResourceLimit):evaluate(*example('square-positive'))

    def test_candidate_resource_limit_is_inconclusive_exception(self):
        from unittest.mock import patch
        with patch('verifier.check.MAX_CANDIDATE_VISITS',0):
            with self.assertRaises(ResourceLimit):evaluate(*example('square-positive'))

    def test_cli_precision_exhaustion_is_not_physical_invalidity(self):
        import contextlib
        import io
        from unittest.mock import patch
        from verifier.check import main
        data=json.loads((ROOT/'examples/square-positive/packing.json').read_text())
        data['ratio']=str(2**8193-1)+'/'+str(2**8193)
        with tempfile.TemporaryDirectory() as directory:
            p=Path(directory)/'packing.json';p.write_text(json.dumps(data))
            output=io.StringIO()
            with patch('sys.argv',['check.py',str(p)]),contextlib.redirect_stdout(output):
                code=main()
            result=json.loads(output.getvalue())
        self.assertEqual(code,2)
        self.assertEqual(result['status'],'inconclusive')
        self.assertIsNone(result['valid'])


if __name__=='__main__':unittest.main()
