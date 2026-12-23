"""Assemble the symmetry-reduced SDP and solve it with a dense primal-dual interior-point method (float64).

    minimise  h0 + h.z   subject to   S_k(z) = C_k + sum_i z_i A_{k,i}  >= 0   for every reduced block k.
    dual:     maximise h0 - sum_k <C_k, X_k>   s.t.  sum_k <A_{k,i}, X_k> = h_i,  X_k >= 0.

The floating-point output of this file is NOT a certificate; see make_certs.py and verify.py.
"""
import sys, time, pickle
import numpy as np
import scipy.linalg as sla
import scipy.sparse as sp
from v2rdm import Model, Block, BLOCKS, char_reps


def build_labels(model, names=None, chars=None, log=print):
    """Exact integer linear maps: list of (name, w, nr, Lr) with Lr CSR (ncol x nr*nr)."""
    names = list(BLOCKS) if names is None else names
    chars = char_reps(model.d) if chars is None else chars
    out = []
    for name in names:
        t0 = time.time()
        blk = Block(model, name)
        Lall = blk.rows_label(blk.reps)
        nra = len(blk.reps)
        pos = {a: i for i, a in enumerate(blk.reps)}
        for w in chars:
            rows, V = blk.V(w)
            nr = len(rows)
            if nr == 0:
                continue
            sel = np.array([pos[a] for a in rows])
            ridx = (np.arange(model.ncol)[:, None] * nra + sel[None, :]).reshape(-1)
            Lr, nr2 = blk.reduced_label(w, L=Lall[ridx])
            assert nr2 == nr
            out.append((name, w, nr, Lr))
        log('  block %-6s built in %.1fs' % (name, time.time() - t0))
    return out


def assemble(model, labels):
    Nf, y0 = model.N_float()
    h_full = model.energy_row().astype(float)
    h0 = h_full @ y0
    h = h_full @ Nf
    blocks = []
    for name, w, nr, Lr in labels:
        C = np.asarray(Lr.T @ y0).reshape(nr, nr)
        A = np.asarray((Lr.T @ Nf).T).reshape(model.m, nr, nr)
        C = (C + C.T) / 2
        A = (A + A.transpose(0, 2, 1)) / 2
        blocks.append(dict(name=name, w=w, n=nr, C=C, A=np.ascontiguousarray(A)))
    return h0, h, blocks


def _chol_inv(M):
    c = sla.cho_factor(M, lower=True)
    return c, sla.cho_solve(c, np.eye(M.shape[0]))


def _max_step(c, dM):
    """largest alpha with M + alpha dM >= 0, M = L L^T"""
    L = c[0]
    T = sla.solve_triangular(L, dM, lower=True)
    T = sla.solve_triangular(L, T.T, lower=True)
    lam = np.linalg.eigvalsh((T + T.T) / 2)[0]
    return np.inf if lam >= 0 else -1.0 / lam


