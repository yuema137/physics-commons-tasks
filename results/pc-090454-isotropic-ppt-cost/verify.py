"""Rigorous check of a dual certificate for E_C,PPT(iota_2(F)) >= r.   usage: verify.py cert.json
nu has an even, continuous, piecewise linear density: values v_k >= 0 at |x| = k/20, zero from the last knot X on.
Bounded in ball arithmetic (python-flint):
  S >= sup_x (K*nu)(x),  K(t) = 1/2 ln(1+4/t^2);     J <= int (g_r)_+ dnu,  g_r(x) = 1/2 ln(1+3/(1+x^2)) - r ln 2;
and tested: J/S > 1-F.  Then nu/S satisfies the hypotheses of the Theorem in proof.md.
Only the stored integers are used; no optimiser is run."""
import json, sys
from fractions import Fraction as Fr
from flint import arb, ctx
ctx.prec = 100
d = json.load(open(sys.argv[1])); F, r = Fr(d['F']), Fr(d['r']); den = d['value_denominator']
v = d['values_at_knots_from_0']; w = Fr(d['knot_spacing'])
assert all(isinstance(a, int) and a >= 0 for a in v) and v[-1] == 0 and den > 0 and w == Fr(1, 20)
n = len(v)-1; X = n*w; L = 1
def ball(f): f = Fr(f); return arb(f.numerator)/arb(f.denominator)
val = [Fr(v[abs(k)], den) for k in range(-n, n+1)]                 # at knots e_k = k w
slope = [Fr(0)] + [(b-a)/w for a, b in zip(val, val[1:])] + [Fr(0)]
kink = [b-a for a, b in zip(slope, slope[1:])]                     # nu'' = sum kink_k delta_{e_k}
assert sum(kink) == 0 and sum(a*k for a, k in zip(kink, range(-n, n+1))) == 0
# K*nu(x) = sum_k kink_k B(x-e_k), B'' = K, B even.  |(K*nu)'| = |K*nu'| <= max|slope| * int K = 2 pi max|slope|.
M = 3000; h = w/M                                                     # lattice; every x is within h/2 of a lattice point
def B(j):
    t = ball(j*h); s = t*t
    return (s*(1+4/s).log()/4 if j else arb(0)) + 2*t*(t/2).atan() - (s+4).log()
tab = [B(j) for j in range(2*n*M+L*M*20+1)]
kb = [(k, ball(a)) for k, a in zip(range(-n, n+1), kink) if a]
sup = arb(0)
for j in range(n*M+L*M*20+1):                                       # x = j h, 0 <= x <= X+L (nu is even)
    s = arb(0)
    for k, a in kb: s += a*tab[abs(j-k*M)]
    if not s < sup: sup = sup.max(s)
S = sup + 2*arb.pi()*ball(max(abs(a) for a in slope))*ball(h)/2
mass = w*sum(val)
tail = ball(mass)*(1+arb(4)/(L*L)).log()/2                          # |x| >= X+L, K decreasing in |t|
S = S.max(tail)
J = arb(0); rl = ball(r)*arb(2).log(); m = 200; dx = w/m            # g_r decreases in |x|: use the far endpoint
for k in range(n):
    a, b = Fr(v[k], den), Fr(v[k+1], den)
    for i in range(m):
        far = ball(k*w+(i+1)*dx); g = (1+3/(1+far*far)).log()/2 - rl
        if g > 0: J += 2*g*ball(dx*(a+(b-a)*Fr(2*i+1, 2*m)))        # exact integral of nu on the subinterval
q = 1-F; ok = bool(J > ball(q)*S)
print(f"F={F} r={r}={float(r)}: sup K*nu <= {float(S.upper()):.6f}, objective/sup >= {float((J/S).lower()):.6f}, "
      f"needed > {float(q)}:", "CERTIFIED" if ok else "FAILED")
sys.exit(0 if ok else 1)
