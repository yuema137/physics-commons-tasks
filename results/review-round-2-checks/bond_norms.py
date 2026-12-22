"""Exact Pauli 1-norms of the connected inclusion-exclusion terms D_m for a path of m Heisenberg bonds,
F_B = exp(-beta H_B) / c^{|B|}, D_U = sum_{B subset U} (-1)^{|U|-|B|} F_B, and the positivity of the weights."""
import numpy as np, itertools, sys
from scipy.linalg import expm
def paulinorm_simple(Mx):
    n = int(np.log2(Mx.shape[0]))
    P = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    tot = 0.0
    for idx in itertools.product(range(4), repeat=n):
        Q = np.array([[1.0]])
        for i in idx: Q = np.kron(Q, P[i])
        tot += abs(np.trace(Q.conj().T @ Mx)) / 2**n
    return tot
def fwht_pauli_norm(Mx):
    """Pauli 1-norm via the tensor trick: for each qubit transform the (row, col) index pair to the Pauli index."""
    n = int(np.log2(Mx.shape[0])); T = Mx.reshape([2] * n + [2] * n)
    # interleave to (r0, c0, r1, c1, ...)
    T = np.transpose(T, [i // 2 + (n if i % 2 else 0) for i in range(2 * n)])
    U = np.array([[1, 0, 0, 1], [0, 1, 1, 0], [0, 1j, -1j, 0], [1, 0, 0, -1]]) / 2   # maps (rc) -> coefficient of I,X,Y,Z
    T = T.reshape([4] * n)
    for q in range(n):
        T = np.moveaxis(np.tensordot(U, T, axes=([1], [q])), 0, q)
    return float(np.abs(T).sum())
def bond(n, i):
    sx = np.array([[0, .5], [.5, 0]]); sy = np.array([[0, -.5j], [.5j, 0]]); sz = np.array([[.5, 0], [0, -.5]])
    H = 0
    for o in (sx, sy, sz):
        m = np.array([[1.0]])
        for k in range(n): m = np.kron(m, o if k in (i, i + 1) else np.eye(2))
        H = H + m
    return H
def Dnorm(m, beta, c):
    n = m + 1; hs = [bond(n, i) for i in range(m)]; D = 0
    for k in range(m + 1):
        for B in itertools.combinations(range(m), k):
            F = expm(-beta * sum(hs[i] for i in B)) / c**k if k else np.eye(2**n)
            D = D + (-1) ** (m - k) * F
    return fwht_pauli_norm(D)
if __name__ == "__main__":
    beta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.25
    A = (3 * np.exp(-beta / 4) + np.exp(3 * beta / 4)) / 4
    t = np.exp(3 * beta / 4) - 1
    # self-test of the fast transform
    M0 = expm(-beta * bond(3, 0) - 0.3 * bond(3, 1)); print('transform self-test:', fwht_pauli_norm(M0), paulinorm_simple(M0))
    print(f'beta = {beta}, A = {A:.6f}, t = {t:.6f}')
    for c, lab in ((A, 'c = A'), (1.0, 'c = 1')):
        r = [Dnorm(m, beta, c) for m in range(1, 8)]
        print(lab, 'Pauli 1-norms of D_m, m = 1..7:', np.round(r, 6).tolist())
        print('   compare t^m:', np.round([t**m for m in range(1, 8)], 6).tolist(), ' reviewer formula m>=3:', np.round([0.207**m / 3 + 2 * 0.065**m for m in range(3, 8)], 6).tolist())
