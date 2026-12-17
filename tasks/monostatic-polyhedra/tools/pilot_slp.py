#!/usr/bin/env python3
"""Pilot search (task builders): sequential linear programming (SLP) over all
face planes, with every equilibrium condition imposed as a linearised
constraint.  Floating point only; it proposes candidates and is never a
verdict.  Every candidate it writes must be certified with verifier/check.py.

Requires numpy and scipy (not needed by the checker).

Method
------
The body is {x : a_i.x <= b_i}.  For the current planes we build the face
lattice (polar hull), the centroid c and, for every face, edge and vertex,
the signed equilibrium quantities (lengths normalised by the diameter D):

  t(u->w)  = ((a_f x e) . (c - u)) / (|a_f||e| D)  foot inside edge side
  s(u->w)  = (e . (c - u)) / (|e| D)               foot beyond u along e

Target class (1,0,1) with designated stable face f* and apex v*:
  stable face f*       : min_e t      >= m
  every other face f   : -min_e t     >= m      (some edge excludes the foot)
  apex v*              : min_w s(v*->w) >= m
  every other vertex v : -min_w s(v->w) >= m
  every edge           : -min(s(u->w), s(w->u), t(u->w), t(w->u)) >= m
Each line is a min/max of smooth terms.  At each iteration every margin is
linearised at its active term (finite differences over all 4F plane
parameters), and the LP  max m  s.t. linearised margins >= m, |dx|_inf <= r
is solved with HiGHS.  Steps are accepted if the true min-margin improves
(else r is halved).  f* and v* are re-chosen as the face/vertex with the
largest own margin at the start.

usage: pilot_slp.py START.json OUT_DIR [--delete i[,j..]] [--iters N]
                    [--seed S] [--jitter EPS] [--time SECONDS]
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import ConvexHull


def load(path):
    d = json.loads(Path(path).read_text())
    rows = [[float(Fraction(x)) for x in r] for r in d['halfspaces']]
    A = np.array([r[:3] for r in rows])
    b = np.array([r[3] for r in rows])
    s = np.linalg.norm(A, axis=1)
    return A / s[:, None], b / s


def geometry(A, b):
    P = A / b[:, None]
    hull = ConvexHull(P)
    simp = hull.simplices
    eq = hull.equations
    if np.any(eq[:, 3] >= 0):
        raise ValueError('unbounded')
    X = -eq[:, :3] / eq[:, 3:4]
    used = np.unique(simp)
    if len(used) != len(A):
        raise ValueError('redundant plane')
    # faces: plane j -> dual simplices containing j, ordered by angle
    inc = [[] for _ in range(len(A))]
    for k, s in enumerate(simp):
        for j in s:
            inc[j].append(k)
    faces = []
    for j, ks in enumerate(inc):
        Y = X[ks]
        cen = Y.mean(0)
        n = A[j]
        u = np.cross(n, [1.0, 0, 0] if abs(n[0]) < 0.9 else [0, 1.0, 0])
        u /= np.linalg.norm(u)
        w = np.cross(n, u)
        ang = np.arctan2((Y - cen) @ w, (Y - cen) @ u)
        faces.append([ks[i] for i in np.argsort(ang)])
    # centroid by fan tetrahedra from the origin
    vol = 0.0
    mom = np.zeros(3)
    for cyc in faces:
        v0 = X[cyc[0]]
        for i in range(1, len(cyc) - 1):
            v1, v2 = X[cyc[i]], X[cyc[i + 1]]
            d = np.dot(v0, np.cross(v1, v2))
            vol += d
            mom += d * (v0 + v1 + v2)
    c = mom / (4 * vol)
    return X, faces, c


class Comb:
    """Fixed combinatorics (simple polytope) built once from the polar hull."""

    def __init__(self, A, b):
        P = A / b[:, None]
        hull = ConvexHull(P)
        if np.any(hull.equations[:, 3] >= 0):
            raise ValueError('unbounded')
        if len(np.unique(hull.simplices)) != len(A):
            raise ValueError('redundant plane')
        self.tri = np.sort(hull.simplices, axis=1)          # vertex k = planes tri[k]
        X, faces, _ = geometry(A, b)
        self.faces = faces
        U, W, Fj = [], [], []
        T0, T1, T2 = [], [], []
        for j, cyc in enumerate(faces):
            k = len(cyc)
            for i in range(k):
                U.append(cyc[i]); W.append(cyc[(i + 1) % k]); Fj.append(j)
            for i in range(1, k - 1):
                T0.append(cyc[0]); T1.append(cyc[i]); T2.append(cyc[i + 1])
        self.U, self.W, self.Fj = map(np.array, (U, W, Fj))
        self.T = (np.array(T0), np.array(T1), np.array(T2))
        idx = {(u, w): n for n, (u, w) in enumerate(zip(U, W))}
        self.rev = np.array([idx[(w, u)] for u, w in zip(U, W)])
        self.nF, self.nV = len(faces), len(X)
        # per-face and per-vertex grouping of directed edges
        self.face_of = self.Fj
        self.vert_of = self.U
        self.und = np.array([n for n, (u, w) in enumerate(zip(U, W)) if u < w])

    def eval(self, A, b, fstar, vstar):
        M = A[self.tri]                                   # (nV,3,3)
        X = np.linalg.solve(M, b[self.tri][..., None])[..., 0]
        v0, v1, v2 = (X[t] for t in self.T)
        d = np.einsum('ij,ij->i', v0, np.cross(v1, v2))
        c = (d[:, None] * (v0 + v1 + v2)).sum(0) / (4 * d.sum())
        D = np.ptp(X, axis=0).max()
        e = X[self.W] - X[self.U]
        le = np.linalg.norm(e, axis=1)
        m = np.cross(A[self.Fj], e)
        rel = c - X[self.U]
        t = np.einsum('ij,ij->i', m, rel) / (np.linalg.norm(m, axis=1) * D)
        s = np.einsum('ij,ij->i', e, rel) / (le * D)
        self._t, self._s = t, s
        fmin = np.full(self.nF, np.inf)
        np.minimum.at(fmin, self.Fj, t)
        vmin = np.full(self.nV, np.inf)
        np.minimum.at(vmin, self.U, s)
        und = self.und
        r = self.rev[und]
        emarg = -np.minimum.reduce([s[und], s[r], t[und], t[r]])
        fm = -fmin.copy(); fm[fstar] = fmin[fstar]
        vm = -vmin.copy(); vm[vstar] = vmin[vstar]
        ms = np.concatenate([fm, vm, emarg])
        cls = (int((fmin > 0).sum()), int((emarg < 0).sum()), int((vmin > 0).sum()))
        return ms, cls, fmin, vmin


    def terms(self, A, b):
        self.eval(A, b, 0, 0)
        return np.concatenate([self._t, self._s])

    def rows(self, A, b, fstar, vstar):
        """Smooth rows (index into terms vector, sign): each must be >= tau."""
        self.eval(A, b, 0, 0)
        t, s = self._t, self._s
        nE = len(t)
        R = []
        for f in range(self.nF):
            es = np.where(self.Fj == f)[0]
            if f == fstar:
                R += [(e, 1.0) for e in es]
            else:
                R.append((es[np.argmin(t[es])], -1.0))
        for v in range(self.nV):
            es = np.where(self.U == v)[0]
            if v == vstar:
                R += [(nE + e, 1.0) for e in es]
            else:
                R.append((nE + es[np.argmin(s[es])], -1.0))
        for e in self.und:
            r = self.rev[e]
            cand = [(s[e], nE + e), (s[r], nE + r), (t[e], e), (t[r], r)]
            R.append((min(cand)[1], -1.0))
        idx = np.array([i for i, _ in R])
        sg = np.array([g for _, g in R])
        return idx, sg


def margins(A, b, fstar=None, vstar=None):
    C = Comb(A, b)
    if fstar is None or vstar is None:
        _, _, fmin, vmin = C.eval(A, b, 0, 0)
        fstar = int(np.argmax(fmin)) if fstar is None else fstar
        vstar = int(np.argmax(vmin)) if vstar is None else vstar
    ms, cls, _, _ = C.eval(A, b, fstar, vstar)
    return ms, cls, fstar, vstar, C.nV


TAU = 1e-6


def violation(ms):
    return float(np.clip(TAU - ms, 0, None).sum())


def pack(A, b):
    return np.concatenate([A.ravel(), b])


def unpack(x, F):
    A = x[:3 * F].reshape(F, 3)
    b = x[3 * F:]
    return A, b


def write(A, b, out, tag):
    out.mkdir(parents=True, exist_ok=True)
    rows = []
    for a, h in zip(A, b):
        q = [Fraction(float(v)).limit_denominator(10 ** 15) for v in (*a, h)]
        rows.append([str(v) for v in q])
    (out / ('%s.json' % tag)).write_text(json.dumps({'schema': 1, 'halfspaces': rows}))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('start')
    ap.add_argument('out')
    ap.add_argument('--delete', default='')
    ap.add_argument('--iters', type=int, default=200)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--jitter', type=float, default=0.0)
    ap.add_argument('--time', type=float, default=900)
    ap.add_argument('--mode', choices=['l1', 'maxmin'], default='l1')
    args = ap.parse_args()
    t0 = time.time()
    score = (lambda m: m.min()) if args.mode == 'maxmin' else (lambda m: -violation(m))
    A, b = load(args.start)
    if args.delete:
        drop = {int(x) for x in args.delete.split(',')}
        keep = [i for i in range(len(A)) if i not in drop]
        A, b = A[keep], b[keep]
    rng = np.random.default_rng(args.seed)
    if args.jitter:
        A = A + args.jitter * rng.standard_normal(A.shape)
        A /= np.linalg.norm(A, axis=1)[:, None]
    F = len(A)
    out = Path(args.out)
    ms, cls, fs, vs, nV = margins(A, b)
    fs = vs = None
    best = ms.min()
    log = [{'it': 0, 'min_margin': float(best), 'class': cls, 'F': F}]
    r = 1e-5
    x = pack(A, b)
    h = 1e-8
    found = False
    for it in range(1, args.iters + 1):
        if time.time() - t0 > args.time or r < 1e-13:
            break
        try:
            Ac, bc = unpack(x, F)
            C = Comb(Ac, bc)
            if fs is None or it == 1:
                _, _, fmin, vmin = C.eval(Ac, bc, 0, 0)
                fs, vs = int(np.argmax(fmin)), int(np.argmax(vmin))
                vkey = tuple(C.tri[vs])
            else:
                hit = np.where((C.tri == np.array(vkey)).all(axis=1))[0]
                if len(hit) != 1:
                    log.append({'it': it, 'stop': 'apex vertex vanished'})
                    break
                vs = int(hit[0])
            base, cls, _, _ = C.eval(Ac, bc, fs, vs)
        except (ValueError, np.linalg.LinAlgError) as exc:
            log.append({'it': it, 'stop': str(exc)})
            break
        if args.mode == 'maxmin':
            n = len(base)
            J = np.zeros((n, len(x)))
            for k in range(len(x)):
                xp = x.copy()
                xp[k] += h
                J[:, k] = (C.eval(*unpack(xp, F), fs, vs)[0] - base) / h
            lin0 = base
        else:
            idx, sg = C.rows(Ac, bc, fs, vs)
            T0 = C.terms(Ac, bc)
            lin0 = sg * T0[idx]
            n = len(lin0)
            J = np.zeros((n, len(x)))
            for k in range(len(x)):
                xp = x.copy()
                xm = x.copy()
                xp[k] += h
                xm[k] -= h
                J[:, k] = sg * (C.terms(*unpack(xp, F))[idx] - C.terms(*unpack(xm, F))[idx]) / (2 * h)
        nv = len(x)
        if args.mode == 'maxmin':
            # LP: max m  s.t. base + J dx >= m,  |dx| <= r   (variables dx, m)
            cvec = np.zeros(nv + 1)
            cvec[-1] = -1.0
            Aub = np.hstack([-J, np.ones((n, 1))])
            bub = base
            bounds = [(-r, r)] * nv + [(None, None)]
        else:
            # LP: min sum z  s.t. base + J dx + z >= tau, z >= 0, |dx| <= r
            cvec = np.concatenate([np.zeros(nv), np.ones(n)])
            Aub = np.hstack([-J, -np.eye(n)])
            bub = lin0 - TAU
            bounds = [(-r, r)] * nv + [(0, None)] * n
        res = linprog(cvec, A_ub=Aub, b_ub=bub, bounds=bounds, method='highs')
        if res.status != 0:
            r *= 0.5
            continue
        dx = res.x[:nv]
        xn = x + dx
        An, bn = unpack(xn, F)
        nrm = np.linalg.norm(An, axis=1)
        An, bn = An / nrm[:, None], bn / nrm      # same half-spaces, unit normals
        xn = pack(An, bn)
        try:
            Cn = Comb(An, bn)
            if Cn.nF != C.nF:
                raise ValueError('a face vanished')
            hit = np.where((Cn.tri == np.array(vkey)).all(axis=1))[0]
            if len(hit) != 1:
                raise ValueError('apex vanished')
            mn, clsn, _, _ = Cn.eval(An, bn, fs, int(hit[0]))
        except (ValueError, np.linalg.LinAlgError):
            r *= 0.5
            continue
        if score(mn) > score(base):
            x = xn
            r = min(r * 1.5, 1e-3)
            cur = mn.min()
            log.append({'it': it, 'min_margin': float(cur), 'violation': violation(mn), 'class': clsn, 'r': r})
            if cur > 0 and clsn == (1, 0, 1):
                found = True
                write(An, bn, out, 'candidate_F%d' % F)
                if cur > 1e-6:
                    break
        else:
            r *= 0.5
    A, b = unpack(x, F)
    ms, cls, _, _, _ = margins(A, b)
    write(A, b, out, 'final')
    summary = {'start': args.start, 'delete': args.delete, 'F': F, 'final_min_margin': float(ms.min()),
               'final_class_float': cls, 'final_violation': violation(ms), 'mode': args.mode, 'found_101_float': found, 'iterations': len(log) - 1,
               'seconds': round(time.time() - t0, 1), 'trace': log[-5:]}
    (out / 'summary.json').write_text(json.dumps(summary, indent=1))
    print(json.dumps({k: summary[k] for k in ('delete', 'mode', 'F', 'final_min_margin', 'final_violation', 'final_class_float',
                                              'found_101_float', 'iterations', 'seconds')}))


if __name__ == '__main__':
    main()
