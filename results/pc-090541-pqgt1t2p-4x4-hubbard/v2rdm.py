"""
Exact machinery for the spin-resolved PQGT1T2 two-particle RDM relaxation of the Hubbard model on the
hypercube Q_d (Q_4 = periodic 4x4 square lattice), in the sector N_up = N_dn = n/2.

Conventions
-----------
sites b in [0, n), n = 2^d, neighbours differ in one bit.  Spin orbital P = spin*n + b, spin 0 = up, 1 = down.
G4[p,q,r,s] = l(a+_p a+_q a_r a_s),   D1[p,q] = l(a+_p a_q).
Everything here is exact integer / rational arithmetic; floats appear only in the solver.
"""
import itertools
from collections import defaultdict
import numpy as np
import scipy.sparse as sp

# ----------------------------------------------------------------------------------------------------------------
# Wick normal ordering with symbolic indices
# ----------------------------------------------------------------------------------------------------------------

def normal_order(ops):
    """ops: sequence of (kind, sym), kind 'c' (creation) or 'a' (annihilation).
    Returns list of (coef, deltas, ops) with every 'c' left of every 'a', using a_x c_y = delta_xy - c_y a_x."""
    out = []
    stack = [(1, (), tuple(ops))]
    while stack:
        coef, dl, o = stack.pop()
        for t in range(len(o) - 1):
            if o[t][0] == 'a' and o[t + 1][0] == 'c':
                x, y = o[t][1], o[t + 1][1]
                stack.append((coef, dl + ((x, y),), o[:t] + o[t + 2:]))
                stack.append((-coef, dl, o[:t] + (o[t + 1], o[t]) + o[t + 2:]))
                break
        else:
            out.append((coef, dl, o))
    return out


def _sort_sign(syms):
    syms = list(syms)
    sign = 1
    for i in range(len(syms)):
        for j in range(len(syms) - 1 - i):
            if syms[j] > syms[j + 1]:
                syms[j], syms[j + 1] = syms[j + 1], syms[j]
                sign = -sign
    return sign, tuple(syms)


def collect(terms):
    """Combine normal-ordered terms; creators and annihilators are sorted by symbol (with sign)."""
    acc = defaultdict(int)
    for coef, dl, ops in terms:
        s1, cs = _sort_sign([s for k, s in ops if k == 'c'])
        s2, an = _sort_sign([s for k, s in ops if k == 'a'])
        key = (tuple(sorted(tuple(sorted(p)) for p in dl)), cs, an)
        acc[key] += coef * s1 * s2
    return [(c, k[0], k[1], k[2]) for k, c in sorted(acc.items()) if c != 0]


def dagger(ops):
    return [('a' if k == 'c' else 'c', s) for k, s in reversed(ops)]


def form_terms(patA, patB, kind):
    """Terms of l(X_A^+ X_B) (kind 'single') or l(X_A^+ X_B + X_B X_A^+) (kind 'double').
    patA, patB: lists of op kinds, e.g. ['c','a','a'].  Row symbols r0.., column symbols c0.. ."""
    XA = [(k, 'r%d' % i) for i, k in enumerate(patA)]
    XB = [(k, 'c%d' % i) for i, k in enumerate(patB)]
    terms = normal_order(dagger(XA) + XB)
    if kind == 'double':
        terms += normal_order(XB + dagger(XA))
    terms = collect(terms)
    for c, dl, cs, an in terms:
        assert len(cs) == len(an) and len(cs) <= 2, ('uncancelled term', c, dl, cs, an)
    return terms

# ----------------------------------------------------------------------------------------------------------------
# Evaluation of term lists on index grids
# ----------------------------------------------------------------------------------------------------------------

def eval_terms_value(terms, idx, G4, D1):
    """idx: dict sym -> integer array of spin-orbital indices (mutually broadcastable)."""
    total = 0
    for coef, dl, cs, an in terms:
        if len(cs) == 2:
            val = G4[idx[cs[0]], idx[cs[1]], idx[an[0]], idx[an[1]]]
        elif len(cs) == 1:
            val = D1[idx[cs[0]], idx[an[0]]]
        else:
            val = 1
        for x, y in dl:
            val = val * (idx[x] == idx[y])
        total = total + coef * val
    return total


