"""Scientific controls: exact arithmetic, continuum forms, and false-gap rejection."""
import copy
import json
import math
import sys
import unittest
from pathlib import Path
from fractions import Fraction as F
ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT/"verifier"), str(ROOT/"tools")]
from exact import C, I, Budget, Invalid, Unresolved, inverse3, pi_bounds, positive_definite, exp_i
from geometry import Mesh
from elasticity import gram, comparison_count, transport_factor, MATERIALS
from check import lower_bound, point, verify
from numerical import grid_mesh, Assembler


def constant_fields(mesh):
    return [[[int(c == d) for c in range(3)] for _ in mesh.vertices] for d in range(3)]


def constant_point(mesh, k=None):
    # At Gamma, three independent translations and a certified first-positive cutoff.
    return {"k": k or [0, 0, 0],
            "upper": {"omega": "1/10", "fields": constant_fields(mesh)},
            "lower": {"omega": 1, "nodes": [
                {"t": 1, "cutoff": 1, "count": 3,
                 "anchor": {"kind": "comparison", "threshold": 1}, "fields": []}]}}


class ExactTests(unittest.TestCase):
    def test_complex_rank_is_not_real_rank(self):
        self.assertTrue(positive_definite([[2, I], [-I, 2]], Budget()))
        self.assertFalse(positive_definite([[1, I], [-I, 1]], Budget()))

    def test_pi(self):
        lo, hi = pi_bounds()
        self.assertLess(lo, F("3.14159265358979323846264338327950288419716939937510"))
        self.assertGreater(hi, F("3.14159265358979323846264338327950288419716939937511"))
        self.assertLess(hi-lo, F(1, 10**33))

    def test_inverse_sheared(self):
        a = [[F(v) for v in row] for row in [[1, 2, 3], [0, 1, 4], [5, 6, 0]]]
        b = inverse3(a)
        self.assertEqual([[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)]
                          for i in range(3)], [[1, 0, 0], [0, 1, 0], [0, 0, 1]])

    def test_interval_matrix_margin(self):
        self.assertTrue(positive_definite([[C(F(2), F(0), F(1))]], Budget()))
        self.assertFalse(positive_definite([[C(F(2), F(0), F(3))]], Budget()))
        self.assertEqual(exp_i(F(0), Budget()), C(F(1)))
        for x in (F(1, 2), F(-7, 3), F(12)):
            z = exp_i(x, Budget())
            self.assertLess(z.err, F(1, 10**24))
            self.assertAlmostEqual(float(z.re), math.cos(float(x)), places=13)
            self.assertAlmostEqual(float(z.im), math.sin(float(x)), places=13)


class GeometryTests(unittest.TestCase):
    def test_general_lattice_and_free_fraction(self):
        data = grid_mesh((3, 3, 3), lattice=[[2, 0, 0], ["1/3", 1, 0], [0, "1/5", 1]])
        mesh = Mesh(data, Budget())
        self.assertEqual(sum(mesh.fractions), 1)
        self.assertGreater(mesh.fractions[1], 0)

    def test_hole_and_duplicate_cells_rejected(self):
        original = grid_mesh((1, 1, 1), homogeneous=True)
        for data in (dict(original, tetrahedra=original["tetrahedra"][:-1]),
                     dict(original, tetrahedra=original["tetrahedra"]+original["tetrahedra"][:1])):
            with self.assertRaises(Invalid):
                Mesh(data, Budget())

    def test_seam_disagreement_rejected(self):
        mesh = Mesh(grid_mesh((1, 1, 1), homogeneous=True), Budget())
        field = [[0, 0, 0] for _ in mesh.vertices]
        field[-1][0] = 1
        with self.assertRaises(Invalid):
            mesh.field(field, 3)

    def test_equal_volume_overlap_and_hole_rejected(self):
        data = grid_mesh((1, 1, 1), homogeneous=True)
        # All six tetrahedra have equal volume: the total volume remains one.
        data["tetrahedra"][-1] = data["tetrahedra"][0][:]
        with self.assertRaisesRegex(Invalid, "faces"):
            Mesh(data, Budget())

    def test_nonmatching_periodic_triangulation_rejected(self):
        data = grid_mesh((1, 1, 1), homogeneous=True)
        # Valid five-tetrahedron cube partition, but opposite face diagonals differ.
        data["tetrahedra"] = [[0,3,5,6,0], [0,1,3,5,0], [0,2,3,6,0], [0,4,5,6,0], [3,5,6,7,0]]
        with self.assertRaisesRegex(Invalid, "boundary triangulations"):
            Mesh(data, Budget())


class SpectralTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = grid_mesh((1, 1, 1), homogeneous=True)
        cls.mesh = Mesh(cls.data, Budget())

    def test_gamma_translations_and_rigid_mode_count(self):
        k, u, l = point(self.mesh, constant_point(self.mesh), 3, Budget())
        self.assertEqual((k, u, l), ([0, 0, 0], F(1, 10), F(1)))
        self.assertEqual(comparison_count(self.mesh, [F(0)]*3, F(1), F(1), Budget()), 3)

    def test_omitting_a_rigid_mode_cannot_certify_lower_bound(self):
        data = constant_point(self.mesh)["lower"]
        data["nodes"][0]["count"] = 2
        data["nodes"][0]["fields"] = [{"u": constant_fields(self.mesh)[0],
                                        "stress": [[0]*6 for _ in self.mesh.vertices]}]
        data["nodes"][0]["gamma"] = 1
        data["nodes"][0]["cutoff"] = "1/2"
        data["omega"] = "1/2"
        with self.assertRaises(Invalid):
            lower_bound(self.mesh, [F(0)]*3, data, 2, Budget())

    def test_wrong_point_or_band_dimension_rejected(self):
        with self.assertRaises(Invalid):
            point(self.mesh, constant_point(self.mesh, [1, 0, 0]), 3, Budget())
        with self.assertRaises(Invalid):
            point(self.mesh, constant_point(self.mesh), 4, Budget())

    def test_gamma_gap_is_not_global_homogeneous_gap(self):
        submission = {"band_count": 3, "omega_lower": "1/5", "omega_upper": "4/5",
                      "points": [constant_point(self.mesh)], "cover": {"point": 0}}
        with self.assertRaisesRegex(Invalid, "cover margin"):
            verify(self.data, submission, Budget())

    def test_untrusted_homotopy_jump_rejected(self):
        data = {"omega": 1, "nodes": [
            {"t": 0, "cutoff": 1, "count": 3,
             "anchor": {"kind": "comparison", "threshold": 1}},
            {"t": 1, "cutoff": 1, "count": 3,
             "anchor": {"kind": "previous", "index": 0, "threshold": 1}}]}
        self.assertLess(transport_factor(F(0), F(1)), 1)
        with self.assertRaisesRegex(Invalid, "transported"):
            lower_bound(self.mesh, [F(0)]*3, data, 3, Budget())

    def test_resource_exhaustion(self):
        with self.assertRaises(Unresolved):
            Mesh(self.data, Budget(work=0))

    def test_nonzero_wave_vector_phase_fitted_point(self):
        data = constant_point(self.mesh, ["1/10", "1/5", "3/10"])
        data["basis"] = "phase-fitted"
        data["upper"]["omega"] = 1
        data["lower"]["omega"] = 2
        data["lower"]["nodes"][0]["cutoff"] = 4
        data["lower"]["nodes"][0]["anchor"]["threshold"] = 4
        _, upper, lower = point(self.mesh, data, 3, Budget())
        self.assertEqual((upper, lower), (1, 2))

    def test_exact_integrals_against_independent_quadrature(self):
        import numpy as np
        mesh = Mesh(grid_mesh((1, 1, 1), lattice=[[1, 0, 0], ["1/3", 1, 0], [0, 0, 1]]), Budget())
        fields = [mesh.field(v, 3) for v in constant_fields(mesh)]
        k = [F(1, 7), F(-2, 9), F(1, 5)]
        aa, mm, _ = gram(mesh, k, F(1), fields, None, None, Budget())
        an, mn = Assembler(mesh).assemble(k)
        np.testing.assert_allclose([[complex(float(z.re), float(z.im)) for z in row] for row in aa], an,
                                   rtol=1e-12, atol=1e-12)
        np.testing.assert_allclose([[float(z.re) for z in row] for row in mm], mn,
                                   rtol=1e-12, atol=1e-12)

    def test_all_continuum_grams_complex_two_material_fields(self):
        import numpy as np
        data = grid_mesh((2, 2, 2), lattice=[[2, 0, 0], ["1/3", 1, 0], [0, "1/5", 1]])
        for i, row in enumerate(data["tetrahedra"]):
            row[-1] = i % 2
        mesh = Mesh(data, Budget())
        k = [F(1, 7), F(-2, 9), F(1, 5)]
        t, gamma = F(3, 7), F(3)
        for basis in ("periodic-affine", "phase-fitted"):
            with self.subTest(basis=basis):
                assembler = Assembler(mesh, basis=basis)
                n = assembler.nodes
                u = np.array([[((r+2*c)%7-3)/10+1j*((2*r+c)%5-2)/10 for c in range(2)]
                              for r in range(n*3)])
                s = np.array([[((2*r+c)%9-4)/10+1j*((r+3*c)%7-3)/10 for c in range(2)]
                              for r in range(n*6)])
                us = [mesh.field(assembler.nodal_field(u[:, i], 3, digits=1), 3) for i in range(2)]
                ss = [mesh.field(assembler.nodal_field(s[:, i], 6, digits=1), 6) for i in range(2)]
                aa, mm, hh = gram(mesh, k, t, us, ss, gamma, Budget(120), basis)
                an, mn, hn, cross = assembler.assemble(k, t, gamma=float(gamma))
                expected_h = (s.conj().T@hn@s+s.conj().T@cross@u
                              +u.conj().T@cross.conj().T@s+u.conj().T@mn@u/float(gamma))
                for actual, expected in ((aa, u.conj().T@an@u), (mm, u.conj().T@mn@u), (hh, expected_h)):
                    mid = np.array([[complex(float(z.re), float(z.im)) for z in row] for row in actual])
                    np.testing.assert_allclose(mid, expected, rtol=2e-12, atol=2e-12)


if __name__ == "__main__":
    unittest.main(verbosity=2)
