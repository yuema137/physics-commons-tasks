from fractions import Fraction as Q
from pathlib import Path
import json
import math
import subprocess
import sys
import tempfile
import unittest

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from verifier import check as c
from mpmath import mp


class GeometryAndMomentTests(unittest.TestCase):
    def setUp(self):
        self.square=[[-1,-1],[1,-1],[1,1],[-1,1]]

    def test_normalization_moments(self):
        p,b=c.check_geometry([self.square])
        raw=c.polygon_radial_moments(p[0],2)
        self.assertEqual(raw,[Q(4),Q(8,3),Q(112,45)])
        moments=c.aperture_moments(p,b,2)
        self.assertIn(c.I(Q(1,6)),moments[1])
        self.assertIn(c.I(Q(7,180)),moments[2])

    def test_scale_rotation_and_winding_do_not_change_model(self):
        p,b=c.check_geometry([self.square])
        transformed=[[-3*y,3*x] for x,y in reversed(self.square)]
        pp,bb=c.check_geometry([transformed])
        a=c.aperture_moments(p,b,8)
        d=c.aperture_moments(pp,bb,8)
        self.assertEqual([str(x) for x in a],[str(x) for x in d])

    def test_nonconvex_free_contour(self):
        shape=[[-1,-1],[1,-1],[1,0],[0,0],[0,1],[-1,1]]
        p,b=c.check_geometry([shape])
        self.assertEqual(b,3)
        self.assertEqual(c.polygon_radial_moments(p[0],0)[0],3)

    def test_nested_open_opaque_area(self):
        p,b=c.load(ROOT/'examples/nested')
        self.assertEqual(b,1)
        self.assertEqual(c.aperture_moments(p,b,0)[0],c.I(1))

    def test_crossing_and_touching_contours_rejected(self):
        for shapes in [
            [[[0,0],[1,1],[0,1],[1,0]]],
            [self.square,[[0,0],[1,0],[0,1]]],
            [self.square,[[2,2],[3,2],[2,3]]],
            [[[0,0],[2,0],[1,0],[1,1],[0,1]]],
        ]:
            with self.subTest(shapes=shapes),self.assertRaises(ValueError):
                c.check_geometry(shapes)

    def test_skinny_aperture_cannot_evade_physical_size(self):
        with self.assertRaises(ValueError):
            c.check_geometry([[[-10,-1],[10,-1],[10,1],[-10,1]]])

    def test_more_than_sixty_four_vertices_are_admitted(self):
        polygon=[[round(1000*math.cos(2*math.pi*j/80)),round(1000*math.sin(2*math.pi*j/80))]
                 for j in range(80)]
        p,b=c.check_geometry([polygon])
        self.assertEqual(len(p[0]),80)
        self.assertEqual(c.aperture_moments(p,b,0)[0],c.I(1))

    def test_more_than_sixteen_contours_are_admitted(self):
        radii=[100]+list(range(70,53,-1))
        contours=[[[-r,-r],[r,-r],[r,r],[-r,r]] for r in radii]
        p,b=c.check_geometry(contours)
        self.assertEqual(len(p),18)
        self.assertEqual(c.aperture_moments(p,b,0)[0],c.I(1))

    def test_more_than_two_hundred_fifty_six_total_vertices_are_admitted(self):
        polygon=[[round(100000*math.cos(2*math.pi*j/320)),round(100000*math.sin(2*math.pi*j/320))]
                 for j in range(320)]
        p,b=c.check_geometry([polygon])
        self.assertEqual(len(p[0]),320)
        self.assertEqual(c.aperture_moments(p,b,0)[0],c.I(1))

    def test_common_coordinate_scale_has_no_magnitude_cap(self):
        scale=10**120
        p,b=c.check_geometry([[[scale*x,scale*y] for x,y in self.square]])
        self.assertEqual(c.aperture_moments(p,b,1)[0],c.I(1))

    def test_json_integer_parser_has_no_4300_digit_cap(self):
        scale=10**5000
        shape=[[[scale*x,scale*y] for x,y in self.square]]
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'aperture.json'
            path.write_text(json.dumps({'version':1,'contours':shape}))
            p,b=c.load(path)
        self.assertEqual(p[0][0],(-scale,-scale))
        self.assertEqual(b,4*scale*scale)

    def test_operation_budget_is_distinct_from_invalid_geometry(self):
        with self.assertRaises(c.ResourceLimit):
            c.check_geometry([[[0,0],[1,1],[0,1],[1,0]]],work_limit=0)

    def test_byte_budget_reports_inconclusive_not_invalid(self):
        with tempfile.TemporaryDirectory() as tmp:
            path=Path(tmp)/'aperture.json'
            path.write_bytes(b' '*(c.MAX_BYTES+1))
            run=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(path)],
                               capture_output=True,text=True,timeout=20)
            result=json.loads(run.stdout)
            self.assertEqual(run.returncode,2)
            self.assertIsNone(result['valid'])
            self.assertEqual(result['status'],'resource_limit')


