"""Exact verifier for the PC-090541 certificates (PQGT1T2' relaxation, hypercube Hubbard model, N_up=N_dn=n/2).

usage: python verify.py primal cert/primal_<tag>.json
       python verify.py dual   cert/dual_<tag>.json.gz

Every accept/reject decision is an exact integer or rational comparison (python int / Fraction / FLINT fmpz).
Floating point is used only to propose changes of basis and to print diagnostics.

PRIMAL (upper endpoint).  Input: an exact rational 2-RDM, invariant under lattice automorphisms, spin flip and
complex conjugation by construction (one value per orbit).  Checks:
  P1  contraction / normalisation identities on the full tensors (so the functional is well defined on the quotient)
  P2  invariance of the tensors under the group generators (explicit)
  P3  every moment block, for all 2^d bit-flip characters, is symmetric and positive definite (exact test)
  P4  (blocks checked to be symmetric) structural null vectors: G block with the constant 1, and the T2' block with the linear terms L, have the
      stated exact null vectors, so positivity on the reduced bases implies positivity of the full forms
  output: exact energy l(H) = upper bound on the relaxation optimum.

DUAL (lower endpoint).  Input: rational symmetric multiplier blocks X_k.  Checks:
  D0  the orbit variables parametrise exactly the invariant tensors (independent connected-component computation),
      and y = y0 + N z is exactly the solution set of the contraction / normalisation relations
  D1  every X_k is positive definite (exact test)
  D2  the exact residual functional rho(y) = l_y(H) - sum_k <X_k, B_k(y)> on the affine space of invariant
      functionals; it is absorbed exactly by Z' = lambda*I + R on the full P_ab and P_aa blocks (diagonally
      dominant, hence PSD), using tr P_ab = (n/2)^2, tr P_aa = C(n/2, 2) which are verified as identities
  output: exact b with  l(H) - b = sum_k <X_k, B_k(l)> + <Z'_ab, P_ab(l)> + <Z'_aa, P_aa(l)> for every invariant l.
"""
import sys, json, gzip, time
from fractions import Fraction
from math import comb
import numpy as np
from v2rdm import Model, Block, BLOCKS, EXTRA_BLOCKS, char_reps
from exact import (split_limbs, to_obj, reduced_exact, psd_certify, is_symmetric, lattice_generators, LIMB,
                   check_orbit_structure, check_parametrisation)

T0 = time.time()


def log(*a):
    print('[%7.1fs]' % (time.time() - T0), *a, flush=True)


def combine(arrs):
    """list of int64 arrays (limbs) -> object array of python ints"""
    out = None
    for l, a in enumerate(arrs):
        o = to_obj(np.asarray(a)) * (1 << (LIMB * l))
        out = o if out is None else out + o
    return out


def describe(model, what):
    """Print the model this run certifies (the model code fixes t = 1 and N_up = N_dn = n/2)."""
    n, d = model.n, model.d
    nb = n * d // 2
    assert model.nel * 2 == n
    log('%s certificate for the Hubbard model on the hypercube Q_%d%s: %d sites, %d nearest-neighbour bonds, '
        't = 1, U = %s, N_up = %d, N_dn = %d, no singlet constraint, no particle-hole constraint' %
        (what, d, ' (= periodic 4x4 square lattice)' if d == 4 else '', n, nb, model.U, model.nel, model.nel))
    # the hopping graph really has n*d/2 undirected bonds
    bonds = {(min(x, x ^ (1 << i)), max(x, x ^ (1 << i))) for x in range(n) for i in range(d)}
    assert len(bonds) == nb


