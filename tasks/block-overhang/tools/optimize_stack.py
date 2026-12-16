"""Local overhang optimisation with a fixed combinatorial structure (development tool).

Not part of the verifier. Needs numpy and scipy (HiGHS). Given approximate block
positions (e.g. read from a published figure), it keeps the contact structure
(which block rests on which, left/right order, table contacts) and runs an
l1-penalty sequential linear programme with a trust region on the bilinear
balance equations, maximising the x-coordinate of the principal block.

All endpoint forces are kept >= tau (a strictly "stable" stack in the sense of
Paterson-Zwick Sec. 6), so that rounding the positions to rationals afterwards
cannot destroy balance. The rational stack is then checked by the exact verifier;
nothing produced here is trusted.
"""
import json
import sys
from fractions import Fraction as Q

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def structure(xs, levels, contact_tol=1e-3, order_tol=1e-3):
    n = len(xs)
    contacts = []  # (u, l, s) l = -1 table; s = +1 if x_u >= x_l (a = x_u, b = x_l + 1)
    for u in range(n):
        if levels[u] == 0:
            if xs[u] < 0:
                contacts.append((u, -1, 0))
            continue
        for l in range(n):
            if levels[l] == levels[u] - 1 and abs(xs[u] - xs[l]) < 1 - contact_tol:
                d = xs[u] - xs[l]
                s = 1 if d > order_tol else (-1 if d < -order_tol else 0)
                contacts.append((u, l, s))
    rows = {}
    for i in range(n):
        rows.setdefault(levels[i], []).append(i)
    neighbours = []
    for lev, r in rows.items():
        r.sort(key=lambda i: xs[i])
        neighbours += list(zip(r, r[1:]))
    return contacts, neighbours


def endpoints(c, x):
    """Return the contact interval endpoints as affine forms {var: coef, 'c': const}."""
    u, l, s = c
    if l == -1:
        a = {u: 1.0}
        b = {u: 1.0, 'c': 1.0} if x[u] + 1 <= 0 else {'c': 0.0}
        return a, b
    if s >= 0:
        return {u: 1.0}, {l: 1.0, 'c': 1.0}
    return {l: 1.0}, {u: 1.0, 'c': 1.0}


def val(form, x):
    return sum((x[k] * v for k, v in form.items() if k != 'c'), form.get('c', 0.0))


def residuals(x, f, contacts, n):
    F = -np.ones(n)
    M = -(x + 0.5)
    for k, c in enumerate(contacts):
        u, l, s = c
        a, b = endpoints(c, x)
        pa, pb = val(a, x), val(b, x)
        for p, fv in ((pa, f[2 * k]), (pb, f[2 * k + 1])):
            F[u] += fv
            M[u] += p * fv
            if l != -1:
                F[l] -= fv
                M[l] -= p * fv
    return F, M


