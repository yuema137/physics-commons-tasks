"""Prints the position of every field in the 1,284-bit input word."""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from l1data import COLS

lo = 0
for i, (name, bits, signed) in enumerate(COLS):
    print("%3d  %-24s [%4d:%4d]  %s" % (i, name, lo + bits - 1, lo, "two's complement" if signed else "unsigned"))
    lo += bits
