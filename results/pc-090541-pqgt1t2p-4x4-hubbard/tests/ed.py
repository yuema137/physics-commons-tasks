"""Exact diagonalisation of the hypercube Hubbard model in the half-filled Sz=0 sector (tests only)."""
import sys, numpy as np, scipy.sparse.linalg as spl
sys.path.insert(0, 'tests')
from fock import *
d = int(sys.argv[1]); U = 4
n = 2 ** d
a = jw_ops(2 * n)
sec = sector_indices(n, n // 2, n // 2)
H = hubbard(d, U, a)[sec][:, sec]
if len(sec) < 500:
    w = np.linalg.eigvalsh(H.toarray())
else:
    w = np.sort(spl.eigsh(H, k=4, which='SA')[0])
print('d=%d sector dim %d  lowest eigenvalues' % (d, len(sec)), w[:4])
