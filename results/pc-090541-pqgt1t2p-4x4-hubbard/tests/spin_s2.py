"""Diagnostic (not part of the certificates): the value of the total-spin functional at the primal certificate.

On the sector S_z = 0, so S^2 = S_- S_+ = N_dn - sum_{i,j} a+_{i dn} a+_{j up} a_{i up} a_{j dn}, and
    l(S^2) = N_dn - sum_{i,j} G4[i_dn, j_up, i_up, j_dn].
The value at the certificate is evaluated exactly (a rational number).  It is a property of this particular
feasible point (which was moved by 1e-8 towards the maximally mixed sector state, where l(S^2) = 4), not a certified
statement about the minimiser of the relaxation."""
import sys, json, os
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from v2rdm import Model
path = sys.argv[1] if len(sys.argv) > 1 else 'cert/primal_4x4.json'
cert = json.load(open(path))
model = Model(cert['d'], U=cert['U'], use_ph=False, verbose=False)
n, r = model.n, model.r
D = int(cert['den'])
Y = [0] * model.ncol
Y[0] = D
for i, (p, q, rr, s, num) in enumerate(cert['G4']):
    assert ((p * r + q) * r + rr) * r + s == model.G4rep[i]
    Y[1 + i] = int(num)
lab = model.G4lab
tot = 0
for i in range(n):
    for j in range(n):
        l = int(lab[n + i, j, i, n + j])
        if l:
            tot += (1 if l > 0 else -1) * Y[abs(l)]
s2 = Fraction(model.nel) - Fraction(tot, D)
print('l(S^2) at %s = %d / %d = %.6e' % (path, s2.numerator, s2.denominator, float(s2)))
# value at the maximally mixed sector state, same formula (sanity: S^2 averaged over the S_z = 0 sector)
ym = model.mixed_state_cols()
tm = sum((1 if int(lab[n + i, j, i, n + j]) > 0 else -1) * ym[abs(int(lab[n + i, j, i, n + j]))]
         for i in range(n) for j in range(n) if lab[n + i, j, i, n + j])
print('l(S^2) at the maximally mixed sector state =', Fraction(model.nel) - tm)
if os.path.exists('out/sol_d4_ph0.pkl') and cert['d'] == 4:
    import pickle, numpy as np
    z = pickle.load(open('out/sol_d4_ph0.pkl', 'rb'))['z']
    Nf, y0 = model.N_float()
    y = y0 + Nf @ z
    t = sum(np.sign(lab[n + i, j, i, n + j]) * y[abs(lab[n + i, j, i, n + j])] for i in range(n) for j in range(n))
    print('l(S^2) at the unshifted floating-point solver iterate (not certified) = %.3e' % (model.nel - t))
