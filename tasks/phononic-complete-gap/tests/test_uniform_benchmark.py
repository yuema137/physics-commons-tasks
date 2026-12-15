"""Scientific domain controls for the fixed public uniform benchmark."""
from fractions import Fraction as F
import itertools
import json
from pathlib import Path
import sys
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from material_domain import parse_domain, material_bounds, point_instance, frequency_factors
from materials import DEFAULT_INSTANCE, parse_instance

class BenchmarkMTests(unittest.TestCase):
    def setUp(self):
        self.box=parse_domain(json.loads((ROOT/'instances/uniform-benchmark-M.json').read_text()))
        self.anchor,_=parse_instance(DEFAULT_INSTANCE)

    def test_exact_fixed_domain_and_anchor_interior(self):
        self.assertEqual(self.box,[[F(10),F(14)],[F(75),F(105)],
                                  [F(17,50),F(39,100)],[F(8,25),F(37,100)]])
        A,B=DEFAULT_INSTANCE['materials']
        coordinates=[F(B['density_kg_m3'])/F(A['density_kg_m3']),
                     F(B['young_GPa'])/F(A['young_GPa']),F(A['poisson']),F(B['poisson'])]
        for value,(lo,hi) in zip(coordinates,self.box):
            self.assertLess(lo,value);self.assertLess(value,hi)

    def test_stability_and_known_no_gap_locus_excluded(self):
        ranges=material_bounds(self.box)
        for phase in ranges:
            for lo,hi in phase:self.assertGreater(lo,0);self.assertGreaterEqual(hi,lo)
        self.assertGreater(self.box[0][0],1)
        self.assertGreater(ranges[1][1][0],1)
        for values in itertools.product(*[[lo,(lo+hi)/2,hi] for lo,hi in self.box]):
            mats,_=parse_instance(point_instance(values))
            for (lam,mu,rho),phase in zip(mats,ranges):
                for value,(lo,hi) in zip((lam+F(2,3)*mu,mu,rho),phase):
                    self.assertLessEqual(lo,value);self.assertLessEqual(value,hi)

    def test_existing_anchor_transport_does_not_solve_M(self):
        L,U=frequency_factors(self.box,self.anchor)
        margin=L*F(101,20)**2-U*F(99,20)**2
        self.assertEqual(margin,F(-72872749749681577,2846309395110090))
        self.assertLess(margin,0)
        # A pointwise obstruction for this bound also prevents subdivision alone
        # from turning this same anchor into a complete positive M certificate.
        corner=[self.box[0][1],self.box[1][0],self.box[2][0],self.box[3][1]]
        L,U=frequency_factors([[v,v] for v in corner],self.anchor)
        self.assertLess(L*F(101,20)**2-U*F(99,20)**2,0)
        smoke=parse_domain(json.loads((ROOT/'instances/uniform-cube-domain.json').read_text()))
        L,U=frequency_factors(smoke,self.anchor)
        self.assertGreater(L*F(101,20)**2-U*F(99,20)**2,0)

if __name__=='__main__':unittest.main(verbosity=2)
