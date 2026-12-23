"""Exact-integer helpers shared by make_certs.py and verify.py.

No floating-point number enters any accept/reject decision here: floats are used only to *propose* a change of
basis W; the decision is an exact integer test on W^T A W.
"""
from fractions import Fraction
import numpy as np
import scipy.sparse as sp
from flint import fmpz_mat

LIMB = 24


def split_limbs(vals):
    """vals: list of python ints -> list of int64 arrays d_l with vals = sum_l d_l * 2^(LIMB*l) (sign carried)."""
    mags = [abs(int(v)) for v in vals]
    sgn = np.array([1 if v >= 0 else -1 for v in vals], dtype=np.int64)
    out = []
    mask = (1 << LIMB) - 1
    while any(mags):
        out.append(np.array([m & mask for m in mags], dtype=np.int64) * sgn)
        mags = [m >> LIMB for m in mags]
    return out or [np.zeros(len(vals), dtype=np.int64)]


def to_obj(a):
    """int64 ndarray -> object ndarray of python ints"""
    return np.array(a.tolist(), dtype=object).reshape(a.shape)


def reduced_exact(model, blk, chars, Y):
    """Y: python ints over columns (Y[0] = common denominator D, Y[c] = D*y[c]).
    Returns {w: (rows, object matrix = D * B_w(y))}, B_w = M[rows_w, :] @ V_w, computed exactly."""
    limbs = split_limbs(list(Y))
    reps = blk.reps
    pos = {a: i for i, a in enumerate(reps)}
    zero = np.zeros(model.ncol, dtype=np.int64)
    G4z, D1z = model.tensors_from_cols(zero)
    Mconst = blk.rows_value(reps, G4z, D1z)                  # constant part (coefficient of 1)
    Vs = {w: blk.V(w) for w in chars}
    acc = {w: None for w in chars}
    # int64 safety (a priori): every entry of M[rows, :] is a sum of at most tmax signed tensor entries / constants,
    # tensor entries are limb digits (< 2^LIMB), and B = M @ V adds at most vmax of them.
    tmax = max(sum(abs(c) for c, _, _, _ in t) for t in blk._terms.values())
    vmax = max([int(abs(V).sum(axis=0).max()) for rows, V in Vs.values() if len(rows)] or [1])
    assert (2 * tmax * (1 << LIMB) + tmax) * vmax < 2 ** 62, 'possible int64 overflow'
    # the constant column must not be fed through the tensors: it enters through Mconst only
    for l, dig in enumerate(limbs):
        d = dig.copy()
        assert int(np.abs(d).max()) < (1 << LIMB)
        d0 = int(d[0])
        d[0] = 0
        G4, D1 = model.tensors_from_cols(d)
        Mlin = blk.rows_value(reps, G4, D1) - Mconst + d0 * Mconst
        for w in chars:
            rows, V = Vs[w]
            if len(rows) == 0:
                continue
            sel = np.array([pos[a] for a in rows])
            B = np.asarray((V.T @ Mlin[sel].T).T)
            Bo = to_obj(B) * (1 << (LIMB * l))
            acc[w] = Bo if acc[w] is None else acc[w] + Bo
    return {w: (Vs[w][0], acc[w]) for w in chars if acc[w] is not None}


def is_symmetric(A):
    return bool(np.all(A == A.T))