def slp(xs, levels, principal, tau=1e-9, iters=400, mu=1e3, rho=1e-2, verbose=False, fixed=()):
    xs = np.array(xs, float)
    n = len(xs)
    contacts, neighbours = structure(xs, levels)
    m = len(contacts)
    x = xs.copy()
    f = np.full(2 * m, 0.5)

    def merit(x, f):
        F, M = residuals(x, f, contacts, n)
        return x[principal] - mu * (np.abs(F).sum() + np.abs(M).sum())

    # variables: dx (n), f (2m), sp/sm for F rows (n each), sp/sm for M rows (n each)
    nv = n + 2 * m + 4 * n
    for it in range(iters):
        A = lil_matrix((2 * n, nv))
        rhs = np.zeros(2 * n)
        for k, c in enumerate(contacts):
            u, l, s = c
            a, b = endpoints(c, x)
            for form, j in ((a, 2 * k), (b, 2 * k + 1)):
                p = val(form, x)
                for blk, sg in ((u, 1.0), (l, -1.0)):
                    if blk == -1:
                        continue
                    A[2 * blk, n + j] += sg
                    # p*f linearised in (dx, f): p f + f_bar dp
                    A[2 * blk + 1, n + j] += sg * p
                    for var, coef in form.items():
                        if var != 'c':
                            A[2 * blk + 1, var] += sg * coef * f[j]
        for i in range(n):
            rhs[2 * i] = 1.0
            rhs[2 * i + 1] = x[i] + 0.5
            A[2 * i + 1, i] += -1.0
            base = n + 2 * m
            A[2 * i, base + i] = 1; A[2 * i, base + n + i] = -1
            A[2 * i + 1, base + 2 * n + i] = 1; A[2 * i + 1, base + 3 * n + i] = -1
        # rhs for linearisation: the constant part -p_bar f_bar is cancelled because
        # the dx formulation uses p(x_bar + dx) = p_bar + dp: p f ~ p_bar f + f_bar dp.
        cost = np.zeros(nv)
        cost[principal] = -1.0
        cost[n + 2 * m:] = mu
        # inequality constraints on dx (geometry, linear in x)
        G, h = [], []
        def ineq(coefs, bound):  # sum coef*(x+dx) >= bound  ->  -sum coef dx <= sum coef x - bound
            row = np.zeros(nv)
            const = 0.0
            for var, cf in coefs.items():
                row[var] -= cf
                const += cf * x[var]
            G.append(row); h.append(const - bound)
        for i, j in neighbours:
            ineq({j: 1.0, i: -1.0}, 1.0)
        for (u, l, s) in contacts:
            if l == -1:
                ineq({u: -1.0}, 1e-9)
                if x[u] + 1 > 0:
                    ineq({u: 1.0}, -1.0 + 1e-9)
                else:
                    ineq({u: -1.0}, 1.0)
                continue
            if s > 0:
                ineq({u: 1.0, l: -1.0}, 0.0); ineq({u: -1.0, l: 1.0}, -1.0 + 1e-6)
            elif s < 0:
                ineq({u: -1.0, l: 1.0}, 0.0); ineq({u: 1.0, l: -1.0}, -1.0 + 1e-6)
            else:
                ineq({u: 1.0, l: -1.0}, 0.0); ineq({u: -1.0, l: 1.0}, 0.0)
        bounds = [(-rho, rho)] * n + [(tau, None)] * (2 * m) + [(0, None)] * (4 * n)
        for i in fixed:
            bounds[i] = (0, 0)
        res = linprog(cost, A_ub=np.array(G) if G else None, b_ub=np.array(h) if h else None,
                      A_eq=A.tocsr(), b_eq=rhs, bounds=bounds, method='highs')
        if res.status != 0:
            rho /= 2
            if rho < 1e-15:
                break
            continue
        dx = res.x[:n]
        fn = res.x[n:n + 2 * m]
        old = merit(x, f)
        new = merit(x + dx, fn)
        pred = -(res.fun) - (-x[principal] * 0 + 0)  # unused, keep simple acceptance test
        if new >= old - 1e-15:
            x = x + dx
            f = fn
            if np.abs(dx).max() < 0.5 * rho:
                rho = max(rho / 2, 1e-15)
            else:
                rho = min(rho * 2, 0.1)
        else:
            rho /= 4
        F, M = residuals(x, f, contacts, n)
        if verbose and it % 20 == 0:
            print(it, x[principal] + 1, np.abs(F).max(), np.abs(M).max(), rho, file=sys.stderr)
        if rho < 1e-14 and np.abs(M).max() < 1e-12:
            break
    F, M = residuals(x, f, contacts, n)
    return x, f, contacts, float(np.abs(F).max()), float(np.abs(M).max())


def to_rational(x, den=10**12, principal=None, back=0):
    return [Q(round(v * den), den) for v in x]


if __name__ == '__main__':
    src = json.load(open(sys.argv[1]))
    key = sys.argv[2]
    rec = src[key]
    xs = [b['x'] for b in rec['blocks']]
    lv = [b['level'] for b in rec['blocks']]
    p = max(range(len(xs)), key=lambda i: (xs[i], -lv[i]))
    x, f, c, eF, eM = slp(xs, lv, p, verbose=True)
    print(key, 'overhang', repr(x[p] + 1), 'resF', eF, 'resM', eM)


