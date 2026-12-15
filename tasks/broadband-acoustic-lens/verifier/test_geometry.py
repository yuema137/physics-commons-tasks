import unittest
from fractions import Fraction as Q
from geometry import geometry,Invalid,Limit,segment_hits_open_rectangle,Work

class GeometryTests(unittest.TestCase):
 def sq(self):return {'version':2,'kind':'contours','contours':[[['-1/2','-1/2'],['1/2','-1/2'],['1/2','1/2'],['-1/2','1/2']]]}
 def test_auto_square_exact(self):
  g=geometry(self.sq());self.assertEqual(g['eta'],0);self.assertTrue(g['symmetry_x'] and g['symmetry_y'])
 def test_hole_entirely_inside_cover_rejected(self):
  d=self.sq();d['contours'].append([['-1/8','-1/8'],['1/8','-1/8'],['1/8','1/8'],['-1/8','1/8']]);d['integration_cover']={'rectangles':[['-1/4','1/4','-1/4','1/4']]}
  with self.assertRaises(Invalid):geometry(d)
 def test_hole_auto_cover_safe(self):
  d=self.sq();d['contours'].append([['-1/8','-1/8'],['1/8','-1/8'],['1/8','1/8'],['-1/8','1/8']]);d['integration_cover']={'auto_depth':4}
  g=geometry(d);self.assertEqual(g['area'],Q(15,16));self.assertLessEqual(g['cover_area'],g['area']);self.assertGreater(g['cover_area'],0)
 def test_two_disconnected_components(self):
  d={'version':2,'kind':'contours','contours':[[['-13/20','-1/4'],['-3/20','-1/4'],['-3/20','1/4'],['-13/20','1/4']],[['3/20','-1/4'],['13/20','-1/4'],['13/20','1/4'],['3/20','1/4']]]}
  g=geometry(d);self.assertEqual(g['area'],Q(1,2));self.assertGreaterEqual(g['eta'],0);self.assertLess(g['eta'],Q(1,100))
 def test_rectangles_touch_are_allowed(self):
  d={'version':2,'kind':'rectangles','rectangles':[['-1/2',0,'-1/2','1/2'],[0,'1/2','-1/2','1/2']]}
  self.assertEqual(geometry(d)['area'],1)
 def test_overlapping_rectangles_rejected(self):
  d={'version':2,'kind':'rectangles','rectangles':[['-1/2','1/2','-1/2','1/2'],[0,'1/2','-1/2','1/2']]}
  with self.assertRaises(Invalid):geometry(d)
 def test_outside_support_after_area_normalization(self):
  d={'version':2,'kind':'rectangles','rectangles':[[10,11,0,1]]}
  with self.assertRaises(Invalid):geometry(d)
 def test_nonreflecting_cover_not_accelerated(self):
  d=self.sq();d['integration_cover']={'rectangles':[[0,'1/4',0,'1/4']]};g=geometry(d)
  self.assertFalse(g['symmetry_x']);self.assertFalse(g['symmetry_y']);self.assertEqual(g['eta'],Q(15,16))
 def test_cover_outside_rejected(self):
  d=self.sq();d['integration_cover']={'rectangles':[[0,1,0,1]]}
  with self.assertRaises(Invalid):geometry(d)
 def test_crossing_polygon_rejected(self):
  d={'version':2,'kind':'contours','contours':[[[0,0],[1,1],[0,1],[1,0]]]}
  with self.assertRaises(Invalid):geometry(d)
 def test_boundaries_touch_polygon_rejected(self):
  d=self.sq();d['contours'].append([[0,0],['1/2',0],[0,'1/4']])
  with self.assertRaises(Invalid):geometry(d)
 def test_operation_budget_inconclusive(self):
  with self.assertRaises(Limit):geometry(self.sq(),0)
 def test_segment_on_edge_is_not_interior(self):
  r=(Q(0),Q(1),Q(0),Q(1))
  self.assertFalse(segment_hits_open_rectangle((Q(0),Q(0)),(Q(1),Q(0)),r,Work()))
  self.assertTrue(segment_hits_open_rectangle((Q(1,4),Q(1,4)),(Q(3,4),Q(1,4)),r,Work()))

if __name__=='__main__':unittest.main()