class IntegralAndBandTests(unittest.TestCase):
    def test_first_two_phase_moments(self):
        # Explicit expansion independently checks receiver angular averaging.
        p,b=c.load(ROOT/'examples/square')
        radial=c.aperture_moments(p,b,2)
        coeff=c.centered_phase_moments(radial,n=2)
        mean=c.I(Q(1,6)+c.EPS*c.EPS/4)
        second=c.I(Q(7,180)+Q(3,4)*c.EPS*c.EPS*Q(1,6)+c.EPS**4/12)
        self.assertTrue((coeff[1]-(mean-c.I(c.CENTER))).a<=0)
        self.assertTrue((coeff[1]-(mean-c.I(c.CENTER))).b>=0)
        residual=2*coeff[2]-(second-2*c.I(c.CENTER)*mean+c.I(c.CENTER)**2)
        self.assertTrue(residual.a<=0<=residual.b)

    def test_pi_is_enclosed(self):
        mp.dps=300
        self.assertLess(mp.mpf(str(c._pi_lo.numerator))/c._pi_lo.denominator,mp.pi)
        self.assertGreater(mp.mpf(str(c._pi_hi.numerator))/c._pi_hi.denominator,mp.pi)

    def test_receiver_reference_matches_analytic_sinc(self):
        mp.dps=70
        z=c.I(50)
        got=c.reference_denominator(z)
        d=mp.mpf(50)/(144*4)
        expected=(2*mp.sin(d/2)/d)**2
        lo,hi=c.outward(got)
        self.assertLessEqual(lo,float(expected))
        self.assertGreaterEqual(hi,float(expected))

    def test_disk_field_matches_independent_cylindrical_quadrature(self):
        # A circular opening has analytic radial moments. Independent polar
        # integration uses a Bessel kernel and no phase-moment expansion.
        mp.dps=55
        radial=[1/((m+1)*c.PI**m) for m in range(c.ORDER+1)]
        coeff=c.centered_phase_moments(radial)
        zi=c.I(15)
        re,im,_,_=c.poly_value_and_derivative(coeff,zi)
        eps=mp.mpf(1)/12
        z=mp.mpf(15)
        def inner(t):
            return mp.exp(1j*z*t)*mp.quadgl(
                lambda s:mp.exp(1j*z*eps**2*s/2)*mp.besselj(0,z*eps*mp.sqrt(t*s)),[0,1])
        direct=mp.pi*mp.quadgl(inner,[0,1/mp.pi])*mp.exp(-1j*z*mp.mpf(c.CENTER.numerator)/c.CENTER.denominator)
        self.assertLess(abs(mp.mpf(re.mid)-direct.real),mp.mpf('1e-35'))
        self.assertLess(abs(mp.mpf(im.mid)-direct.imag),mp.mpf('1e-35'))

    def test_continuous_band_certificate_and_reference_comparison(self):
        result=c.check(ROOT/'examples/square')
        lo,hi=result['worst_band_receive_power_gain']
        self.assertTrue(result['valid'])
        self.assertTrue(result['continuous_band_certified'])
        self.assertLess(lo,hi)
        self.assertLess(hi-lo,0.01)
        self.assertGreater(lo,0.65)
        self.assertLess(hi,0.68)
        self.assertEqual(result['comparison'],'worse')
        self.assertGreater(result['concentric_reference_gain'][0],4.7)


if __name__=='__main__':
    unittest.main()
