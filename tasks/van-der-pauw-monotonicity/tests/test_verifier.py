import copy
import json
import math
import random
import unittest
from fractions import Fraction as Q
from pathlib import Path

from verifier.check import rational,unique_object,validate,verdict
from verifier.intervals import Interval,pi_interval,trig_interval
from verifier.model import response

ROOT = Path(__file__).resolve().parents[1]


class DirectedArithmetic(unittest.TestCase):
    def test_rational_arithmetic_enclosures(self):
        random.seed(281)
        for _ in range(100):
            x,y = (Q(random.randint(-100,100),random.randint(1,100)) for _ in range(2))
            ix,iy = Interval.exact(x,128),Interval.exact(y,128)
            for interval,exact in [(ix+iy,x+y),(ix-iy,x-y),(ix*iy,x*y)]:
                self.assertLessEqual(Q(interval.lo,interval.scale),exact)
                self.assertGreaterEqual(Q(interval.hi,interval.scale),exact)
            if y:
                interval = ix/iy
                self.assertLessEqual(Q(interval.lo,interval.scale),x/y)
                self.assertGreaterEqual(Q(interval.hi,interval.scale),x/y)

    def test_pi_and_trig_float_replay(self):
        # libm isn't used in certification. This independent 53-bit replay
        # catches gross convention errors; it cannot validate 128-bit accuracy.
        pi = pi_interval(128)
        self.assertAlmostEqual(float(Q(pi.lo,pi.scale)),math.pi,places=15)
        for i in range(1,30):
            x = pi*Interval.exact(Q(i,30),128)
            for kind,fn in [('sin',math.sin),('cos',math.cos)]:
                value = trig_interval(x,kind)
                mid = float(Q(value.lo+value.hi,2*value.scale))
                self.assertAlmostEqual(mid,fn(math.pi*i/30),places=14)

    def test_trig_against_exact_rational_series(self):
        # Independent Fraction polynomial, evaluated without fixed-point
        # arithmetic. Its Taylor remainder is far narrower than 128-bit ulps.
        for x in [Q(1,3),Q(7,5),Q(3)]:
            for kind,start in [('sin',1),('cos',0)]:
                exact_sum=Q(0)
                for n in range(100):
                    d=2*n+start
                    exact_sum += (-1)**n*x**d/math.factorial(d)
                d=200+start
                remainder=x**d/math.factorial(d)
                enclosed=trig_interval(Interval.exact(x,128),kind)
                self.assertLessEqual(Q(enclosed.lo,enclosed.scale),exact_sum-remainder)
                self.assertGreaterEqual(Q(enclosed.hi,enclosed.scale),exact_sum+remainder)


class AnnularResponse(unittest.TestCase):
    def fixture(self,name='symmetric'):
        return json.loads((ROOT/f'examples/{name}/counterexample.json').read_text())

    def test_symmetric_known_case(self):
        result = verdict(self.fixture())
        self.assertEqual(result['status'],'not_a_counterexample')
        self.assertFalse(result['valid'])
        values = [Q(int(v['lower_numerator']),int(v['denominator'])) for v in [result['F_a1'],result['F_a2']]]
        self.assertTrue(0<values[1]<values[0]<1)

    def test_asymmetric_known_case(self):
        result = verdict(self.fixture('asymmetric'))
        self.assertEqual(result['status'],'not_a_counterexample')

    def test_independent_fourier_formula(self):
        # Eq.(6) of Ausserlechner (2022), separated into exact disk log
        # plus absolutely convergent hole correction. Ordinary doubles are
        # independent controls, not the actual certification arithmetic.
        contacts = (Q(1,7),Q(3,8),Q(4,5))
        a = Q(2,5)
        def potential(t,s,k):
            def kernel(d):
                angle = 2*math.pi*float(d)
                value = -math.log(2*abs(math.sin(angle/2)))
                for n in range(1,100):
                    q = float(a)**(2*n)
                    value += 2*q/(1-q)*math.cos(n*angle)/n
                return value
            return kernel(t-s)-kernel(t-k)
        t1,t2,t3 = contacts
        r1 = potential(t3,0,t1)-potential(t2,0,t1)
        r2 = potential(0,t1,t2)-potential(t3,t1,t2)
        expected = math.exp(-r1)+math.exp(-r2)
        enclosed,_ = response(a,contacts,192)
        mid = float(Q(enclosed.lo+enclosed.hi,2*enclosed.scale))
        self.assertAlmostEqual(mid,expected,places=14)

    def test_disk_limit(self):
        enclosed,_ = response(Q(1,10**10),(Q(1,7),Q(3,8),Q(4,5)),192)
        mid = Q(enclosed.lo+enclosed.hi,2*enclosed.scale)
        self.assertLess(abs(mid-1),Q(1,10**18))

    def test_cyclic_relabeling(self):
        c = (Q(1,7),Q(3,8),Q(4,5))
        shifted = (c[1]-c[0],c[2]-c[0],1-c[0])
        first,_ = response(Q(2,5),c,192)
        second,_ = response(Q(2,5),shifted,192)
        self.assertLessEqual(first.lo,second.hi)
        self.assertLessEqual(second.lo,first.hi)

    def test_precision_refinement(self):
        c = (Q(1,7),Q(3,8),Q(4,5))
        lo,_ = response(Q(2,5),c,96)
        hi,_ = response(Q(2,5),c,256)
        self.assertLessEqual(Q(lo.lo,lo.scale),Q(hi.hi,hi.scale))
        self.assertGreaterEqual(Q(lo.hi,lo.scale),Q(hi.lo,hi.scale))
        self.assertLess(Q(hi.hi-hi.lo,hi.scale),Q(lo.hi-lo.lo,lo.scale))

    def test_near_one_is_inconclusive_not_counterexample(self):
        obj=self.fixture();obj.update(hole_radii=['999/1000','9999/10000'],max_terms=10)
        self.assertEqual(verdict(obj)['status'],'inconclusive')

    def test_close_contact_and_radius(self):
        obj=self.fixture();obj.update(contacts_turns=['1/1000000','1/500000','3/4'],
                                      hole_radii=['1/4','250001/1000000'])
        self.assertFalse(verdict(obj)['valid'])

    def test_product_underflow_is_inconclusive(self):
        obj=self.fixture();denominator='1'+'0'*50
        obj['contacts_turns']=[f'{n}/{denominator}' for n in (1,2,3)]
        result=verdict(obj)
        self.assertEqual(result['status'],'inconclusive')
        self.assertTrue(result['input_valid'])

    def test_invalid_inputs(self):
        for field,value in [('contacts_turns',['1/4','1/4','3/4']),
                            ('contacts_turns',['0','1/2','3/4']),
                            ('hole_radii',['1/2','1/4']),('hole_radii',['0','1/2']),
                            ('hole_radii',['1/4','1']),('schema',True),
                            ('precision_bits',True),('max_terms',0)]:
            obj=self.fixture();obj[field]=value
            with self.assertRaises(ValueError):validate(obj)
        with self.assertRaises(ValueError):rational(0.1)
        with self.assertRaises(ValueError):rational('NaN')
        with self.assertRaises(ValueError):json.loads('{"x":1,"x":2}',object_pairs_hook=unique_object)


if __name__=='__main__':
    unittest.main()