def eval_terms_label(terms, idx, shape, G4lab, D1lab):
    """Linear-map version.  G4lab / D1lab hold signed column ids (0 = identically zero).
    Returns COO triplets (flat position, column, value); column 0 is the constant."""
    pos_l, col_l, val_l = [], [], []
    for coef, dl, cs, an in terms:
        mask = np.ones(shape, dtype=bool)
        for x, y in dl:
            mask &= (idx[x] == idx[y])
        if len(cs) == 2:
            lab = np.broadcast_to(G4lab[idx[cs[0]], idx[cs[1]], idx[an[0]], idx[an[1]]], shape)
        elif len(cs) == 1:
            lab = np.broadcast_to(D1lab[idx[cs[0]], idx[an[0]]], shape)
        else:
            lab = None
        if lab is None:
            pos = np.flatnonzero(mask)
            col = np.zeros(len(pos), dtype=np.int64)
            val = np.full(len(pos), coef, dtype=np.int64)
        else:
            pos = np.flatnonzero(mask & (lab != 0))
            l = lab.reshape(-1)[pos].astype(np.int64)
            col = np.abs(l)
            val = coef * np.sign(l)
        pos_l.append(pos); col_l.append(col); val_l.append(val)
    return np.concatenate(pos_l), np.concatenate(col_l), np.concatenate(val_l)

# ----------------------------------------------------------------------------------------------------------------
# Lattice, symmetry, orbit variables
# ----------------------------------------------------------------------------------------------------------------

def popcount(x):
    return bin(int(x)).count('1')


