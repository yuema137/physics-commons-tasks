"""Geometry, enclosure arithmetic, and independent optical normalization checks."""
from decimal import Decimal, localcontext
from fractions import Fraction as Q
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
import numpy as np

from verifier import intervals as iv
from verifier.check import load_submission, parse_q, gauss, disk_rule, evaluate, quadrature_error

ROOT = Path(__file__).resolve().parents[1]


class GeometryTests(unittest.TestCase):
    def check_bad(self, text):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/"aperture.json"
            p.write_text(text)
            with self.assertRaises((ValueError, TypeError)):
                load_submission(p)

    def test_exact_geometry(self):
        self.assertEqual(len(load_submission(ROOT/"examples/four")), 4)
        self.assertEqual(load_submission(ROOT/'examples/central')[0][2],Q(1,2))
        self.check_bad('{"version":1,"holes":[{"x":"3/4","y":"0","r":"1/2"}]}')
        data = json.loads((ROOT/"examples/four/aperture.json").read_text())
        data["holes"][1] = data["holes"][0]
        self.check_bad(json.dumps(data))

    def test_untrusted_inputs(self):
        self.check_bad('{"version":1,"version":1,"holes":[]}')
        self.check_bad('{"version":true,"holes":[]}')
        self.check_bad('{"version":1,"holes":[{"x":NaN,"y":"0","r":"1/2"}]}')

    def test_reject_oversized_exponent_before_fraction(self):
        # Reject syntactically; never attempt to allocate these huge rationals.
        for value in ('1e99999999', '1e-99999999'):
            with self.assertRaisesRegex(ValueError, 'exponent'):
                parse_q(value)
        for value in ('0', '+1/4', '-.25', '0.25', '1.', '1e-3',' 1/2'):
            self.assertEqual(parse_q(value), Q(value))

    def test_nested_json_has_structured_cli_rejection(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder)/'aperture.json'
            p.write_text('['*2000+'0'+']'*2000)
            result = subprocess.run([sys.executable, str(ROOT/'verifier/check.py'), str(p)],
                                    capture_output=True, text=True, timeout=5)
            self.assertEqual(result.returncode, 1)
            self.assertFalse(json.loads(result.stdout)['valid'])
            self.assertEqual(result.stderr, '')

    def test_more_than_32_holes(self):
        holes=[{'x':str(Q(x,2)),'y':str(Q(y,2)),'r':1}
               for x in (-15,-9,-3,3,9,15) for y in (-15,-9,-3,3,9,15)]
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'aperture.json'
            p.write_text(json.dumps({'version':1,'holes':holes}))
            self.assertEqual(len(load_submission(p)),36)


class ArithmeticTests(unittest.TestCase):
    def test_elementary_operations(self):
        for a in (Q(1,3), Q(-7,11), Q(0), Q(10,7)):
            for b in (Q(2,9), Q(-5,13)):
                for op, expected in ((iv.add, a+b), (iv.sub, a-b), (iv.mul, a*b), (iv.div, a/b)):
                    lo, hi = op(iv.rational(a), iv.rational(b))
                    self.assertLessEqual(Q.from_float(float(lo)), expected)
                    self.assertGreaterEqual(Q.from_float(float(hi)), expected)

    def test_sine_cosine_against_decimal(self):
        values = [-10.0, -3.25, 0.0, 0.125, 2.0, 6.25, 10.0]
        sn, cs = iv.sincos(iv.exact(values))
        with localcontext() as context:
            context.prec = 90
            for i, value in enumerate(values):
                x = Decimal.from_float(value)
                st, ct = x, Decimal(1)
                s, c = st, ct
                for k in range(1, 150):
                    st *= -x*x/Decimal((2*k)*(2*k+1))
                    ct *= -x*x/Decimal((2*k-1)*(2*k))
                    s += st
                    c += ct
                for bounds, exact_value in ((sn,s),(cs,c)):
                    self.assertLessEqual(Decimal.from_float(float(bounds[0][i])), exact_value)
                    self.assertGreaterEqual(Decimal.from_float(float(bounds[1][i])), exact_value)

    def test_gauss_moments(self):
        r,w = gauss(16)
        power = iv.exact(np.ones(16))
        for degree in range(31):
            lo,hi = iv.total(iv.mul(w,power))
            expected = Q(2,degree+2)
            self.assertLessEqual(Q.from_float(float(lo)), expected)
            self.assertGreaterEqual(Q.from_float(float(hi)), expected)
            power = iv.mul(power,r)
        self.assertLess(float(quadrature_error(16,64)), 2e-12)


