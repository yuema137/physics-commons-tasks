"""Round the numerical facially-reduced solution to rationals and project exactly
onto the affine SOS constraints (Peyrl-Parrilo).  Then check W >= 0 exactly via LDL^T.
Usage: python round_project.py dV solfile.npz [denominator]
Writes certificate_<dV>.pkl (exact rationals).
"""
import sys, pickle
from fractions import Fraction as Fr
import numpy as np
import flint
from setup_sos import build, TAG

dV = int(sys.argv[1])
sol = np.load(sys.argv[2])
DEN = int(sys.argv[3]) if len(sys.argv) > 3 else 10**8
bas = pickle.load(open(f"basis_{TAG}{dV}.pkl", "rb"))
Be, Bo, scale = bas["Be"], bas["Bo"], bas["scale"]
B = build(dV, scale=scale)
Me, Mo = B["Me"], B["Mo"]
fr = lambda s: Fr(int(s.p), int(s.q))
Be = [[fr(v) for v in Be.row(i)] for i in range(Be.rows)]
Bo = [[fr(v) for v in Bo.row(i)] for i in range(Bo.rows)]
ne, no = len(Be[0]), len(Bo[0])
nv = len(B["Vmon"])
ute = [(p, q) for p in range(ne) for q in range(p, ne)]
uto = [(p, q) for p in range(no) for q in range(p, no)]
nvar = nv + len(ute) + len(uto)


def pairs(M):
    d = {}
    for a in range(len(M)):
        for b in range(len(M)):
            key = tuple(M[a][s] + M[b][s] for s in range(3))
            d.setdefault(key, []).append((a, b))
    return d


ge, go = pairs(Me), pairs(Mo)
keys = set(B["S0"]) | set(ge) | set(go)
for L in B["Lcols"]:
    keys |= set(L)
keys = sorted(keys)
Arows, bvec = [], []
for k in keys:
    row = [Fr(0)] * nvar
    for j, L in enumerate(B["Lcols"]):
        if k in L:
            row[j] = fr(L[k])  # S = s0 - L c  ->  L c + Gram = s0
    for (Bm, gm, ut, off, n) in ((Be, ge, ute, nv, ne), (Bo, go, uto, nv + len(ute), no)):
        G = [[Fr(0)] * n for _ in range(n)]
        for (a, b) in gm.get(k, []):
            ra, rb = Bm[a], Bm[b]
            for p in range(n):
                if ra[p] == 0:
                    continue
                for q in range(n):
                    if rb[q]:
                        G[p][q] += ra[p] * rb[q]
        for idx, (p, q) in enumerate(ut):
            row[off + idx] = G[p][q] if p == q else G[p][q] + G[q][p]
    Arows.append(row)
    bvec.append(fr(B["S0"].get(k, 0)) if k in B["S0"] else Fr(0))

# numerical point
We, Wo = sol["We"], sol["Wo"]
u0 = list(sol["c"]) + [We[p, q] for (p, q) in ute] + [Wo[p, q] for (p, q) in uto]
u0 = [Fr(round(float(v) * DEN), DEN) for v in u0]

Q_ = lambda v: flint.fmpq(v.numerator, v.denominator)
A = flint.fmpq_mat(len(Arows), nvar, [Q_(v) for r in Arows for v in r])
b = flint.fmpq_mat(len(bvec), 1, [Q_(v) for v in bvec])
u = flint.fmpq_mat(nvar, 1, [Q_(v) for v in u0])
# independent rows: rref of A^T, pivot columns
R, rank = A.transpose().rref()
piv = []
r = 0
for j in range(A.nrows()):
    if r < rank and R[r, j] != 0:
        piv.append(j)
        r += 1
print("constraints", A.nrows(), "rank", rank, "vars", nvar)
Ai = flint.fmpq_mat(len(piv), nvar, [A[i, j] for i in piv for j in range(nvar)])
bi = flint.fmpq_mat(len(piv), 1, [b[i, 0] for i in piv])
# consistency of the full system is checked after projection
import os
MODE = os.environ.get("MODE", "proj")
if MODE == "proj":  # orthogonal projection (Peyrl-Parrilo)
    res = bi - Ai * u
    y = (Ai * Ai.transpose()).solve(res)
    u = u + Ai.transpose() * y
else:  # keep rounded free variables, solve exactly for a set of basic variables
    order = list(range(nvar)) if MODE == "pivot" else list(range(nvar))[::-1]
    Ao = flint.fmpq_mat(Ai.nrows(), nvar, [Ai[i, j] for i in range(Ai.nrows()) for j in order])
    Ro, rk = Ao.rref()
    P, r = [], 0
    for j in range(nvar):
        if r < rk and Ro[r, j] != 0:
            P.append(order[j]); r += 1
    Fv = [j for j in range(nvar) if j not in set(P)]
    AP = flint.fmpq_mat(rk, rk, [Ai[i, j] for i in range(rk) for j in P])
    rhs = bi - flint.fmpq_mat(rk, len(Fv), [Ai[i, j] for i in range(rk) for j in Fv]) * flint.fmpq_mat(len(Fv), 1, [u[j, 0] for j in Fv])
    uP = AP.solve(rhs)
    y = flint.fmpq_mat(rk, 1, [uP[k, 0] - u[P[k], 0] for k in range(rk)])
    for k, j in enumerate(P):
        u[j, 0] = uP[k, 0]
full_res = A * u - b
assert all(full_res[i, 0] == 0 for i in range(full_res.nrows())), "affine system inconsistent"
print("max |correction| ~", max(abs(float(y[i, 0])) for i in range(y.nrows())))

uv = [u[i, 0] for i in range(nvar)]
c = uv[:nv]
def sym(vals, ut, n):
    W = [[None] * n for _ in range(n)]
    for v, (p, q) in zip(vals, ut):
        W[p][q] = W[q][p] = v
    return W
WeE = sym(uv[nv:nv + len(ute)], ute, ne)
WoE = sym(uv[nv + len(ute):], uto, no)


def ldl_pivots(W):
    n = len(W)
    M = flint.fmpq_mat(n, n, [v for r in W for v in r])
    piv = []
    for k in range(n):
        d = M[k, k]
        piv.append(d)
        if d <= 0:
            return piv, False
        for i in range(k + 1, n):
            f = M[i, k] / d
            if f != 0:
                for j in range(k + 1, n):
                    M[i, j] = M[i, j] - f * M[k, j]
    return piv, True


for nm, W in (("We", WeE), ("Wo", WoE)):
    piv_, ok = ldl_pivots(W)
    print(nm, "PD:", ok, "min pivot", min(float(p) for p in piv_))
pickle.dump(dict(dV=dV, scale=scale, Vmon=B["Vmon"], c=[(int(v.p), int(v.q)) for v in c],
                 Me=Me, Mo=Mo,
                 Be=[[(x.numerator, x.denominator) for x in r] for r in Be],
                 Bo=[[(x.numerator, x.denominator) for x in r] for r in Bo],
                 We=[[(int(v.p), int(v.q)) for v in r] for r in WeE],
                 Wo=[[(int(v.p), int(v.q)) for v in r] for r in WoE]),
            open(f"certificate_{TAG}{dV}.pkl", "wb"))
import math
print("saved; max denominator digits:", max(len(str(int(v.q))) for v in uv), " V coeff max denom digits:", max(len(str(int(v.q))) for v in c))
