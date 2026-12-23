"""8-site (16 spin orbitals) brute-force test of every block formula with a random pure sector state:
   M[a,b] = <X_a psi|X_b psi> (+ <X_a^+ psi|X_b^+ psi> for T1/T2) versus the Wick-engine formulas fed with the
   2-RDM of psi.  Also T2' (with L) and G with constant."""
import sys, numpy as np
sys.path.insert(0, '.'); sys.path.insert(0, 'tests')
from v2rdm import Model, Block, BLOCKS, EXTRA_BLOCKS
from fock import jw_ops, sector_indices
d = 3; n = 8; r = 16; nel = 4
a = jw_ops(r)
sec = sector_indices(n, nel, nel)
rng = np.random.default_rng(1)
psi = np.zeros(2 ** r); psi[sec] = rng.normal(size=len(sec)); psi /= np.linalg.norm(psi)
ad = [x.T.tocsr() for x in a]
def apply(pat, tup, v):
    for (k, s), x in reversed(list(zip(pat, tup))):
        v = (ad if k == 'c' else a)[s * n + x] @ v
    return v
def apply_dag(pat, tup, v):
    for (k, s), x in zip(pat, tup):
        v = (a if k == 'c' else ad)[s * n + x] @ v
    return v
# RDMs
pairs = np.zeros((r, r, 2 ** r))
for p in range(r):
    ap = a[p] @ psi
    for q in range(r):
        if p != q:
            pairs[q, p] = a[q] @ ap            # a_q a_p psi
P2 = pairs.reshape(r * r, -1)
Gram = (P2 @ P2.T).reshape(r, r, r, r)          # <a_q a_p psi | a_r a_s psi> indexed [q,p,r,s]
G4 = Gram.transpose(1, 0, 2, 3)                 # l(a+_p a+_q a_r a_s) = <a_q a_p psi|a_r a_s psi>
A1 = np.array([x @ psi for x in a]); D1 = A1 @ A1.T
mod = Model(d, use_ph=False, verbose=False)
worst = 0
for name in list(BLOCKS) + list(EXTRA_BLOCKS):
    blk = Block(mod, name)
    M = blk.rows_value(np.arange(blk.nb), G4, D1)
    X = np.array([apply(blk.types[ti], tup, psi) if len(tup) else psi for ti, tup in blk.basis])
    Md = X @ X.T
    if blk.kind in ('double', 'prime'):
        Xd = np.array([apply_dag(blk.types[ti], tup, psi) for ti, tup in blk.basis])
        if blk.kind == 'prime':
            Xd[[len(tup) != 3 for ti, tup in blk.basis]] = 0
        Md = Md + Xd @ Xd.T
    err = np.abs(M - Md).max(); worst = max(worst, err)
    print('%-6s dim %4d  max|formula - direct| = %.2e' % (name, blk.nb, err), flush=True)
assert worst < 1e-10
print('ALL OK')
