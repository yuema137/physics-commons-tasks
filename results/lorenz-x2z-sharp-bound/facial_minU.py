"""Fixed U = 1944; facially reduced Gram blocks Q = B W B^T, maximize min eig of W.
Usage: python facial.py dV sx sy sz [extra kernel file]
Saves numeric solution to sol_<dV>.npz
"""
import sys, pickle
import numpy as np
import cvxpy as cp
import sympy as sp
from setup_sos import build, TAG, kernel_vectors

dV = int(sys.argv[1])
scale = tuple(sys.argv[2:5])
B = build(dV, scale=scale)
Uu = cp.Variable()
Me, Mo = B["Me"], B["Mo"]
ve, vo = kernel_vectors(B)


def null_basis(vs, n):
    """Rational basis of the orthogonal complement of the given rational vectors."""
    if not vs:
        return sp.eye(n)
    A = sp.Matrix([list(v) for v in vs])
    return sp.Matrix.hstack(*A.nullspace())


extra = {"e": [], "o": []}
if len(sys.argv) > 5:
    extra = pickle.load(open(sys.argv[5], "rb"))
Be = null_basis([ve] + extra["e"], len(Me))
Bo = null_basis([vo] + extra["o"], len(Mo))
print("block sizes", len(Me), Be.shape[1], len(Mo), Bo.shape[1])

Ben = np.array(Be.tolist(), dtype=float)
Bon = np.array(Bo.tolist(), dtype=float)
nv = len(B["Vmon"])
c = cp.Variable(nv)
We = cp.Variable((Be.shape[1],) * 2, symmetric=True)
Wo = cp.Variable((Bo.shape[1],) * 2, symmetric=True)
Qe = Ben @ We @ Ben.T
Qo = Bon @ Wo @ Bon.T
t = cp.Variable()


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
cons = [We - t * np.eye(We.shape[0]) >> 0, Wo - t * np.eye(Wo.shape[0]) >> 0, t <= 1]
Lmat = np.array([[float(L.get(k, 0)) for L in B["Lcols"]] for k in keys])
s0 = np.array([float(B["S0"].get(k, 0)) for k in keys])
# selection matrices for Gram entries
rows = []
for i, k in enumerate(keys):
    expr = 0
    terms = [Qe[a, b] for (a, b) in ge.get(k, [])] + [Qo[a, b] for (a, b) in go.get(k, [])]
    expr = cp.sum(cp.hstack(terms)) if terms else 0
    cons.append(s0[i] + (Uu if keys[i]==(0,0,0) else 0) - Lmat[i] @ c == expr)
cons.append(t==0); prob = cp.Problem(cp.Minimize(Uu), cons)
prob.solve(solver=cp.CLARABEL, verbose=False, max_iter=1000)
print(prob.status, "dU =", Uu.value)
for nm, W in (("We", We), ("Wo", Wo)):
    ev = np.linalg.eigvalsh(W.value)
    print(nm, "eigs:", ev[:6], "...", ev[-2:])
np.savez(f"solU_{TAG}{dV}.npz", c=c.value, We=We.value, Wo=Wo.value, t=t.value)
pickle.dump(dict(Be=Be, Bo=Bo, scale=scale, dV=dV), open(f"basis_{TAG}{dV}.pkl", "wb"))