def nlp(xs, levels, principal, tau=1e-9, x0=None, f0=None, contacts=None, neighbours=None,
        maxiter=2000, ftol=1e-15, order_tol=1e-3):
    """Full nonlinear local optimisation (SLSQP) of positions and endpoint forces."""
    from scipy.optimize import minimize
    xs = np.array(xs, float)
    n = len(xs)
    if contacts is None:
        contacts, neighbours = structure(xs, levels, order_tol=order_tol)
    m = len(contacts)
    x_init = xs if x0 is None else np.array(x0, float)
    if f0 is None:
        # forces from an LP at the initial positions (min infeasibility)
        f0 = np.full(2 * m, 0.5)
    z0 = np.concatenate([x_init, f0])
    forms = []
    for c in contacts:
        forms.append(endpoints(c, xs))

    def eq(z):
        x, f = z[:n], z[n:]
        F, M = np.full(n, -1.0), -(x + 0.5)
        for k, c in enumerate(contacts):
            u, l, s = c
            for form, j in ((forms[k][0], 2 * k), (forms[k][1], 2 * k + 1)):
                p = val(form, x)
                F[u] += f[j]; M[u] += p * f[j]
                if l != -1:
                    F[l] -= f[j]; M[l] -= p * f[j]
        return np.concatenate([F, M])

    def eq_jac(z):
        x, f = z[:n], z[n:]
        J = np.zeros((2 * n, n + 2 * m))
        for i in range(n):
            J[n + i, i] -= 1.0
        for k, c in enumerate(contacts):
            u, l, s = c
            for form, j in ((forms[k][0], 2 * k), (forms[k][1], 2 * k + 1)):
                p = val(form, x)
                for blk, sg in ((u, 1.0), (l, -1.0)):
                    if blk == -1:
                        continue
                    J[blk, n + j] += sg
                    J[n + blk, n + j] += sg * p
                    for var, cf in form.items():
                        if var != 'c':
                            J[n + blk, var] += sg * cf * f[j]
        return J

    G, h = [], []
    def ineq(coefs, bound):
        row = np.zeros(n + 2 * m)
        for var, cf in coefs.items():
            row[var] += cf
        G.append(row); h.append(bound)
    for i, j in neighbours:
        ineq({j: 1.0, i: -1.0}, 1.0)
    for (u, l, s) in contacts:
        if l == -1:
            ineq({u: -1.0}, 1e-9)
            if xs[u] + 1 > 0:
                ineq({u: 1.0}, -1.0 + 1e-9)
            else:
                ineq({u: -1.0}, 1.0)
            continue
        if s > 0:
            ineq({u: 1.0, l: -1.0}, 0.0); ineq({u: -1.0, l: 1.0}, -1.0 + 1e-6)
        elif s < 0:
            ineq({u: -1.0, l: 1.0}, 0.0); ineq({u: 1.0, l: -1.0}, -1.0 + 1e-6)
        else:
            ineq({u: 1.0, l: -1.0}, 0.0); ineq({u: -1.0, l: 1.0}, 0.0)
    G = np.array(G); h = np.array(h)
    cons = [{'type': 'eq', 'fun': eq, 'jac': eq_jac},
            {'type': 'ineq', 'fun': lambda z: G @ z - h, 'jac': lambda z: G}]
    bounds = [(None, None)] * n + [(tau, None)] * (2 * m)
    obj = np.zeros(n + 2 * m); obj[principal] = -1.0
    res = minimize(lambda z: -z[principal], z0, jac=lambda z: obj, constraints=cons,
                   bounds=bounds, method='SLSQP', options={'maxiter': maxiter, 'ftol': ftol})
    z = res.x
    r = eq(z)
    return z[:n], z[n:], contacts, float(np.abs(r).max()), res
