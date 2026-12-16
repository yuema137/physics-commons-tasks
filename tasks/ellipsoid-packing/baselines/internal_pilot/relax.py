"""Independent floating-point relaxation of periodic ellipsoid packings (internal pilot tool).

Not derived from the task's checker. Overlap constraint: Perram-Wertheim
F(lam) = lam(1-lam) r^T [(1-lam) S_i + lam S_j]^{-1} r, interiors disjoint iff max F >= 1.
Maximises density N*V/|det B| over the lattice B (9 dof), fractional centres (particle 0 fixed)
and rotations (particle 0 fixed) with scipy SLSQP and finite-difference Jacobians.
"""
import numpy as np
from scipy.optimize import minimize
from scipy.spatial.transform import Rotation


def fmax(r, Si, Sj, iters=60, grid=33):
    """Vectorised max over lam in [0,1] of the PW function (concave): grid then golden section."""
    def F(lam):
        C = (1 - lam)[:, None, None] * Si + lam[:, None, None] * Sj
        x = np.linalg.solve(C, r[:, :, None])[:, :, 0]
        return lam * (1 - lam) * np.einsum('pi,pi->p', r, x)
    P = r.shape[0]
    ls = np.linspace(0, 1, grid)
    vals = np.stack([F(np.full(P, l)) for l in ls], axis=1)
    k = vals.argmax(axis=1)
    lo = ls[np.clip(k - 1, 0, grid - 1)]
    hi = ls[np.clip(k + 1, 0, grid - 1)]
    g = (np.sqrt(5) - 1) / 2
    for _ in range(iters):
        a = hi - g * (hi - lo)
        b = lo + g * (hi - lo)
        m = F(a) < F(b)
        lo = np.where(m, a, lo)
        hi = np.where(m, hi, b)
    return F((lo + hi) / 2)


class Packing:
    def __init__(self, sq, B, U, R):
        self.sq = np.array(sq, float)
        self.D = np.diag(self.sq)
        self.B0 = np.array(B, float)          # rows = lattice vectors
        self.U0 = np.array(U, float)          # fractional centres (N,3)
        self.R0 = np.array(R, float)          # (N,3,3), columns = body axes
        self.N = len(U)
        self.vol1 = 4.0 / 3.0 * np.pi * np.sqrt(np.prod(self.sq))

    def unpack(self, x):
        N = self.N
        B = x[:9].reshape(3, 3)
        U = np.vstack([self.U0[:1], self.U0[1:] + x[9:9 + 3 * (N - 1)].reshape(N - 1, 3)])
        w = np.vstack([np.zeros(3), x[9 + 3 * (N - 1):].reshape(N - 1, 3)])
        R = Rotation.from_rotvec(w).as_matrix() @ self.R0
        return B, U, R

    def x0(self):
        return np.concatenate([self.B0.ravel(), np.zeros(3 * (self.N - 1)), np.zeros(3 * (self.N - 1))])

    def neighbours(self, x, cut=1.25):
        B, U, R = self.unpack(x)
        reach = 2 * np.sqrt(self.sq.max()) * cut
        Binv = np.linalg.inv(B)
        nmax = [int(np.ceil(reach * np.linalg.norm(Binv[:, k]))) + 1 for k in range(3)]
        shifts = np.array([(a, b, c) for a in range(-nmax[0], nmax[0] + 1)
                           for b in range(-nmax[1], nmax[1] + 1) for c in range(-nmax[2], nmax[2] + 1)])
        I, J, S = [], [], []
        for i in range(self.N):
            for j in range(i, self.N):
                d = (U[j] - U[i])[None, :] + shifts
                r = d @ B
                ok = np.linalg.norm(r, axis=1) < reach
                for s, o in zip(shifts, ok):
                    if not o:
                        continue
                    if i == j and (tuple(s) <= (0, 0, 0)):
                        continue
                    I.append(i); J.append(j); S.append(s)
        self.I, self.J, self.S = np.array(I, int), np.array(J, int), np.array(S, float).reshape(-1, 3)

    def cons(self, x):
        B, U, R = self.unpack(x)
        S = R @ self.D @ np.transpose(R, (0, 2, 1))
        r = (U[self.J] - U[self.I] + self.S) @ B
        return fmax(r, S[self.I], S[self.J]) - 1.0

    def density(self, x):
        B, _, _ = self.unpack(x)
        return self.N * self.vol1 / abs(np.linalg.det(B))

    def relax(self, rounds=6, maxiter=400, verbose=False):
        x = self.x0()
        sign = np.sign(np.linalg.det(self.B0))
        step = 0.1
        for k in range(rounds):
            self.neighbours(x)
            bounds = [(v - step, v + step) for v in x]
            res = minimize(lambda y: sign * np.linalg.det(y[:9].reshape(3, 3)) / abs(np.linalg.det(self.B0)), x,
                           method='SLSQP', constraints=[{'type': 'ineq', 'fun': self.cons}],
                           bounds=bounds, options={'maxiter': maxiter, 'ftol': 1e-15})
            ok = np.all(np.isfinite(res.x)) and sign * np.linalg.det(res.x[:9].reshape(3, 3)) > 0
            if ok:
                self.neighbours(res.x)
                ok = len(self.I) > 0 and self.cons(res.x).min() > -1e-9
            if ok:
                x = res.x
            else:
                step /= 4
                self.neighbours(x)
            if verbose:
                print('round', k, res.message, 'density', self.density(x), 'min con', self.cons(x).min(),
                      'pairs', len(self.I))
        return x
