from fractions import Fraction as F
import json
from pathlib import Path
import sys
import tempfile
import unittest
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'verifier'))
from geometry import normalize_polygon,triangulate,in_triangle,area2,load_design

class GeometryTests(unittest.TestCase):
    def test_concave_polygon_is_exactly_triangulated(self):
        p=normalize_polygon([[0,0],[2,0],[2,1],[1,1],[1,2],[0,2]]);t=triangulate(p)
        self.assertEqual(len(t),4)
        self.assertEqual(sum((area2(list(q)) for q in t),F(0)),6)
        for i in range(9):
            for j in range(9):
                x,y=F(i,4),F(j,4)
                self.assertEqual(any(in_triangle(q,(x,y)) for q in t),x<=1 or y<=1)

    def test_orientation_and_redundant_vertices(self):
        a=normalize_polygon([[0,0],[0,1],[1,1],[1,0]])
        b=normalize_polygon([[0,0],["1/2",0],[1,0],[1,1],[0,1],[0,0]])
        self.assertEqual(a,b)

    def test_wall_and_periodic_seam_contacts_allowed(self):
        self.assertEqual(len(triangulate(normalize_polygon([[0,0],[4,0],[2,1]]))),1)

    def test_self_intersection_rejected(self):
        with self.assertRaises(ValueError):normalize_polygon([[0,0],[2,1],[0,2],[2,0]])

    def test_reversing_edge_rejected(self):
        with self.assertRaises(ValueError):normalize_polygon([[0,0],[2,0],[1,0],[1,1],[0,1]])

    def test_thin_rational_feature_not_disallowed(self):
        e=F(1,2**1024);p=normalize_polygon([[0,0],[str(e),0],[str(e),1],[0,1]])
        self.assertEqual(sum((area2(list(t)) for t in triangulate(p)),F(0)),2*e)

    def test_large_legal_rational_obeys_file_budget(self):
        tiny='1/'+'1'+'0'*5000
        data={'schema':2,'obstacles':[[[0,0],[tiny,0],[0,1]]],'reynolds':'1/100','bounds':{'forward':['6','6'],'reverse':['6','6']}}
        with tempfile.TemporaryDirectory() as d:
            Path(d,'design.json').write_text(json.dumps(data));design=load_design(d)
        self.assertEqual(len(design['triangles']),1)
        self.assertGreater(area2(list(design['triangles'][0])),0)

    def test_free_reynolds_and_overlapping_obstacles(self):
        data={'schema':2,'obstacles':[[[0,0],[1,0],[0,1]],[[0,0],[2,0],[0,1]]],'reynolds':'1000','bounds':{'forward':['6','7'],'reverse':['8','9']}}
        with tempfile.TemporaryDirectory() as d:
            Path(d,'design.json').write_text(json.dumps(data));design=load_design(d)
        self.assertEqual(design['reynolds'],1000);self.assertEqual(len(design['triangles']),2)

    def test_pressure_budget_checked(self):
        data={'schema':2,'obstacles':[],'reynolds':'10','bounds':{'forward':['81','82'],'reverse':['90','91']}}
        with tempfile.TemporaryDirectory() as d:
            Path(d,'design.json').write_text(json.dumps(data))
            with self.assertRaisesRegex(ValueError,'exceeds 80'):load_design(d)

if __name__=='__main__':unittest.main()
