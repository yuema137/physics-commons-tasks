"""Sparse sequential-LP polish with a force margin, then exact certification (development tool).

Usage:
  python3 -I tools/slp_polish.py IN.json OUT_stack.json [--pad N] [--tau T] [--iters K]

IN.json is either a stack.json ({"blocks": [[x, level], ...]}) or {"x": [...], "lev": [...]}.
The contact structure is read from the input (contacts with overlap > 1e-7, left/right
order of each contact, same-level order, table contacts) and kept fixed. Each SLP step
solves a sparse LP (HiGHS) in (dx, f, slacks): force balance exactly, moment balance
linearised, every endpoint force >= tau, trust region on dx, maximise the principal
block's x minus an l1 penalty on the residuals.

After convergence, positions are rounded to denominator 10^12, same-level pairs closer
than 1e-9 to touching are snapped to exact touching, and an exact certificate is sought
(HiGHS vertex + exact re-solve on its support, as in exact_forces.py). If that fails,
the principal block is pulled back in steps. The verifier re-checks the output.
"""
import argparse
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'verifier'))
import check  # noqa: E402
from exact_forces import exact_solve  # noqa: E402


def load(path):
    d = json.loads(Path(path).read_text())
    if 'blocks' in d:
        x = [float(Q(b[0])) for b in d['blocks']]
        lev = [int(b[1]) for b in d['blocks']]
    else:
        x, lev = list(map(float, d['x'])), list(map(int, d['lev']))
    return np.array(x), lev


def structure(x, lev, ctol=1e-7):
    n = len(x)
    by = {}
    for i in range(n):
        by.setdefault(lev[i], []).append(i)
    for l in by:
        by[l].sort(key=lambda i: x[i])
    cons = []                     # (u, l, s): s=+1 if x_u >= x_l ; l=-1 table
    for i in range(n):
        if lev[i] == 0:
            if x[i] < 0:
                cons.append((i, -1, 0))
            continue
        for j in by.get(lev[i] - 1, []):
            d = x[i] - x[j]
            if abs(d) < 1 - ctol:
                cons.append((i, j, 1 if d >= 0 else -1))
    neigh = [(a, b) for l in by for a, b in zip(by[l], by[l][1:])]
    return cons, neigh


def ends(c, x):
    """Endpoints as (dict var->coef, const)."""
    u, l, s = c
    if l == -1:
        return ({u: 1.0}, 0.0), (({u: 1.0}, 1.0) if x[u] + 1 <= 0 else ({}, 0.0))
    if s > 0:
        return ({u: 1.0}, 0.0), ({l: 1.0}, 1.0)
    return ({l: 1.0}, 0.0), ({u: 1.0}, 1.0)


def val(e, x):
    return sum(x[k] * v for k, v in e[0].items()) + e[1]


def residuals(x, f, cons, forms, n):
    F = -np.ones(n)
    M = -(x + 0.5)
    for k, (u, l, s) in enumerate(cons):
        for e, j in ((forms[k][0], 2 * k), (forms[k][1], 2 * k + 1)):
            p = val(e, x)
            F[u] += f[j]; M[u] += p * f[j]
            if l != -1:
                F[l] -= f[j]; M[l] -= p * f[j]
    return F, M