def verify_primal(path):
    cert = json.load(open(path))
    d = cert['d']
    model = Model(d, U=cert['U'], use_ph=False)
    describe(model, 'PRIMAL')
    n, r, nel = model.n, model.r, model.nel
    D = int(cert['den'])
    assert D > 0
    # columns: the certificate lists one value per orbit representative; the representative must be the one this
    # verifier computes (so the file is tied to the verifier's own orbit enumeration)
    Y = [0] * model.ncol
    Y[0] = D
    assert len(cert['G4']) == model.nG and len(cert['D1']) == model.nD
    for i, (p, q, rr, s, num) in enumerate(cert['G4']):
        assert ((p * r + q) * r + rr) * r + s == model.G4rep[i]
        Y[1 + i] = int(num)
    for w in range(model.nD):
        Y[1 + model.nG + w] = int(cert['D1'][w])
    limbs = split_limbs(Y)
    tens = []
    for dig in limbs:
        dd = dig.copy(); dd[0] = 0
        tens.append(model.tensors_from_cols(dd))
    G4 = [t[0] for t in tens]
    D1 = [t[1] for t in tens]
    # ---- P2: invariance (per-limb equality is equivalent to equality)
    for g in lattice_generators(model):
        for G in G4:
            assert np.array_equal(G[np.ix_(g, g, g, g)], G)
        for Dm in D1:
            assert np.array_equal(Dm[np.ix_(g, g)], Dm)
    for G in G4:
        assert np.array_equal(G, -G.transpose(1, 0, 2, 3)) and np.array_equal(G, -G.transpose(0, 1, 3, 2))
        assert np.array_equal(G, G.transpose(3, 2, 1, 0))
    # spin conservation: entries with different numbers of up spins on the two sides vanish
    up = (np.arange(r) < n).astype(int)
    viol = (up[:, None, None, None] + up[None, :, None, None]) != (up[None, None, :, None] + up[None, None, None, :])
    for G in G4:
        assert not np.any(G[viol])
    for Dm in D1:
        assert not np.any(Dm[:n, n:]) and not np.any(Dm[n:, :n])
    log('P2 ok: tensors invariant under bit flips, bit transpositions, spin flip; antisymmetric; Hermitian; Sz-conserving')
    # ---- P1: contractions (exact, combining limbs)
    D1x = combine(D1)
    for s1 in (0, 1):
        A = slice(s1 * n, (s1 + 1) * n)
        Bsl = slice((1 - s1) * n, (2 - s1) * n)
        same = combine([np.einsum('ijjk->ik', G[A, A, A, A]) for G in G4])
        opp = combine([np.einsum('ijjk->ik', G[A, Bsl, Bsl, A]) for G in G4])
        assert np.all(same == (nel - 1) * D1x[A, A]), 'same-spin contraction'
        assert np.all(opp == nel * D1x[A, A]), 'opposite-spin contraction'
        assert sum(D1x[s1 * n + i, s1 * n + i] for i in range(n)) == nel * D, 'trace'
    log('P1 ok: sum_j G4[i,j,j,k] = (N_s-1) D1[i,k] (same spin), = N_s\' D1[i,k] (opposite spin), tr D1_s = N_s')
    # ---- energy (two independent evaluations)
    e_row = sum(int(c) * v for c, v in zip(model.energy_row(), Y))
    hop = 0
    for s1 in (0, 1):
        for x in range(n):
            for i in range(d):
                hop += D1x[s1 * n + x, s1 * n + (x ^ (1 << i))]       # each bond counted twice = a+_x a_y + h.c.
    G4x_diag = combine([np.array([G[x, n + x, n + x, x] for x in range(n)]) for G in G4])
    e_direct = -hop + model.U * sum(G4x_diag)
    assert e_direct == e_row
    energy = Fraction(int(e_row), D)
    log('energy l(H) = %s  ~ %.15f' % ('(exact rational, %d-bit denominator)' % D.bit_length(), float(energy)))
    # ---- P3: positivity of every block for every character
    allchars = list(range(n))
    worst = (None, 1.0)
    mineig = (None, float('inf'))
    stored = {}
    for name in BLOCKS:
        blk = Block(model, name)
        res = reduced_exact(model, blk, allchars, Y)
        dims = []
        for w in allchars:
            if w not in res:
                continue
            rows, B = res[w]
            assert is_symmetric(B), (name, w)
            ok, info = psd_certify(B)
            assert ok, ('NOT certified', name, w, info)
            dims.append(B.shape[0])
            if info['margin'] > worst[1] or worst[0] is None:
                worst = ((name, w), info['margin'])
            if info['min_eig_est'] / D < mineig[1]:
                mineig = ((name, w), info['min_eig_est'] / D)
            if name in ('G00', 'T2a'):
                stored[(name, w)] = B
        # the reduced bases together span the whole block (G00: one structural null vector N_up - N_dn dropped)
        assert sum(dims) + (1 if name == 'G00' else 0) == blk.nb, (name, sum(dims), blk.nb)
        log('P3 ok: %-6s positive definite for %d characters, dims %s (total %d of %d)' %
            (name, len(dims), sorted(set(dims)), sum(dims), blk.nb))
    log('   largest dominance ratio %.3e at %s; smallest eigenvalue estimate %.3e at %s' %
        (worst[1], worst[0], mineig[1], mineig[0]))
    # ---- P4: structural null vectors
    # G with constant: reduced w=0 block of G00c has null vectors N_up - nel*1 and N_dn - nel*1
    blk = Block(model, 'G00c', drop_null=False)
    res = reduced_exact(model, blk, allchars, Y)
    for w in allchars:
        rows, B = res[w]
        assert is_symmetric(B), 'P4: G block with constant is not symmetric (character %d)' % w
        lab = [blk.basis[a] for a in rows]
        if w == 0:
            iu = lab.index((0, (0, 0))); idn = lab.index((1, (0, 0))); i1 = lab.index((2, ()))
            # V column of the identity is n * 1, of (0,0) is N_s:  N_s - nel = e_s - (nel/n) e_1 ;  nel/n = 1/2
            for isp in (iu, idn):
                vec = 2 * B[:, isp] - B[:, i1]
                assert all(int(x) == 0 for x in vec), 'G null vector'
            keep = [k for k in range(len(lab)) if k not in (idn, i1)]
        else:
            assert all(t != 2 for t, _ in lab)
            keep = list(range(len(lab)))
        assert np.all(B[np.ix_(keep, keep)] == stored[('G00', w)])
    log('P4 ok: G block with the constant 1: null vectors N_up - %d, N_dn - %d verified; remaining block = G00' % (nel, nel))
    blk = Block(model, 'T2ap', drop_null=False)
    res = reduced_exact(model, blk, allchars, Y)
    for w in allchars:
        rows, B = res[w]
        assert is_symmetric(B), "P4: T2' block with L is not symmetric (character %d)" % w
        lab = [blk.basis[a] for a in rows]
        nC = len(lab) - 1
        assert lab[-1][0] == 2 and all(t != 2 for t, _ in lab[:-1])
        assert np.all(B[:nC, :nC] == stored[('T2a', w)])
        # null vector n_0 = sum_i a+_{i up} a_{i up} a_{0 up} - sum_i a+_{i dn} a_{i dn} a_{0 up} + a_{0 up}
        vec = np.zeros(blk.nb, dtype=np.int64)
        for i in range(1, n):
            vec[blk.index[(0, (i, 0, i))]] += -1          # a+_i a_i a_0 = - a+_i a_0 a_i   (0 < i)
        for i in range(n):
            vec[blk.index[(1, (i, i, 0))]] += -1
        vec[blk.index[(2, (0,))]] += 1
        chi = np.array([(-1) ** bin(w & t).count('1') for t in range(n)])
        proj = np.zeros(blk.nb, dtype=np.int64)
        for t in range(n):
            np.add.at(proj, blk.img[t], chi[t] * blk.sgn[t] * vec)
        _, V = blk.V(w)
        V = V.toarray()
        c = np.array([Fraction(int(proj[a]), int(V[a, j])) for j, a in enumerate(rows)], dtype=object)
        assert np.all(V.astype(object).dot(c) == proj), 'projection not in span'
        assert c[-1] != 0
        assert all(x == 0 for x in B.dot(c)), 'T2 prime null vector'
    log('P4 ok: T2\' block (C,L): null vector with nonzero L component verified for every character; '
        'C-part = T2a block')
    print('PRIMAL CERTIFICATE VALID')
    print('upper bound (exact): %d / %d' % (energy.numerator, energy.denominator))
    print('upper bound (decimal, rounded up): %s' % dec_round(energy, 12, up=True))
    return energy


