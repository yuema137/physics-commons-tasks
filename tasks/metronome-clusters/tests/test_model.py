import math
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verifier.model import *
from tools.simulate import integrate


class ModelTest(unittest.TestCase):
    def test_original_mass_equations(self):
        p=Parameters(3);y=[.03,-.02,.1,.7,-.12,-.6,.04,.4];q=[2,0,1]
        f=rhs(y,q,p);a=f[1];m=p.pendulum_mass;ell=p.length
        for i in range(p.n):
            angle,w=y[2+2*i:4+2*i];alpha=f[3+2*i]
            torque=p.torque if q[i]==PUSH_POS else -p.torque if q[i]==PUSH_NEG else 0
            residual=m*ell**2*alpha+p.pendulum_damping*w+m*ell*a*math.cos(angle)+m*p.g*ell*math.sin(angle)-torque
            self.assertAlmostEqual(residual,0,places=13)
        residual=(p.base_mass+p.n*m)*a+p.base_damping*y[1]+p.base_stiffness*y[0]
        residual+=sum(m*ell*(f[3+2*i]*math.cos(y[2+2*i])-y[3+2*i]**2*math.sin(y[2+2*i])) for i in range(p.n))
        self.assertAlmostEqual(residual,0,places=13)

    def test_energy_identity(self):
        p=Parameters(3);y=[.03,-.02,.1,.7,-.12,-.6,.04,.4];q=[2,0,1];f=rhs(y,q,p)
        h=1e-6
        numerical=(energy([v+h*w for v,w in zip(y,f)],p)-energy([v-h*w for v,w in zip(y,f)],p))/(2*h)
        self.assertAlmostEqual(numerical,energy_rate(y,q,p),places=9)

    def test_controller_has_memory(self):
        p=Parameters(1);y=[0,0,.04,-.1]
        # Same angle and negative velocity, but the armed pallet differs.
        self.assertNotEqual(rhs(y,[PUSH_POS],p),rhs(y,[WAIT_NEG],p))

    def test_saltation_not_identity(self):
        p=Parameters(1);y=[0,0,p.gamma,.2]
        matrix=saltation(y,[PUSH_POS],[WAIT_NEG],0,p)
        self.assertNotEqual(matrix[3][2],0)
        with self.assertRaises(ValueError):saltation([0,0,p.gamma,0],[1],[2],0,p)

    def test_push_return_retains_stage(self):
        self.assertIn((0,0.,-1,WAIT_POS),events([PUSH_POS],Parameters(1)))

    def test_initial_boundary_uses_reset_mode(self):
        p=Parameters(1)
        self.assertFalse(right_mode_consistent(0,1,WAIT_POS,p))
        self.assertTrue(right_mode_consistent(0,1,PUSH_POS,p))
        self.assertFalse(right_mode_consistent(p.gamma,1,PUSH_POS,p))
        self.assertTrue(right_mode_consistent(p.gamma,1,WAIT_NEG,p))
        self.assertFalse(right_mode_consistent(0,0,PUSH_POS,p))

    def test_known_in_phase_invariant(self):
        p=Parameters(3);z=integrate([0,0,.04,1.8,.04,1.8,.04,1.8],[1,1,1],p,2.,.002)
        self.assertEqual(z['state'][2:4],z['state'][4:6])
        self.assertEqual(z['state'][2:4],z['state'][6:8])
        self.assertFalse(z['certified'])
        self.assertGreater(len(z['events']),8)


if __name__=='__main__':unittest.main()