def slp(x, lev, cons, neigh, target, tau, iters=300, rho=0.02, mu=1e3, verbose=True):
    n, m = len(x), len(cons)
    forms = [ends(c, x) for c in cons]
    f = np.full(2 * m, 0.5)
    nv = n + 2 * m + 4 * n
    S0 = n + 2 * m

    def merit(x, f):
        F, M = residuals(x, f, cons, forms, n)
        return x[target] - mu * (np.abs(F).sum() + np.abs(M).sum())

    for it in range(iters):
        R, C, V = [], [], []
        b = np.zeros(2 * n)
        for k, (u, l, s) in enumerate(cons):
            for e, j in ((forms[k][0], 2 * k), (forms[k][1], 2 * k + 1)):
                p = val(e, x)
                for blk, sg in ((u, 1.0), (l, -1.0)):
                    if blk == -1:
                        continue
                    R += [blk, n + blk]; C += [n + j, n + j]; V += [sg, sg * p]
                    for var, cf in e[0].items():
                        R.append(n + blk); C.append(var); V.append(sg * cf * f[j])
        for i in range(n):
            b[i] = 1.0
            b[n + i] = x[i] + 0.5
            R += [n + i, i, i, n + i, n + i]
            C += [i, S0 + i, S0 + n + i, S0 + 2 * n + i, S0 + 3 * n + i]
            V += [-1.0, 1.0, -1.0, 1.0, -1.0]
        Aeq = coo_matrix((V, (R, C)), shape=(2 * n, nv)).tocsr()
        GR, GC, GV, h = [], [], [], []
        r = 0

        def ineq(coefs, bound):     # sum coef*(x+dx) >= bound
            nonlocal r
            const = 0.0
            for var, cf in coefs.items():
                GR.append(r); GC.append(var); GV.append(-cf)
                const += cf * x[var]
            h.append(const - bound)
            r += 1
        for i, j in neigh:
            ineq({j: 1.0, i: -1.0}, 1.0)
        for (u, l, s) in cons:
            if l == -1:
                ineq({u: -1.0}, 1e-9)
                if x[u] + 1 > 0:
                    ineq({u: 1.0}, -1.0 + 1e-9)
                else:
                    ineq({u: -1.0}, 1.0)
                continue
            if s > 0:
                ineq({u: 1.0, l: -1.0}, 0.0); ineq({u: -1.0, l: 1.0}, -1.0 + 1e-6)
            else:
                ineq({u: -1.0, l: 1.0}, 0.0); ineq({u: 1.0, l: -1.0}, -1.0 + 1e-6)
        G = coo_matrix((GV, (GR, GC)), shape=(r, nv)).tocsr()
        cost = np.zeros(nv); cost[target] = -1.0; cost[S0:] = mu
        bounds = [(-rho, rho)] * n + [(tau, None)] * (2 * m) + [(0, None)] * (4 * n)
        res = linprog(cost, A_ub=G, b_ub=np.array(h), A_eq=Aeq, b_eq=b, bounds=bounds,
                      method='highs', options={'primal_feasibility_tolerance': 1e-10,
                                               'dual_feasibility_tolerance': 1e-10})
        if res.status != 0:
            rho /= 2
            if rho < 1e-14:
                break
            continue
        dx, fn = res.x[:n], res.x[n:n + 2 * m]
        if merit(x + dx, fn) >= merit(x, f) - 1e-14:
            x, f = x + dx, fn
            rho = max(rho / 2, 1e-14) if np.abs(dx).max() < 0.5 * rho else min(2 * rho, 0.05)
        else:
            rho /= 4
            if rho < 1e-14:
                break
        F, M = residuals(x, f, cons, forms, n)
        err = max(np.abs(F).max(), np.abs(M).max())
        if verbose and it % 10 == 0:
            print(it, 'overhang', x[target] + 1, 'resid', err, 'rho', rho, flush=True)
        if rho < 1e-12 and err < 1e-11:
            break
    F, M = residuals(x, f, cons, forms, n)
    return x, f, max(np.abs(F).max(), np.abs(M).max())


