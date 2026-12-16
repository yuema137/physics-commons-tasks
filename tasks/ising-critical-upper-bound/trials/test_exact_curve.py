# Copyright 2026 Yue Ma. SPDX-License-Identifier: Apache-2.0
"""Revision 3: the frozen curve uses the EXACT K_Delta of JWB Eqs. (76),(84)
(K_Delta = 1.0236381531650381...), never the rounded K_Delta = 1.024 of Eq. (93)."""
import sys,unittest
from fractions import Fraction as Q
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'verifier'))
from ising_curve import curve_interval

# 30-digit decimal reference values (independent Decimal computations, see
# docs/curve-definition.md section "Numerical value of K_Delta").
FOUR_OVER_LN3=Q('3.640956906507349574456960662944')
LAVES_STAR=Q('5.007049690542644769695768829616')
ROUNDED_1024_Q6=Q('3.640723158')   # theta*(6) if K_Delta=1.024 were used (upper estimate)
ROUNDED_1024_Q12=Q('5.006790577')  # theta*(12) if K_Delta=1.024 were used (upper estimate)
ROUNDED_10233_Q6=Q('3.641175')     # theta*(6) if K_Delta=1.0233 were used (lower estimate)

class ExactCurve(unittest.TestCase):
 def test_q6_is_triangular_lattice(self):
  th=curve_interval(6)
  self.assertLess(abs(th.lo-FOUR_OVER_LN3),Q(1,10**29))
  self.assertLess(th.hi-th.lo,Q(1,10**30))
 def test_q12_is_laves_star(self):
  th=curve_interval(12)
  self.assertLess(abs(th.lo-LAVES_STAR),Q(1,10**29))
  self.assertLess(th.hi-th.lo,Q(1,10**30))
 def test_rounded_constants_are_not_used(self):
  self.assertGreater(curve_interval(6).lo,ROUNDED_1024_Q6)
  self.assertGreater(curve_interval(12).lo,ROUNDED_1024_Q12)
  self.assertLess(curve_interval(6).hi,ROUNDED_10233_Q6)
 def test_q7_q8_enclosures(self):
  t7=curve_interval(7,iterations=20000,bits=160)
  t8=curve_interval(8,iterations=20000,bits=160)
  self.assertTrue(Q('3.93225')<t7.lo and t7.hi<Q('3.93230'))
  self.assertTrue(Q('4.19074')<t8.lo and t8.hi<Q('4.19084'))

if __name__=='__main__':unittest.main()
