"""Brute-force Fock-space operators (Jordan-Wigner) for small systems; used only for tests."""
import numpy as np
import scipy.sparse as sp

def jw_ops(nmodes):
    """list of sparse annihilation operators a_p on 2^nmodes Fock space"""
    I = sp.identity(2, format='csr'); Z = sp.csr_matrix([[1, 0], [0, -1]]); A = sp.csr_matrix([[0, 1], [0, 0]])
    ops = []
    for p in range(nmodes):
        m = sp.identity(1, format='csr')
        for q in range(nmodes):
            m = sp.kron(m, Z if q < p else (A if q == p else I), format='csr')
        ops.append(m)
    return ops

def sector_indices(n, nup, ndn):
    """Fock basis states with given particle numbers; mode p <-> bit (nmodes-1-p) of the state index"""
    nm = 2 * n
    out = []
    for s in range(2 ** nm):
        occ = [(s >> (nm - 1 - p)) & 1 for p in range(nm)]
        if sum(occ[:n]) == nup and sum(occ[n:]) == ndn:
            out.append(s)
    return np.array(out)

def hubbard(d, U, a):
    n = 2 ** d
    H = sp.csr_matrix(a[0].shape)
    for s in range(2):
        for x in range(n):
            for i in range(d):
                y = x ^ (1 << i)
                if x < y:
                    t = a[s * n + x].T @ a[s * n + y]
                    H = H - t - t.T
    for x in range(n):
        H = H + U * (a[x].T @ a[x] @ a[n + x].T @ a[n + x])
    return H

def rdms(rho, a, sec, r):
    """G4, D1 of a density matrix rho given on the sector (dense, len(sec) x len(sec))"""
    # apply operators restricted: columns sec
    acol = [op[:, sec] for op in a]                 # a_p restricted to sector domain
    D1 = np.zeros((r, r))
    for p in range(r):
        for q in range(r):
            D1[p, q] = np.sum((acol[p].T @ acol[q]).toarray() * rho.T)
    # pair annihilators a_r a_s on sector
    pair = {}
    for x in range(r):
        for y in range(r):
            if x != y:
                pair[(x, y)] = (a[x] @ a[y])[:, sec]
    G4 = np.zeros((r, r, r, r))
    for (q, p), Apq in pair.items():        # a+_p a+_q = (a_q a_p)^+
        for (rr, s), Ars in pair.items():
            v = Apq.T @ Ars
            if v.nnz:
                G4[p, q, rr, s] = np.sum(v.toarray() * rho.T)
    return G4, D1
