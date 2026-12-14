"""Independent finite-arithmetic controls for the new cell-bracket route."""
import math
import random
import sys
import unittest
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path[:0]=[str(ROOT/"verifier"),str(ROOT/"tools")]
from exact import Budget,C,Invalid,Unresolved
from cr_bounds import (cr_pencil,verify_inertia,float_bounds,interpolation_bound)
from geometry import Mesh
from elasticity import gram
from numerical import grid_mesh,Assembler
from screen_cr_bracket import sparse_forms
from check import verify


class InertiaTests(unittest.TestCase):
    def test_rational_to_binary_enclosures(self):
        rng=random.Random(811)
        for _ in range(100):
            value=F(rng.randrange(-10**30,10**30),rng.randrange(1,10**30))
            lo,hi=float_bounds(value)
            self.assertLessEqual(F.from_float(lo),value)
            self.assertGreaterEqual(F.from_float(hi),value)

    def test_known_inertia_congruences(self):
        rng=random.Random(340)
        native=(ROOT/"verifier"/"inertia_native").is_file()
        for trial in range(24):
            n=1+trial%9
            l=[[F(1) if i==j else (F(rng.randrange(-2,3),20) if i>j else F(0))
                for j in range(n)] for i in range(n)]
            d=[F((i+2)*(-1 if (i+trial)%3==0 else 1)) for i in range(n)]
            entries={(i,j):sum((l[i][k]*d[k]*l[j][k] for k in range(n)),F(0))
                     for i in range(n) for j in range(i,n)}
            order=list(range(n));rng.shuffle(order)
            expected=sum(v<0 for v in d)
            for backend in (["exact","native","backward"] if native else ["exact"]):
                result=verify_inertia(n,entries,order,n,Budget(),backend)
                self.assertEqual(result["negative"],expected)
                if expected:
                    with self.assertRaises(Invalid):
                        verify_inertia(n,entries,order,expected-1,Budget(),backend)

    def test_uncertainty_is_inconclusive(self):
        entries={(0,0):F(1,10**400)}
        self.assertEqual(verify_inertia(1,entries,None,0,Budget(),"exact")["negative"],0)
        if (ROOT/"verifier"/"inertia_native").is_file():
            with self.assertRaises(Unresolved):
                verify_inertia(1,entries,None,0,Budget(),"native")

    def test_order_and_budget(self):
        matrix={(0,0):F(2),(0,1):F(1),(1,1):F(2)}
        with self.assertRaises(Invalid):verify_inertia(2,matrix,[0,0],0,Budget(),"exact")
        with self.assertRaises(Unresolved):verify_inertia(2,matrix,None,0,Budget(work=0),"exact")

    def test_backward_shift_and_error_margin(self):
        if not (ROOT/"verifier"/"inertia_native").is_file():self.skipTest("optional accelerator not built")
        matrix={(0,0):F(2)}
        with self.assertRaises(Unresolved):
            verify_inertia(1,matrix,None,0,Budget(),"backward",F(1,10**30))
        with self.assertRaises(Invalid):
            verify_inertia(1,{},None,0,Budget(),"backward",F(1,100))
        result=verify_inertia(1,matrix,None,0,Budget(),"backward",F(1,100))
        self.assertEqual(result["negative"],0)
        self.assertEqual(result["count_kind"],"upper-bound")


class FormTests(unittest.TestCase):
    def test_cr_assembly_and_inertia_against_independent_form(self):
        import numpy as np
        data=grid_mesh((1,1,1),homogeneous=True)
        for i,tet in enumerate(data["tetrahedra"]):tet[-1]=i%2
        mesh=Mesh(data,Budget())
        n,entries=cr_pencil(mesh,F(1,2),F(7,10),Budget())
        a,m=sparse_forms(mesh,"cr",.5)
        dense=np.zeros((n,n))
        for (i,j),v in entries.items():dense[i,j]=dense[j,i]=float(v)
        np.testing.assert_allclose(dense,(a-.7*m).toarray(),rtol=1e-12,atol=1e-12)
        expected=int(np.sum(np.linalg.eigvalsh(dense)<0))
        result=verify_inertia(n,entries,None,n,Budget(120),"exact")
        self.assertEqual(result["negative"],expected)
        if (ROOT/"verifier"/"inertia_native").is_file():
            from scipy.sparse.linalg import splu
            lu=splu(a-.7*m,permc_spec="MMD_AT_PLUS_A",diag_pivot_thresh=0,options={"SymmetricMode":True})
            order=np.argsort(lu.perm_c).tolist()
            self.assertEqual(verify_inertia(n,entries,order,n,Budget(),"native")["negative"],expected)

    def test_real_zero_gram_optimization(self):
        import numpy as np
        mesh=Mesh(grid_mesh((2,2,2),homogeneous=True),Budget())
        assembler=Assembler(mesh)
        x=np.array([[((i+2*j)%7-3)/10 for j in range(2)] for i in range(3*assembler.nodes)])
        fields=[mesh.field(assembler.nodal_field(x[:,i],3,digits=1),3) for i in range(2)]
        aa,mm,_=gram(mesh,[F(0)]*3,F(1),fields,None,None,Budget())
        an,mn=assembler.assemble([0,0,0])
        np.testing.assert_allclose([[float(z.re) for z in row] for row in aa],x.T@an@x,atol=1e-12)
        np.testing.assert_allclose([[float(z.re) for z in row] for row in mm],x.T@mn@x,atol=1e-12)

    def test_trace_and_coercivity_requirements(self):
        data=grid_mesh((1,1,1),homogeneous=True)
        mesh=Mesh(data,Budget())
        with self.assertRaises(Invalid):interpolation_bound(mesh,F(0))
        with self.assertRaises(Invalid):interpolation_bound(mesh,F(2))
        cert={"method":"cell-bracket","band_count":1,"omega_lower":1,"omega_upper":2,
              "dirichlet_fields":[[[1,0,0] for _ in mesh.vertices]],"free_cr":{"shear":1}}
        with self.assertRaisesRegex(Invalid,"vanish"):
            verify(data,cert,Budget())


if __name__=="__main__":unittest.main(verbosity=2)
