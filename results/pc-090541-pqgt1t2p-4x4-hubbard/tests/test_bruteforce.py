"""Test 1: every block formula against explicit operator matrices, random (non-symmetric) sector state.
   Test 2: symmetric (thermal) state: orbit labels, constraint rows, reduced blocks vs full spectra."""
import sys, numpy as np, scipy.linalg as sla
sys.path.insert(0, '.'); sys.path.insert(0, 'tests')
from v2rdm import Model, Block, BLOCKS, EXTRA_BLOCKS, dagger
from fock import *

def op_of(pat_ops, tup, a, n):
    """operator for basis element: product of ops (kind, spin) with sites tup"""
    m = None
    for (k, s), x in zip(pat_ops, tup):
        o = a[s * n + x]
        o = o.T if k == 'c' else o
        m = o if m is None else m @ o
    return m

def run(d, seed=0, U=4):
    n = 2 ** d; r = 2 * n; nel = n // 2
    a = jw_ops(r)
    sec = sector_indices(n, nel, nel)
    rng = np.random.default_rng(seed)
    X = rng.normal(size=(len(sec), len(sec))); rho = X @ X.T; rho /= np.trace(rho)
    G4, D1 = rdms(rho, a, sec, r)
    mod = Model(d, U=U, use_ph=True)
    rho_full = np.zeros((2 ** r, 2 ** r)); rho_full[np.ix_(sec, sec)] = rho
    worst = 0
    for name in list(BLOCKS) + list(EXTRA_BLOCKS):
        blk = Block(mod, name)
        M = blk.rows_value(np.arange(blk.nb), G4, D1)
        ops = [op_of(blk.types[ti], tup, a, n) if len(tup) else a[0] @ a[0].T + a[0].T @ a[0] for ti, tup in blk.basis]
        cubic = [len(tup) == 3 for ti, tup in blk.basis]
        # direct: M[a,b] = tr rho (Xa^+ Xb [+ Xb Xa^+])
        Md = np.zeros_like(M)
        for i, Xa in enumerate(ops):
            XaP = Xa[:, sec]
            XaTP = Xa.T[:, sec]
            for j, Xb in enumerate(ops):
                v = (XaP.T @ Xb[:, sec]).toarray()
                if blk.kind == 'double' or (blk.kind == 'prime' and cubic[i] and cubic[j]):
                    # tr(rho Xb Xa^+) = sum over sector: (Xb^+ |s>)^T ... = (Xb^T[:,sec])^T (Xa^T[:,sec])
                    v = v + (Xb.T[:, sec].T @ XaTP).toarray()
                Md[i, j] = np.sum(v * rho.T)
        err = np.abs(M - Md).max()
        worst = max(worst, err)
        ev = np.linalg.eigvalsh((M + M.T) / 2)
        print('%-6s dim %4d  max|formula-direct| %.2e  sym err %.1e  min eig %+.3e' % (name, blk.nb, err, np.abs(M - M.T).max(), ev[0]))
    assert worst < 1e-10
    # ---- symmetric state
    H = hubbard(d, U, a)[np.ix_(sec, sec)].toarray()
    w, v = np.linalg.eigh(H)
    print('E0 =', w[0], ' gap', w[1] - w[0])
    rho = v @ np.diag(np.exp(-1.0 * (w - w[0]))) @ v.T; rho /= np.trace(rho)
    G4, D1 = rdms(rho, a, sec, r)
    y = mod.cols_from_tensors(G4, D1)
    G4b, D1b = mod.tensors_from_cols(y)
    print('orbit reconstruction err', np.abs(G4b - G4).max(), np.abs(D1b - D1).max())
    assert np.abs(G4b - G4).max() < 1e-10 and np.abs(D1b - D1).max() < 1e-10
    res = [abs(sum(v * y[c] for c, v in row.items())) for row in mod.con_rows]
    print('max constraint residual (incl. PH):', max(res), ' rows', len(res))
    assert max(res) < 1e-10
    e = mod.energy_row() @ y
    print('energy from row', e, ' direct', np.trace(rho @ H))
    assert abs(e - np.trace(rho @ H)) < 1e-10
    # free-variable parametrisation reproduces y
    Nf, y0 = mod.N_float()
    z = y[mod.free_cols]
    print('param err', np.abs(y0 + Nf @ z - y).max())
    assert np.abs(y0 + Nf @ z - y).max() < 1e-9
    for name in BLOCKS:
        blk = Block(mod, name, drop_null=False)
        M = blk.rows_value(np.arange(blk.nb), G4, D1)
        evM = np.linalg.eigvalsh((M + M.T) / 2)
        if name == 'G00':
            B = Block(mod, name).reduced_value(0, G4, D1)
            print('G00 w=0 with null vector dropped: dim', B.shape[0], 'min eig', np.linalg.eigvalsh(B)[0])
            assert np.linalg.eigvalsh(B)[0] > 1e-6
        evs = []
        for wch in range(n):
            rows, V = blk.V(wch)
            if len(rows) == 0: continue
            B = blk.reduced_value(wch, G4, D1)
            Gm = (V.T @ V).toarray() / n
            assert np.abs(B - B.T).max() < 1e-10
            assert np.abs(B - (V.T @ M @ V) / n).max() < 1e-10
            evs += list(sla.eigh(B, Gm, eigvals_only=True))
            # label (linear map) version agrees
            Lr, nr = blk.reduced_label(wch)
            Bl = (Lr.T @ y).reshape(nr, nr)
            assert np.abs(Bl - B).max() < 1e-10, np.abs(Bl - B).max()
        evs = np.sort(evs)
        nd = len(evM) - len(evs)
        print('%-6s full dim %4d reduced total %4d  spectra diff %.2e  (dropped %d, smallest full eig %.2e)' %
              (name, len(evM), len(evs), np.abs(evM[nd:] - evs).max(), nd, evM[0]))
        assert np.abs(evM[nd:] - evs).max() < 1e-9
    # mixed state columns are exact and satisfy constraints
    ym = mod.mixed_state_cols()
    for row in mod.con_rows:
        assert sum(v * ym[c] for c, v in row.items()) == 0
    print('mixed state satisfies all rows exactly')

run(int(sys.argv[1]) if len(sys.argv) > 1 else 2)
print('ALL OK')