class Model:
    def __init__(self, d, U=4, use_ph=True, verbose=True):
        self.d, self.n, self.U, self.use_ph = d, 2 ** d, U, use_ph
        n = self.n
        self.r = 2 * n
        self.nel = n // 2          # electrons per spin
        self.verbose = verbose
        # lattice automorphisms: b -> perm_bits(b) xor t
        maps = []
        for perm in itertools.permutations(range(d)):
            pb = np.array([sum(((b >> i) & 1) << perm[i] for i in range(d)) for b in range(n)])
            for t in range(n):
                maps.append(pb ^ t)
        self.site_maps = np.array(maps)            # (|B_d|, n)
        self._orbits()
        self._constraints()

    def log(self, *a):
        if self.verbose:
            print(*a, flush=True)

    # ---- orbit variables -------------------------------------------------------------------------------------
    def _orbits(self):
        n, r = self.n, self.r
        P, Q, R, S = np.meshgrid(*([np.arange(r)] * 4), indexing='ij')
        P, Q, R, S = [x.reshape(-1) for x in (P, Q, R, S)]
        nup_l = (P < n).astype(int) + (Q < n)
        nup_r = (R < n).astype(int) + (S < n)
        valid = (P != Q) & (R != S) & (nup_l == nup_r)
        cand = np.flatnonzero(valid)
        p, q, rr, s = P[cand], Q[cand], R[cand], S[cand]
        key0 = cand.copy()
        best_key = key0.copy()
        best_sign = np.ones(len(cand), dtype=np.int8)
        zero = np.zeros(len(cand), dtype=bool)
        enc = lambda a, b, c, e: ((a * r + b) * r + c) * r + e
        for sm in self.site_maps:
            for flip in (0, 1):
                so = np.concatenate([sm, sm + n]) if flip == 0 else np.concatenate([sm + n, sm])
                gp, gq, gr, gs = so[p], so[q], so[rr], so[s]
                for herm in (0, 1):
                    if herm:
                        a, b, c, e = gs, gr, gq, gp
                    else:
                        a, b, c, e = gp, gq, gr, gs
                    for sw1 in (0, 1):
                        for sw2 in (0, 1):
                            aa, bb = (b, a) if sw1 else (a, b)
                            cc, ee = (e, c) if sw2 else (c, e)
                            sg = np.int8(-1 if (sw1 ^ sw2) else 1)
                            k = enc(aa, bb, cc, ee)
                            zero |= (k == best_key) & (best_sign != sg)
                            better = k < best_key
                            best_key = np.where(better, k, best_key)
                            best_sign = np.where(better, sg, best_sign)
        # zero flag must be propagated to the whole orbit
        zkeys = np.unique(best_key[zero])
        zero = np.isin(best_key, zkeys)
        keys = np.unique(best_key[~zero])
        self.nG = len(keys)
        ids = np.searchsorted(keys, best_key)
        lab = np.zeros(r ** 4, dtype=np.int32)
        lab[cand] = np.where(zero, 0, best_sign.astype(np.int32) * (1 + np.minimum(ids, self.nG - 1)))
        self.G4lab = lab.reshape(r, r, r, r)
        self.G4rep = keys  # flat index of canonical entry for each G4 variable (column 1+i)
        # D1 orbits: same spin pairs, by Hamming distance
        D1lab = np.zeros((r, r), dtype=np.int32)
        for a in range(n):
            for b in range(n):
                w = popcount(a ^ b)
                D1lab[a, b] = D1lab[n + a, n + b] = 1 + self.nG + w
        self.D1lab = D1lab
        self.nD = self.d + 1
        self.ncol = 1 + self.nG + self.nD     # column 0 = constant
        self.log('d=%d: G4 orbit variables %d, D1 orbit variables %d' % (self.d, self.nG, self.nD))

    def tensors_from_cols(self, y):
        """y: array over columns (y[0] = 1); returns G4, D1 tensors (same dtype as y)."""
        lab = self.G4lab
        G4 = np.sign(lab).astype(y.dtype) * y[np.abs(lab)] * (lab != 0)
        D1 = y[self.D1lab] * (self.D1lab != 0)
        return G4, D1

    def cols_from_tensors(self, G4, D1):
        y = np.zeros(self.ncol, dtype=np.result_type(G4.dtype, D1.dtype))
        y[0] = 1
        y[1:1 + self.nG] = G4.reshape(-1)[self.G4rep]
        for w in range(self.nD):
            y[1 + self.nG + w] = D1[0, (1 << w) - 1]
        return y

    # ---- linear relations ------------------------------------------------------------------------------------
    def _constraints(self):
        """Rows over columns (const, G4 vars, D1 vars); each row r means r . y = 0."""
        n, r, nel = self.n, self.r, self.nel
        rows = []

        def add(triples):
            d = defaultdict(int)
            for col, val in triples:
                d[int(col)] += int(val)
            d = {c: v for c, v in d.items() if v != 0}
            if d:
                rows.append(d)

        G4lab, D1lab = self.G4lab, self.D1lab
        lab2 = lambda l: (abs(int(l)), int(np.sign(l)))
        # contraction relations for up pairs (0, k) (translation + spin flip give the rest)
        for k in range(n):
            # sum_j(dn) G4[0, j, j, k] = nel * D1[0,k]
            tr = []
            for j in range(n):
                c, sgn = lab2(G4lab[0, n + j, n + j, k])
                if c: tr.append((c, sgn))
            tr.append((D1lab[0, k], -nel))
            add(tr)
            # sum_j(up) G4[0, j, j, k] = (nel-1) * D1[0,k]
            tr = []
            for j in range(n):
                c, sgn = lab2(G4lab[0, j, j, k])
                if c: tr.append((c, sgn))
            tr.append((D1lab[0, k], -(nel - 1)))
            add(tr)
        # normalisation: n * D1[0,0] = nel
        add([(D1lab[0, 0], n), (0, -nel)])
        self.n_basic_rows = len(rows)
        if self.use_ph:
            eps = np.array([(-1) ** popcount(b) for b in range(n)] * 2)
            terms = collect(normal_order([('a', 'p'), ('a', 'q'), ('c', 'r'), ('c', 's')]))
            rep = self.G4rep
            idx = {}
            idx['p'], idx['q'], idx['r'], idx['s'] = [np.asarray(x) for x in np.unravel_index(rep, (r, r, r, r))]
            pos, col, val = eval_terms_label(terms, idx, (len(rep),), G4lab, D1lab)
            sgn = eps[idx['p']] * eps[idx['q']] * eps[idx['r']] * eps[idx['s']]
            byrow = defaultdict(list)
            for a, c, v in zip(pos, col, val):
                byrow[int(a)].append((c, v * sgn[a]))
            for a in range(len(rep)):
                add(byrow[a] + [(1 + a, -1)])
            # D1: eps_p eps_q (delta_pq - D1[q,p]) = D1[p,q]
            for w in range(self.nD):
                e = (-1) ** w
                tr = [(D1lab[0, (1 << w) - 1], -e - 1)]
                if w == 0:
                    tr.append((0, 1))
                add(tr)
        self.con_rows = rows
        self._eliminate()

    def _eliminate(self):
        from flint import fmpq_mat, fmpq
        nG, nD, ncol = self.nG, self.nD, self.ncol
        # column order for elimination: D1 vars, then G4 vars, then constant (as rhs)
        order = list(range(1 + nG, ncol)) + list(range(1, 1 + nG)) + [0]
        inv = {c: i for i, c in enumerate(order)}
        M = [[0] * ncol for _ in self.con_rows]
        for i, d in enumerate(self.con_rows):
            for c, v in d.items():
                M[i][inv[c]] = v
        A = fmpq_mat(M)
        R, rank = A.rref()
        piv = []
        for i in range(rank):
            j = next(j for j in range(ncol) if R[i, j] != 0)
            piv.append(j)
        assert ncol - 1 not in piv, 'inconsistent constraints'
        pivset = set(piv)
        free = [j for j in range(ncol - 1) if j not in pivset]
        self.free_cols = [order[j] for j in free]           # original column ids of the free variables
        m = len(free)
        # parametrisation y = y0 + N z as exact rationals; stored as (num, den) python ints
        from fractions import Fraction
        y0 = [Fraction(0)] * ncol
        N = [dict() for _ in range(ncol)]                   # N[col] = {free index: Fraction}
        y0[0] = Fraction(1)
        for fi, j in enumerate(free):
            N[order[j]][fi] = Fraction(1)
        for i, j in enumerate(piv):
            c = order[j]
            rhs = R[i, ncol - 1]
            y0[c] = -Fraction(int(rhs.p), int(rhs.q))
            for fi, jf in enumerate(free):
                v = R[i, jf]
                if v != 0:
                    N[c][fi] = -Fraction(int(v.p), int(v.q))
        self.y0, self.N, self.m, self.rank = y0, N, m, rank
        self.log('constraints: %d rows (%d basic), rank %d -> %d free variables' %
                 (len(self.con_rows), self.n_basic_rows, rank, m))

    def N_float(self):
        Nf = np.zeros((self.ncol, self.m))
        for c, d in enumerate(self.N):
            for fi, v in d.items():
                Nf[c, fi] = float(v)
        return Nf, np.array([float(v) for v in self.y0])

    def cols_from_free(self, z):
        """exact: z list of Fractions -> list of Fractions over columns"""
        y = list(self.y0)
        for c, d in enumerate(self.N):
            for fi, v in d.items():
                y[c] += v * z[fi]
        return y

    # ---- energy functional (row over columns) ------------------------------------------------------------------
    def energy_row(self):
        n, d = self.n, self.d
        e = np.zeros(self.ncol, dtype=np.int64)
        # hopping: -(sum over n*d/2 bonds, 2 spins, +h.c.) = -2*n*d * D1[nn]
        e[self.D1lab[0, 1]] += -2 * n * d
        c = self.G4lab[0, n, n, 0]
        e[abs(c)] += self.U * n * int(np.sign(c))
        return e

    def mixed_state_cols(self):
        """Exact columns (Fractions) of the maximally mixed sector state."""
        from fractions import Fraction
        n, nel = self.n, self.nel
        y = [Fraction(0)] * self.ncol
        y[0] = Fraction(1)
        same = Fraction(nel * (nel - 1), n * (n - 1))
        opp = Fraction(nel * nel, n * n)
        r = self.r
        for i, flat in enumerate(self.G4rep):
            p, q, rr, s = np.unravel_index(flat, (r, r, r, r))
            if {p, q} == {rr, s}:
                v = same if (p < n) == (q < n) else opp
                y[1 + i] = v if (p == s) else -v
        y[1 + self.nG] = Fraction(nel, n)
        return y