def finalize(x, lev, target, pad, tau, den=10 ** 12):
    for back in [0, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6]:
        xs = [Q(round(v * den), den) for v in x]
        xs[target] -= Q(back).limit_denominator(den)
        by = {}
        for i, l in enumerate(lev):
            by.setdefault(l, []).append(i)
        for l, idx in by.items():
            idx.sort(key=lambda i: xs[i])
            if l == lev[target]:           # pulling the target back pushes left neighbours left
                p = idx.index(target)
                for a_ in range(p - 1, -1, -1):
                    i, j = idx[a_], idx[a_ + 1]
                    if xs[j] - xs[i] < 1:
                        xs[i] = xs[j] - 1
            for i, j in zip(idx, idx[1:]):
                if xs[j] - xs[i] < 1:
                    if xs[j] - xs[i] < 1 - Q(1, 10 ** 9):
                        raise ValueError('overlap larger than snapping tolerance')
                    xs[j] = xs[i] + 1          # snap to exact side-by-side touching
        blocks = [(a, l) for a, l in zip(xs, lev)]
        k = 0
        while len(blocks) < pad:
            blocks.append((Q(-300) - Q(3, 2) * k, 0)); k += 1
        try:
            contacts = check.contacts_of(blocks)
        except check.Invalid as e:
            print('back', back, 'geometry:', e); continue
        nb = len(blocks)
        cols, rhs = check.equilibrium_rows(nb, blocks, contacts)
        data, ri, ci = [], [], []
        for j, col in enumerate(cols):
            for rr, a in col.items():
                data.append(float(a)); ri.append(rr); ci.append(j)
        A = coo_matrix((data, (ri, ci)), shape=(2 * nb, len(cols))).tocsr()
        # every force >= tau/2: interior solution, so the exact re-solve keeps all signs
        res = linprog(np.zeros(len(cols)), A_eq=A, b_eq=np.array([float(v) for v in rhs]),
                      bounds=[(tau / 2, None)] * len(cols), method='highs-ds')
        if res.status != 0:
            res = linprog(np.zeros(len(cols)), A_eq=A, b_eq=np.array([float(v) for v in rhs]),
                          bounds=[(0, None)] * len(cols), method='highs-ds')
            if res.status != 0:
                print('back', back, 'float LP infeasible'); continue
        support = [j for j in range(len(cols)) if res.x[j] > 0]
        try:
            fx = exact_solve(cols, rhs, support, res.x)
        except ValueError as e:
            print('back', back, 'exact solve:', e); continue
        vals = [fx.get(j, Q(0)) for j in range(len(cols))]
        if min(vals) < 0:
            print('back', back, 'negative exact force'); continue
        forces = [[u, low, str(vals[2 * k]), str(vals[2 * k + 1])]
                  for k, (u, low, a, b) in enumerate(contacts) if vals[2 * k] or vals[2 * k + 1]]
        return blocks, forces, back
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('inp'); ap.add_argument('out')
    ap.add_argument('--pad', type=int, default=0)
    ap.add_argument('--tau', type=float, default=1e-9)
    ap.add_argument('--iters', type=int, default=300)
    ap.add_argument('--comment', default='')
    ap.add_argument('--save-float', default=None)
    a = ap.parse_args()
    x, lev = load(a.inp)
    nonpad = [i for i in range(len(x)) if not (lev[i] == 0 and x[i] < -50)]
    x = x[nonpad]; lev = [lev[i] for i in nonpad]
    target = max(range(len(x)), key=lambda i: (x[i], -lev[i]))
    cons, neigh = structure(x, lev)
    print('blocks', len(x), 'contacts', len(cons), 'start overhang', x[target] + 1, flush=True)
    x, f, err = slp(x, lev, cons, neigh, target, a.tau, a.iters)
    print('float result', x[target] + 1, 'residual', err, flush=True)
    if a.save_float:
        Path(a.save_float).write_text(json.dumps({'x': list(map(float, x)), 'lev': lev}))
    out = finalize(x, lev, target, max(a.pad, len(x)), a.tau)
    if out is None:
        print('certification failed'); sys.exit(1)
    blocks, forces, back = out
    doc = {'schema': 1, 'n': len(blocks), 'comment': a.comment, 'blocks': [[str(p), l] for p, l in blocks],
           'forces': forces}
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text(json.dumps(doc, indent=1) + '\n')
    print('certified overhang', float(max(p for p, _ in blocks) + 1), 'back-off', back)


if __name__ == '__main__':
    main()