def solve(h0, h, blocks, z0, tol=1e-9, maxit=200, log=print, x0scale=1.0, gamma=0.95):
    m = len(h)
    z = z0.copy()
    Aflat = [b['A'].reshape(m, -1) for b in blocks]
    S = [b['C'] + np.tensordot(z, b['A'], axes=1) for b in blocks]
    X = [x0scale * np.eye(b['n']) for b in blocks]
    Ntot = sum(b['n'] for b in blocks)
    hist = []
    best = None
    for it in range(maxit):
        t0 = time.time()
        try:
            cS, Sinv = zip(*[_chol_inv(s) for s in S])
            cX = [sla.cho_factor(x, lower=True) for x in X]
        except np.linalg.LinAlgError:
            log('cholesky failed; stopping')
            break
        mu = sum(np.sum(x * s) for x, s in zip(X, S)) / Ntot
        pobj = h0 + h @ z
        dobj = h0 - sum(np.sum(b['C'] * x) for b, x in zip(blocks, X))
        rp = h - sum(Af @ x.reshape(-1) for Af, x in zip(Aflat, X))
        pinf = np.abs(rp).max() / (1 + np.abs(h).max())
        gap = Ntot * mu
        hist.append((it, pobj, dobj, gap, pinf))
        log('it %3d  pobj %.12f  dobj %.12f  <X,S> %.3e  pinf %.2e' % (it, pobj, dobj, gap, pinf), end='')
        best = dict(z=z.copy(), X=[x.copy() for x in X], pobj=pobj, dobj=dobj, gap=gap, pinf=pinf, hist=hist)
        if gap < tol * (1 + abs(pobj)) and pinf < tol:
            log('\nconverged')
            break
        B = np.zeros((m, m))
        g = np.zeros(m)
        for k, b in enumerate(blocks):
            W = np.matmul(np.matmul(X[k], b['A']), Sinv[k])           # X A_j S^-1
            B += Aflat[k] @ W.transpose(0, 2, 1).reshape(m, -1).T
            g += Aflat[k] @ Sinv[k].reshape(-1)
        B = (B + B.T) / 2
        try:
            cB = sla.cho_factor(B, lower=True)
        except np.linalg.LinAlgError:
            log('\nSchur cholesky failed; stopping')
            break

        def direction(sigma, corr):
            rhs = sigma * mu * g - h
            if corr is not None:
                for k in range(len(blocks)):
                    rhs = rhs - Aflat[k] @ corr[k].reshape(-1)
            dz = sla.cho_solve(cB, rhs)
            dz = dz + sla.cho_solve(cB, rhs - B @ dz)                 # one step of refinement
            dS = [np.tensordot(dz, b['A'], axes=1) for b in blocks]
            dX = []
            for k in range(len(blocks)):
                T = sigma * mu * Sinv[k] - X[k] - X[k] @ dS[k] @ Sinv[k]
                if corr is not None:
                    T = T - corr[k]
                dX.append((T + T.T) / 2)
            return dz, dS, dX

        dz, dS, dX = direction(0.0, None)
        aS = min(1.0, gamma * min(_max_step(cS[k], dS[k]) for k in range(len(blocks))))
        aX = min(1.0, gamma * min(_max_step(cX[k], dX[k]) for k in range(len(blocks))))
        mu_aff = sum(np.sum((X[k] + aX * dX[k]) * (S[k] + aS * dS[k])) for k in range(len(blocks))) / Ntot
        sigma = min(1.0, max(1e-4, (mu_aff / mu) ** 3)) if mu_aff > 0 else 0.1
        corr = []
        for k in range(len(blocks)):
            T = dX[k] @ dS[k] @ Sinv[k]
            corr.append((T + T.T) / 2)
        dz, dS, dX = direction(sigma, corr)
        aS = min(1.0, gamma * min(_max_step(cS[k], dS[k]) for k in range(len(blocks))))
        aX = min(1.0, gamma * min(_max_step(cX[k], dX[k]) for k in range(len(blocks))))
        z = z + aS * dz
        S = [b['C'] + np.tensordot(z, b['A'], axes=1) for b in blocks]
        X = [X[k] + aX * dX[k] for k in range(len(blocks))]
        log('  sig %.1e aS %.3f aX %.3f  (%.1fs)' % (sigma, aS, aX, time.time() - t0))
        if max(aS, aX) < 1e-6:
            log('stalled')
            break
    return best


if __name__ == '__main__':
    d = int(sys.argv[1])
    use_ph = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    names = sys.argv[3].split(',') if len(sys.argv) > 3 and sys.argv[3] != 'all' else None
    tag = sys.argv[4] if len(sys.argv) > 4 else ('d%d_ph%d' % (d, use_ph))
    tol = float(sys.argv[5]) if len(sys.argv) > 5 else 1e-9
    model = Model(d, use_ph=bool(use_ph))
    if names is None and d == 2:
        names = [x for x in BLOCKS if x != 'T1aaa']
    labels = build_labels(model, names)
    h0, h, blocks = assemble(model, labels)
    print('m = %d, blocks: %s' % (model.m, [(b['name'], b['w'], b['n']) for b in blocks]))
    ymix = model.mixed_state_cols()
    z0 = np.array([float(ymix[c]) for c in model.free_cols])
    for b in blocks:
        ev = np.linalg.eigvalsh(b['C'] + np.tensordot(z0, b['A'], axes=1))
        assert ev[0] > 1e-9, (b['name'], b['w'], ev[0])
    print('mixed state strictly feasible; energy', h0 + h @ z0)
    res = solve(h0, h, blocks, z0, tol=tol)
    print('RESULT pobj %.12f dobj %.12f gap %.3e pinf %.2e' % (res['pobj'], res['dobj'], res['gap'], res['pinf']))
    import os
    os.makedirs('out', exist_ok=True)
    with open('out/sol_%s.pkl' % tag, 'wb') as f:
        pickle.dump(dict(d=d, use_ph=use_ph, names=names, z=res['z'], X=res['X'],
                         blocks=[(b['name'], b['w'], b['n']) for b in blocks],
                         pobj=res['pobj'], dobj=res['dobj'], hist=res['hist']), f)