# ----------------------------------------------------------------------------------------------------------------
# PSD blocks
# ----------------------------------------------------------------------------------------------------------------

# name: (kind, [types]); a type is a list of (opkind, spin)
BLOCKS = {
    'g1':   ('single', [[('a', 0)]]),
    'h1':   ('single', [[('c', 0)]]),
    'Paa':  ('single', [[('a', 0), ('a', 0)]]),
    'Pab':  ('single', [[('a', 0), ('a', 1)]]),
    'Qaa':  ('single', [[('c', 0), ('c', 0)]]),
    'Qab':  ('single', [[('c', 0), ('c', 1)]]),
    'G00':  ('single', [[('c', 0), ('a', 0)], [('c', 1), ('a', 1)]]),
    'Gpm':  ('single', [[('c', 0), ('a', 1)]]),
    'T1aaa': ('double', [[('a', 0), ('a', 0), ('a', 0)]]),
    'T1aab': ('double', [[('a', 0), ('a', 0), ('a', 1)]]),
    'T2a':  ('double', [[('c', 0), ('a', 0), ('a', 0)], [('c', 1), ('a', 1), ('a', 0)]]),
    'T2b':  ('double', [[('c', 1), ('a', 0), ('a', 0)]]),
}

# Extended blocks, used only to verify the structural null vectors explicitly (not in the SDP):
#   G00c : G block including the constant polynomial 1 (empty pattern)
#   T2ap : the T2' form (C+L)^+(C+L) + C C^+ including the linear annihilators L (last type)
EXTRA_BLOCKS = {
    'G00c': ('single', [[('c', 0), ('a', 0)], [('c', 1), ('a', 1)], []]),
    'T2ap': ('prime', [[('c', 0), ('a', 0), ('a', 0)], [('c', 1), ('a', 1), ('a', 0)], [('a', 0)]]),
}


