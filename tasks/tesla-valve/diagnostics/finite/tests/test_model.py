from fractions import Fraction as F
from pathlib import Path
import sys
import unittest
import numpy as np

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from model import Model, element, mesh
from certify import integers, root_certificate, energy_certificate


class ModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.straight=Model(['........']*4)

    def test_straight_channel_is_exact_poiseuille(self):
        m=self.straight
        x=[F(0)]*m.n
        for i,(_,y) in enumerate(m.velocity_nodes):
            y=F(y,8)
            x[2*i]=F(3,4)*y*(2-y)
        x[-1]=F(3,2)
        # A point exactly representable in the checker's dyadic center format.
        c,dx,res,jac,h,hc=integers(m,np.array([float(t) for t in x]),10,1)
        self.assertTrue(all(v==0 for v in res))

    def test_nonlinearity_does_no_spurious_work(self):
        m=self.straight
        rng=np.random.default_rng(12)
        x=[int(v) for v in rng.integers(-3,4,m.n)]
        work=sum(x[i]*c*x[j]*x[k] for i,j,k,c in m.quad)
        self.assertEqual(work,0)

    def test_centered_jacobian_matches_finite_difference(self):
        m=self.straight
        rng=np.random.default_rng(8)
        x=rng.normal(size=m.n)*.01;v=rng.normal(size=m.n)
        difference=(m.residual(x+1e-5*v,10,1)-m.residual(x-1e-5*v,10,1))/(2e-5)
        np.testing.assert_allclose(difference,m.jacobian(x,10)@v,rtol=3e-10,atol=3e-10)

    def test_straight_root_and_energy_certificates(self):
        m=self.straight;x=m.solve(10,1)
        c=root_certificate(m,x,10,1)
        e=energy_certificate(m,c)
        self.assertLess(c['contraction_bound'],1)
        self.assertGreater(e['minimum_pivot_lower'],0)
        self.assertLessEqual(abs(F(c['center'][-1],c['dx'])-F(3,2)),c['radius'])

    def test_closed_cross_section_rejected(self):
        with self.assertRaisesRegex(ValueError,'through-path'):
            mesh(['...#....']*4)

    def test_indefinite_energy_matrix_rejected(self):
        class Tiny:
            nv=2
            den=1
        cert={'jac':[{0:1},{1:-1}],'dx':1,'h':[0,0],
              'hc':[0,0],'radius':F(1,100)}
        with self.assertRaisesRegex(ValueError,'energy-stability'):
            energy_certificate(Tiny(),cert)

    def test_disconnected_fluid_rejected(self):
        with self.assertRaisesRegex(ValueError,'connected'):
            mesh(['........','..###...','..#.#...','..###...'])

    def test_wall_at_period_seam_rejected(self):
        with self.assertRaisesRegex(ValueError,'first and last'):
            mesh(['#.......']+['........']*3)

    def test_element_integrals_and_skew_symmetry(self):
        K,B,load,W=element((F(0),F(0),F(1,2),F(0),F(1,4),F(1,4)))
        self.assertEqual(sum(load),F(1,16))
        self.assertEqual(load[:3],[0,0,0])
        coeff={(a,b,c,d):v for a,b,c,d,v in W}
        for (a,b,c,d),v in coeff.items():self.assertEqual(v,-coeff.get((a,c,b,d),0))
        for row in K:self.assertEqual(sum(row),0)


if __name__=='__main__':unittest.main()