def dec_round(x, digits, up):
    s = Fraction(10) ** digits
    v = x * s
    fl = v.numerator // v.denominator
    if up and fl != v:
        fl += 1
    sign = '-' if fl < 0 else ''
    a = abs(fl)
    return '%s%d.%0*d' % (sign, a // 10 ** digits, digits, a % 10 ** digits)


def verify_dual(path):
    cert = json.load(gzip.open(path, 'rt'))
    d, K = cert['d'], cert['K']
    model = Model(d, U=cert['U'], use_ph=False)
    describe(model, 'DUAL')
    n, r, nel = model.n, model.r, model.nel
    chars = char_reps(d)
    # ---- D0: the parametrisation of invariant functionals used below is complete
    assert not model.use_ph and model.n_basic_rows == len(model.con_rows)
    norb = check_orbit_structure(model)
    rank = check_parametrisation(model)
    log('D0 ok: %d orbit values of G4 (independent component computation), %d of D1; %d independent contraction/'
        'normalisation relations; affine space of dimension %d' % (norb, model.nD, rank, model.m))
    Xs = {}
    for b in cert['blocks']:
        nn = b['n']
        X = np.zeros((nn, nn), dtype=object)
        for i in range(nn):
            for j in range(i + 1):
                X[i, j] = X[j, i] = int(b['tri'][i][j])
        assert b['name'] in BLOCKS and b['w'] in chars
        Xs[(b['name'], b['w'])] = X
    # ---- D1
    worst = 0.0
    for key, X in Xs.items():
        ok, info = psd_certify(X)
        assert ok, ('NOT certified', key, info)
        worst = max(worst, info['margin'])
    log('D1 ok: %d multiplier blocks positive definite (largest dominance ratio %.3e)' % (len(Xs), worst))
    # ---- D2: exact residual functional over columns
    T = [0] * model.ncol                    # sum_k <X_k * 2^K, B_k[col]>
    for name in BLOCKS:
        blk = Block(model, name)
        Lall = blk.rows_label(blk.reps)
        nra = len(blk.reps)
        pos = {a: i for i, a in enumerate(blk.reps)}
        for w in chars:
            if (name, w) not in Xs:
                continue
            rows, V = blk.V(w)
            nr = len(rows)
            X = Xs[(name, w)]
            assert X.shape == (nr, nr), (name, w, X.shape, nr)
            sel = np.array([pos[a] for a in rows])
            ridx = (np.arange(model.ncol)[:, None] * nra + sel[None, :]).reshape(-1)
            Lr, _ = blk.reduced_label(w, L=Lall[ridx])           # (ncol, nr*nr) exact integer CSR
            # int64 safety: |(Lr @ dig)_c| <= (max row l1-norm of Lr) * 2^LIMB
            assert int(abs(Lr).sum(axis=1).max()) << LIMB < 2 ** 62, 'possible int64 overflow'
            for l, dig in enumerate(split_limbs([int(x) for x in X.reshape(-1)])):
                assert int(np.abs(dig).max()) < (1 << LIMB)
                sc = Lr @ dig
                for c in range(model.ncol):
                    T[c] += int(sc[c]) << (LIMB * l)
    e_row = model.energy_row()
    rho = [Fraction(int(e_row[c])) - Fraction(T[c], 2 ** K) for c in range(model.ncol)]
    # restrict to the affine space y = y0 + N z of invariant functionals on the quotient
    rho0 = sum(rc * yc for rc, yc in zip(rho, model.y0))
    rho_free = [Fraction(0)] * model.m
    for c in range(model.ncol):
        for fi, v in model.N[c].items():
            rho_free[fi] += rho[c] * v
    log('D2: residual on invariant functionals: constant %.12f, sum |coefficients| = %.3e' %
        (float(rho0), float(sum(abs(v) for v in rho_free))))
    # ---- absorb the residual with Z' = lambda*I + R on the full (site basis) P blocks
    total_shift = Fraction(0)
    remaining = dict((model.free_cols[i], rho_free[i]) for i in range(model.m) if rho_free[i] != 0)
    lam = {}
    for name, trace_val in (('Pab', nel * nel), ('Paa', comb(nel, 2))):
        blk = Block(model, name)
        assert all(len(t) == 1 and t[0][0] in (1, -1) and not t[0][1] and len(t[0][2]) == 2
                   for t in blk._terms.values())
        lab = blk.rows_value(np.arange(blk.nb), model.G4lab.astype(np.int64), model.D1lab.astype(np.int64))
        assert np.array_equal(lab, lab.T)
        # trace identity:  tr P(y) = trace_val on the affine space
        tr = [Fraction(0)] * model.ncol
        for a in range(blk.nb):
            tr[abs(int(lab[a, a]))] += int(np.sign(lab[a, a]))
        tr0 = sum(tc * yc for tc, yc in zip(tr, model.y0))
        trf = [Fraction(0)] * model.m
        for c in range(model.ncol):
            for fi, v in model.N[c].items():
                trf[fi] += tr[c] * v
        assert tr0 == trace_val and all(v == 0 for v in trf), 'trace identity'
        R = np.zeros((blk.nb, blk.nb), dtype=object)
        R[:] = Fraction(0)
        alab = np.abs(lab)
        for col in list(remaining):
            idx = np.argwhere(alab == col)
            if len(idx) == 0:
                continue
            coef = remaining.pop(col) / len(idx)
            for a, b in idx:
                R[a, b] += coef * int(np.sign(lab[a, b]))
        assert np.all(R == R.T)
        rowsum = max(sum(abs(x) for x in R[a]) for a in range(blk.nb))
        lam[name] = rowsum          # lambda*I + R is diagonally dominant with nonnegative diagonal => PSD
        total_shift += lam[name] * trace_val
        log('   %s: lambda = %.3e, trace %d (identity verified)' % (name, float(rowsum), trace_val))
    assert not remaining, 'residual not absorbed'
    b = rho0 - total_shift
    log('D2 ok: residual absorbed exactly; total shift %.3e' % float(total_shift))
    print('DUAL CERTIFICATE VALID')
    print('lower bound (exact): %d / %d' % (b.numerator, b.denominator))
    print('lower bound (decimal, rounded down): %s' % dec_round(b, 12, up=False))
    return b


if __name__ == '__main__':
    if sys.argv[1] == 'primal':
        verify_primal(sys.argv[2])
    else:
        verify_dual(sys.argv[2])
