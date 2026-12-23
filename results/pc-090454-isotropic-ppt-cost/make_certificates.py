"""Proposes the dual measures (floating-point LP). Not part of the proof: verify.py checks the stored output.
usage: make_certificates.py F r X out.json      (even, continuous, piecewise linear density, knots 0.05 apart)"""
import json, sys
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
F, r, X, out = Fr(sys.argv[1]), Fr(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
h = 0.05; n = round(X/h)
def B(t):                                  # B'' = K
    t = np.abs(t); z = np.where(t == 0, 1, t)
    return 0.25*t*t*np.log1p(4/z**2) + 2*t*np.arctan(t/2) - np.log(t*t+4)
hat = lambda x: (B(x-h) - 2*B(x) + B(x+h))/h          # K * (hat of height 1, half-width h)
c = np.arange(n)*h                                    # knots 0..X-h; density vanishes at X
x = np.arange(0, 4*n+40)*h/4
M = hat(x[:, None]-c[None]) + np.where(c > 0, hat(x[:, None]+c[None]), 0)
y = np.linspace(-h, h, 201); wt = (1-np.abs(y)/h)*(y[1]-y[0])
g = lambda s: np.maximum(0.5*np.log1p(3/(1+s*s)) - float(r)*np.log(2), 0)
obj = np.array([(1 if k == 0 else 2)*np.sum(wt*g(k*h+y)) for k in range(n)])
s = linprog(-obj, A_ub=M, b_ub=np.ones(len(x)), bounds=(0, None), method='highs'); assert s.status == 0
json.dump(dict(F=str(F), r=str(r), knot_spacing="1/20", value_denominator=10**6,
               values_at_knots_from_0=[round(v*10**6) for v in s.x]+[0]), open(out, 'w'))
