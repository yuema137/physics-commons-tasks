import json
import sys
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from ising import verify,Invalid,Exhausted,Budget,rational

class KnownPhysics(unittest.TestCase):
    def load(self,name):return json.loads((ROOT/'examples'/name/'network.json').read_text())
    def test_exact_square_and_triangle(self):
        self.assertEqual(verify(self.load('square'))['critical_polynomial'],[1,-2,-1])
        self.assertEqual(verify(self.load('triangular'))['critical_polynomial'],[1,-3,-3,1])
    def test_laves_reference_temperature(self):
        r=verify(self.load('laves-star'))
        self.assertEqual(r['actual_max_degree'],12)
        lo,hi=map(Q,r['theta_interval'])
        self.assertGreater(lo,Q('5.00704969054264476969'))
        self.assertLess(hi,Q('5.00704969054264476970'))
    def test_resource_is_not_invalidity(self):
        with self.assertRaises(Exhausted):verify(self.load('square'),Budget(work=1))
    def test_fraction_syntax_without_hidden_exponents(self):
        self.assertEqual(rational('-1/3'),-Q(1,3))
        self.assertEqual(rational('.125'),Q(1,8))
        with self.assertRaises(Invalid):rational('1e1000000000')
    def test_budget_cannot_change_graph_degree(self):
        d=self.load('laves-star');d['q_budget']=11
        with self.assertRaises(Invalid):verify(d)

if __name__=='__main__':unittest.main()