def _runs(pat):
    """maximal runs of adjacent identical (kind, spin): list of (start, stop)"""
    runs, i = [], 0
    while i < len(pat):
        j = i
        while j + 1 < len(pat) and pat[j + 1] == pat[i]:
            j += 1
        runs.append((i, j + 1))
        i = j + 1
    return runs


def _canon(pat, tup):
    """sort indices inside each antisymmetric run; returns (sign, tuple) or (0, None) if a repeated index"""
    out, sign = [], 1
    for a, b in _runs(pat):
        seg = tup[a:b]
        if len(set(seg)) < len(seg):
            return 0, None
        sg, seg = _sort_sign(seg)
        sign *= sg
        out.extend(seg)
    return sign, tuple(out)


class Block:
    """One PSD block type, reduced by the bit-flip group (Z2)^d.

    basis: list of (type id, site tuple).  For a character chi_w(t) = (-1)^{popcount(w & t)} the reduced
    matrix is B_w = M[reps_w, :] @ V_w  (= V_w^T M V_w / n), V_w[:, o] = sum_t chi_w(t) rho(t) e_{a_o}."""

    def __init__(self, model, name, drop_null=True):
        self.model, self.name = model, name
        self.kind, self.types = BLOCKS[name] if name in BLOCKS else EXTRA_BLOCKS[name]
        n = model.n
        self.basis, self.index = [], {}
        self.type_slices = []
        for ti, pat in enumerate(self.types):
            start = len(self.basis)
            for tup in itertools.product(range(n), repeat=len(pat)):
                sg, c = _canon(pat, tup)
                if sg == 1 and c == tup:
                    self.index[(ti, tup)] = len(self.basis)
                    self.basis.append((ti, tup))
            self.type_slices.append((start, len(self.basis)))
        self.nb = len(self.basis)
        # translation orbits and representatives
        seen = np.full(self.nb, -1)
        self.reps = []
        self.img = np.zeros((n, self.nb), dtype=np.int64)      # img[t, a] = index of rho(t) e_a
        self.sgn = np.zeros((n, self.nb), dtype=np.int64)
        for a, (ti, tup) in enumerate(self.basis):
            for t in range(n):
                sg, c = _canon(self.types[ti], tuple(x ^ t for x in tup))
                self.img[t, a] = self.index[(ti, c)]
                self.sgn[t, a] = sg
        for a in range(self.nb):
            if seen[a] < 0:
                self.reps.append(a)
                seen[self.img[:, a]] = a
        self.reps = np.array(self.reps)
        self.drop_null = drop_null
        self._terms = {}
        for ta, pa in enumerate(self.types):
            for tb, pb in enumerate(self.types):
                kind = self.kind
                if kind == 'prime':        # C C^+ term only between cubic elements
                    kind = 'double' if (len(pa) == 3 and len(pb) == 3) else 'single'
                self._terms[(ta, tb)] = form_terms([k for k, s in pa], [k for k, s in pb], kind)

    def V(self, w):
        """Returns (rows, V) : rows = indices (into basis) of the representatives kept for character w,
        V = sparse integer matrix (nb x len(rows))."""
        n, nb = self.model.n, self.nb
        chi = np.array([(-1) ** popcount(w & t) for t in range(n)])
        cols = []
        keep = []
        data, ri, ci = [], [], []
        for a in self.reps:
            vec = defaultdict(int)
            for t in range(n):
                vec[self.img[t, a]] += chi[t] * self.sgn[t, a]
            vec = {k: v for k, v in vec.items() if v != 0}
            if not vec:
                continue
            if self.drop_null and self.name == 'G00' and w == 0:
                ti, tup = self.basis[a]
                if ti == 1 and tup[0] == tup[1]:
                    continue       # N_dn == N_up (= nel) on the sector: structural null vector N_up - N_dn
            j = len(keep)
            keep.append(a)
            for k, v in vec.items():
                ri.append(k); ci.append(j); data.append(v)
        V = sp.csr_matrix((np.array(data, dtype=np.int64), (ri, ci)), shape=(nb, len(keep)))
        return np.array(keep), V

    def _grid(self, rows, ta, tb):
        """index dict for rows (subset of basis indices, all of type ta) x all basis elements of type tb"""
        n = self.model.n
        pa, pb = self.types[ta], self.types[tb]
        b0, b1 = self.type_slices[tb]
        R = np.array([self.basis[a][1] for a in rows]).reshape(len(rows), len(pa))
        C = np.array([self.basis[b][1] for b in range(b0, b1)]).reshape(b1 - b0, len(pb))
        idx = {}
        for i, (k, s) in enumerate(pa):
            idx['r%d' % i] = (R[:, i] + s * n)[:, None]
        for i, (k, s) in enumerate(pb):
            idx['c%d' % i] = (C[:, i] + s * n)[None, :]
        return idx, (len(rows), b1 - b0)

    def rows_value(self, rows, G4, D1):
        """M[rows, :] for given tensors (any numeric dtype, e.g. int64 or object)."""
        out = np.zeros((len(rows), self.nb), dtype=G4.dtype)
        rows = np.asarray(rows)
        for ta in range(len(self.types)):
            a0, a1 = self.type_slices[ta]
            sel = np.flatnonzero((rows >= a0) & (rows < a1))
            if len(sel) == 0:
                continue
            for tb in range(len(self.types)):
                b0, b1 = self.type_slices[tb]
                idx, shape = self._grid(rows[sel], ta, tb)
                val = eval_terms_value(self._terms[(ta, tb)], idx, G4, D1)
                out[sel, b0:b1] = np.broadcast_to(val, shape)
        return out

    def rows_label(self, rows):
        """Sparse linear map: returns scipy CSR of shape (ncol * len(rows), nb), row index = col*len(rows)+i,
        such that M[rows[i], b](y) = sum_col y[col] * out[col*len(rows)+i, b]."""
        m = self.model
        rows = np.asarray(rows)
        nr = len(rows)
        I, J, K, Vv = [], [], [], []
        for ta in range(len(self.types)):
            a0, a1 = self.type_slices[ta]
            sel = np.flatnonzero((rows >= a0) & (rows < a1))
            if len(sel) == 0:
                continue
            for tb in range(len(self.types)):
                b0, b1 = self.type_slices[tb]
                idx, shape = self._grid(rows[sel], ta, tb)
                pos, col, val = eval_terms_label(self._terms[(ta, tb)], idx, shape, m.G4lab, m.D1lab)
                i, j = np.unravel_index(pos, shape)
                I.append(sel[i]); J.append(j + b0); K.append(col); Vv.append(val)
        I, J, K, Vv = [np.concatenate(x) for x in (I, J, K, Vv)]
        return sp.csr_matrix((Vv, (K * nr + I, J)), shape=(m.ncol * nr, self.nb), dtype=np.int64)

    def reduced_value(self, w, G4, D1):
        rows, V = self.V(w)
        if len(rows) == 0:
            return np.zeros((0, 0), dtype=G4.dtype)
        Mr = self.rows_value(rows, G4, D1)
        if Mr.dtype == object:
            Vd = V.toarray().astype(object)
            return Mr.dot(Vd)
        return np.asarray((V.T @ Mr.T).T)

    def reduced_label(self, w, L=None):
        """Sparse CSR of shape (ncol, nr*nr): B_w(y) = sum_col y[col] * row(col).reshape(nr, nr)."""
        rows, V = self.V(w)
        nr = len(rows)
        if nr == 0:
            return sp.csr_matrix((self.model.ncol, 0), dtype=np.int64), 0
        if L is None:
            L = self.rows_label(rows)
        B = (L @ V).tocoo()                       # (ncol*nr, nr)
        col = B.row // nr
        i = B.row % nr
        return sp.csr_matrix((B.data, (col, i * nr + B.col)), shape=(self.model.ncol, nr * nr), dtype=np.int64), nr


def char_reps(d):
    """one character per S_d orbit: weights 0..d"""
    return [(1 << k) - 1 for k in range(d + 1)]