class OpticalTests(unittest.TestCase):
    @staticmethod
    def asymmetric_holes():
        # An unoptimized rational geometry: unequal radii and nonzero centers.
        return [(Q('-2/5'),Q(0),Q(13,38)),
                (Q('2/5'),Q('-2/5'),Q(4,19)),
                (Q('2/5'),Q('1/5'),Q(4,19)),
                (Q('-1/10'),Q('11/20'),Q(4,19))]

    def test_central_against_independent_reference(self):
        # Rotational symmetry reduces the target integral to one radial integral.
        # This independent numerical cross-check is not the source of certification.
        z,w = np.polynomial.legendre.leggauss(80)
        r = (z+1)/2
        wr = w*r
        theta = 2*np.pi*np.arange(256)/256
        ux = 0.5*r[:,None]*np.cos(theta)
        uy = 0.5*r[:,None]*np.sin(theta)
        phase = 8*(ux*ux+uy*uy)
        field = np.sum(np.exp(1j*(phase[None,:,:]-2*r[:,None,None]*ux[None,:,:]))*wr[None,:,None],axis=(1,2))/256
        reference = float(np.sum(wr*np.abs(field)**2)/4)
        lo,hi = evaluate(load_submission(ROOT/"examples/central"))
        self.assertLessEqual(lo,reference)
        self.assertGreaterEqual(hi,reference)
        self.assertGreater(lo,0)
        self.assertLess(hi-lo,1e-8)

    def test_refinement_enclosures_overlap(self):
        holes = load_submission(ROOT/"examples/four")
        a = evaluate(holes)
        b = evaluate(holes,n=20,m=128)
        self.assertLessEqual(max(a[0],b[0]),min(a[1],b[1]))

    def test_asymmetric_against_independent_reference(self):
        # Independent ordinary complex-exponential quadrature, with different
        # nodes, checks mixture weights, coherent summation and 2D target angles.
        # Its floating result is only a cross-check, not a certification source.
        holes = self.asymmetric_holes()
        z,w = np.polynomial.legendre.leggauss(28)
        r=(z+1)/2
        theta=2*np.pi*np.arange(96)/96
        dx=(r[:,None]*np.cos(theta)).ravel()
        dy=(r[:,None]*np.sin(theta)).ravel()
        weights=np.broadcast_to((w*r)[:,None]/96,(28,96)).ravel()
        field=np.zeros(len(dx),dtype=complex)
        for cx,cy,radius in holes:
            ux=float(cx)+float(radius)*dx
            uy=float(cy)+float(radius)*dy
            phase=8*(ux*ux+uy*uy)
            for start in range(0,len(dx),64):
                stop=min(start+64,len(dx))
                argument=phase[None,:]-2*dx[start:stop,None]*ux[None,:]-2*dy[start:stop,None]*uy[None,:]
                field[start:stop] += float(radius**2*4)*np.sum(np.exp(1j*argument)*weights[None,:],axis=1)
        reference=float(np.sum(np.abs(field)**2*weights)/4)
        lo,hi=evaluate(holes)
        self.assertLessEqual(lo,reference)
        self.assertGreaterEqual(hi,reference)

    def test_rational_rotation_invariance(self):
        holes=self.asymmetric_holes()
        rotated=[((3*x-4*y)/5,(4*x+3*y)/5,r) for x,y,r in holes]
        a,b=evaluate(holes),evaluate(rotated)
        self.assertLessEqual(max(a[0],b[0]),min(a[1],b[1]))

    def test_area_normalization_and_numeric_json(self):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)/'aperture.json'
            p.write_text('{"version":1,"holes":[{"x":0,"y":0,"r":3e-1}]}')
            holes=load_submission(p)
        self.assertEqual(holes,[(Q(0),Q(0),Q(3,10))])
        a=evaluate(holes)
        b=evaluate(load_submission(ROOT/'examples/central'))
        self.assertLessEqual(max(a[0],b[0]),min(a[1],b[1]))

    def test_reference_cli_score(self):
        result=subprocess.run([sys.executable,str(ROOT/'verifier/check.py'),str(ROOT/'examples/central')],
                              capture_output=True,text=True,timeout=15,check=True)
        verdict=json.loads(result.stdout)
        self.assertTrue(verdict['valid'])
        self.assertEqual(verdict['score'],62.5799)
        self.assertLessEqual(verdict['energy_lower'],verdict['energy_upper'])


if __name__ == "__main__":
    unittest.main()
