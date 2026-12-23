"""Turn floating-point solver output into exact rational certificate files.

  cert/primal_<tag>.json : an exact rational 2-RDM (orbit representatives)  -> upper endpoint
  cert/dual_<tag>.json.gz: exact rational multiplier blocks                 -> lower endpoint

Nothing here is trusted: verify.py re-derives everything from the files alone.
usage: python make_certs.py <solution pickle> <tag> [theta] [delta]
"""
import sys, os, json, gzip, pickle, time
from fractions import Fraction
from math import lcm
import numpy as np
from v2rdm import Model, Block, BLOCKS, char_reps

os.makedirs('cert', exist_ok=True)
sol = pickle.load(open(sys.argv[1], 'rb'))
tag = sys.argv[2]
theta = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-8
delta = float(sys.argv[4]) if len(sys.argv) > 4 else 0.0
K = 60
d = sol['d']
assert not sol['use_ph']
model = Model(d, use_ph=False)
r = model.r

# ---- primal: mix slightly towards the maximally mixed sector state, round to dyadic rationals -------------------
ymix = model.mixed_state_cols()
zmix = [ymix[c] for c in model.free_cols]
z = sol['z']
znum = []
for i in range(model.m):
    v = (1 - theta) * z[i] + theta * float(zmix[i])
    znum.append(int(round(v * 2.0 ** K)))
y = model.cols_from_free([Fraction(v, 2 ** K) for v in znum])
D = 1
for v in y:
    D = lcm(D, v.denominator)
Y = [int(v * D) for v in y]
energy = sum(int(c) * v for c, v in zip(model.energy_row(), y))
print('primal: denominator bits %d, energy = %.15f' % (D.bit_length(), float(energy)))
cert = dict(d=d, U=model.U, den=str(D),
            G4=[[int(x) for x in np.unravel_index(flat, (r, r, r, r))] + [str(Y[1 + i])]
                for i, flat in enumerate(model.G4rep)],
            D1=[str(Y[1 + model.nG + w]) for w in range(model.nD)],
            note='G4[p,q,r,s] = l(a+_p a+_q a_r a_s) = num/den at one representative per symmetry orbit; '
                 'D1[w] = l(a+_p a_q) for same-spin sites at Hamming distance w. Spin orbital = spin*n + site.')
json.dump(cert, open('cert/primal_%s.json' % tag, 'w'))

# ---- dual: round multiplier blocks ---------------------------------------------------------------------------------
blocks = []
for (name, w, n), X in zip(sol['blocks'], sol['X']):
    X = (X + X.T) / 2 + delta * np.eye(n)
    Xi = [[int(round(X[i, j] * 2.0 ** K)) for j in range(i + 1)] for i in range(n)]
    blocks.append(dict(name=name, w=int(w), n=int(n), tri=[[str(v) for v in row] for row in Xi]))
with gzip.open('cert/dual_%s.json.gz' % tag, 'wt') as f:
    json.dump(dict(d=d, U=model.U, K=K, blocks=blocks,
                   note='block (name, w): symmetric matrix X = tri / 2^K (lower triangle), multiplier of the reduced '
                        'moment block B_w = M[reps_w,:] @ V_w of v2rdm.Block(name) for the character '
                        'chi_w(t) = (-1)^popcount(w & t).'), f)
print('written cert/primal_%s.json, cert/dual_%s.json.gz' % (tag, tag))