def psd_certify(A):
    """A: symmetric object matrix of python ints.  Returns (ok, info).
    ok = True is a proof that A is positive definite:
      W integer matrix (rounded float eigenvectors), S = W^T A W computed exactly, and positive integers p_i with
      p_i S_ii > sum_{j != i} p_j |S_ij| for all i  (scaled strict diagonal dominance  =>  S > 0  =>  A > 0)."""
    n = A.shape[0]
    if n == 0:
        return True, dict(n=0, margin=float('inf'), min_eig_est=float('inf'))
    assert is_symmetric(A)
    scale = max(abs(int(x)) for x in A.reshape(-1)) or 1
    Af = np.array([[float(Fraction(int(x), scale)) for x in row] for row in A])
    lam, W = np.linalg.eigh(Af)
    Wi = [[int(W[i, j] * 2.0 ** 60) for j in range(n)] for i in range(n)]
    Wm = fmpz_mat(Wi)
    Am = fmpz_mat([[int(x) for x in row] for row in A])
    S = Wm.transpose() * Am * Wm
    S = [[int(S[i, j]) for j in range(n)] for i in range(n)]
    d = [S[i][i] for i in range(n)]
    if min(d) <= 0:
        return False, dict(n=n, reason='nonpositive diagonal', min_eig_est=float(lam[0]) * scale)
    dmax = max(d)
    # p_i ~ sqrt(dmax / d_i), as powers of two
    p = [1 << max(0, ((dmax // di).bit_length()) // 2) for di in d]
    worst = None
    for i in range(n):
        off = sum(p[j] * abs(S[i][j]) for j in range(n) if j != i)
        lhs = p[i] * d[i]
        if lhs <= off:
            return False, dict(n=n, reason='dominance fails at %d' % i, min_eig_est=float(lam[0]) * scale)
        r = Fraction(off, lhs)
        worst = r if worst is None or r > worst else worst
    return True, dict(n=n, margin=float(worst), min_eig_est=float(lam[0]) * scale,
                      max_eig_est=float(lam[-1]) * scale)


def lattice_generators(model):
    """spin-orbital permutations generating B_d x spin flip (for explicit invariance checks)"""
    n, d = model.n, model.d
    gens = []
    for i in range(d):
        sm = np.arange(n) ^ (1 << i)
        gens.append(np.concatenate([sm, sm + n]))
    for i in range(d - 1):
        sm = np.array([(b & ~((1 << i) | (1 << (i + 1)))) | (((b >> i) & 1) << (i + 1)) | (((b >> (i + 1)) & 1) << i)
                       for b in range(n)])
        gens.append(np.concatenate([sm, sm + n]))
    gens.append(np.concatenate([np.arange(n) + n, np.arange(n)]))
    return gens


def check_orbit_structure(model):
    """Independent check that model.G4lab parametrises EXACTLY the tensors G4 that are
       antisymmetric in (p,q) and in (r,s), satisfy G4[s,r,q,p] = G4[p,q,r,s], conserve (N_up, N_dn), and are
       invariant under the generators of B_d x spin flip.
    Method: connected components of the signed double cover of the generator graph (no use of the canonical-key
    code in v2rdm.Model._orbits).  An entry is forced to vanish iff (x,+) and (x,-) are connected; otherwise orbits
    are pairs of components.  Returns the number of orbits."""
    n, r = model.n, model.r
    N = r ** 4
    idx = np.arange(N)
    p, q, rr, s = np.unravel_index(idx, (r, r, r, r))
    enc = lambda a, b, c, e: ((a * r + b) * r + c) * r + e
    gens = [(enc(g[p], g[q], g[rr], g[s]), 1) for g in lattice_generators(model)]
    gens += [(enc(q, p, rr, s), -1), (enc(p, q, s, rr), -1), (enc(s, rr, q, p), 1)]
    for perm, sg in gens:
        assert np.array_equal(perm[perm], idx)             # involutions
    comp = np.arange(2 * N)
    targets = []
    for perm, sg in gens:
        t = np.concatenate([perm, perm + N]) if sg == 1 else np.concatenate([perm + N, perm])
        targets.append(t)
    while True:
        old = comp
        for t in targets:
            comp = np.minimum(comp, comp[t])
        comp = comp[comp]                                    # pointer jumping
        if np.array_equal(comp, old):
            break
    cp, cm = comp[:N], comp[N:]
    forced_zero = cp == cm
    up = (np.arange(r) < n).astype(int)
    conserving = (up[p] + up[q]) == (up[rr] + up[s])
    lab = model.G4lab.reshape(-1)
    assert not np.any(lab[~conserving]), 'non-conserving entries must be zero'
    assert np.array_equal(lab[conserving] == 0, forced_zero[conserving]), 'zero pattern differs'
    live = conserving & ~forced_zero
    orbit = np.minimum(cp, cm)[live]
    sgn = np.where(cp[live] < cm[live], 1, -1)
    L = lab[live]
    # |lab| <-> orbit must be a bijection, and sign(lab)*sgn constant on each orbit
    key = np.abs(L).astype(np.int64)
    uo, inv_o = np.unique(orbit, return_inverse=True)
    uk, inv_k = np.unique(key, return_inverse=True)
    assert len(uo) == len(uk) == model.nG, (len(uo), len(uk), model.nG)
    pair = np.unique(inv_o.astype(np.int64) * len(uk) + inv_k)
    assert len(pair) == len(uo), 'labels are not a bijection with orbits'
    rel = np.sign(L) * sgn
    first = np.zeros(len(uo), dtype=np.int64)
    first[inv_o] = rel
    assert np.array_equal(first[inv_o], rel), 'sign inconsistency'
    # one-body: same-spin pairs, orbits = Hamming distance classes (B_d is transitive on each), symmetric
    D1 = model.D1lab
    assert not np.any(D1[:n, n:]) and not np.any(D1[n:, :n])
    for a in range(n):
        for b in range(n):
            assert D1[a, b] == D1[n + a, n + b] == 1 + model.nG + bin(a ^ b).count('1')
    return len(uo)


def check_parametrisation(model):
    """y = y0 + N z is exactly the solution set of the contraction / normalisation rows (exact rational check)."""
    from flint import fmpq_mat
    rows = model.con_rows
    M = [[0] * model.ncol for _ in rows]
    for i, dct in enumerate(rows):
        for c, v in dct.items():
            M[i][c] = v
    rank = fmpq_mat([row[1:] for row in M]).rank()
    assert model.m == (model.ncol - 1) - rank, 'dimension of the affine space'
    assert model.y0[0] == 1 and not model.N[0]
    for dct in rows:
        assert sum(v * model.y0[c] for c, v in dct.items()) == 0
        acc = {}
        for c, v in dct.items():
            for fi, nv in model.N[c].items():
                acc[fi] = acc.get(fi, 0) + v * nv
        assert all(x == 0 for x in acc.values())
    # the free coordinates are literally orbit values: N restricted to free columns is the identity
    for fi, c in enumerate(model.free_cols):
        assert model.N[c] == {fi: 1} and model.y0[c] == 0 and 1 <= c <= model.nG
    return rank
