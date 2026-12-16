"""Compute an exact force certificate for a stack (development helper; needs scipy).

Usage: python3 -I tools/exact_forces.py IN_stack.json OUT_stack.json

1. Builds the contact structure and equilibrium equations with the verifier's own code.
2. Finds a vertex solution of A f = b, f >= 0 with HiGHS in floating point.
3. Re-solves the equations exactly (Fractions) on the support of that vertex and
   checks f >= 0 exactly. Writes the stack with the exact `forces` list.
The verifier re-checks the result; nothing here is trusted.
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'verifier'))
import check  # noqa: E402


def exact_solve(cols, rhs, support, guess):
    """Solve sum_{j in support} col_j f_j = rhs exactly (sparse Gauss-Jordan)."""
    m = len(rhs)
    rows = [dict() for _ in range(m)]
    for j in support:
        for r, a in cols[j].items():
            rows[r][j] = a
    b = list(rhs)
    pivots = {}
    used = [False] * m
    order = sorted(support)
    for j in order:
        # pick the row with fewest entries containing j
        cand = [r for r in range(m) if not used[r] and j in rows[r]]
        if not cand:
            continue
        r = min(cand, key=lambda r: len(rows[r]))
        used[r] = True
        piv = rows[r][j]
        rows[r] = {k: v / piv for k, v in rows[r].items()}
        b[r] /= piv
        for s in range(m):
            if s != r and j in rows[s]:
                fac = rows[s][j]
                for k, v in rows[r].items():
                    nv = rows[s].get(k, Q(0)) - fac * v
                    if nv:
                        rows[s][k] = nv
                    else:
                        rows[s].pop(k, None)
                b[s] -= fac * b[r]
        pivots[j] = r
    for r in range(m):
        if not used[r] and (rows[r] or b[r]):
            if not rows[r] and b[r]:
                raise ValueError('inconsistent support system')
    free = [j for j in order if j not in pivots]
    f = {j: Q(guess[j]).limit_denominator(10**12) for j in free}
    for j, r in pivots.items():
        f[j] = b[r] - sum((v * f[k] for k, v in rows[r].items() if k != j), Q(0))
    return f


def main():
    src, dst = Path(sys.argv[1]), Path(sys.argv[2])
    n, blocks, _ = check.read_submission(src)
    contacts = check.contacts_of(blocks)
    cols, rhs = check.equilibrium_rows(n, blocks, contacts)
    nv = len(cols)
    data, ri, ci = [], [], []
    for j, col in enumerate(cols):
        for r, a in col.items():
            data.append(float(a)); ri.append(r); ci.append(j)
    A = csr_matrix((data, (ri, ci)), shape=(2 * n, nv))
    res = linprog(np.zeros(nv), A_eq=A, b_eq=np.array([float(v) for v in rhs]),
                  bounds=[(0, None)] * nv, method='highs-ds')
    if res.status != 0:
        print('float LP:', res.message)
        sys.exit(1)
    support = [j for j in range(nv) if res.x[j] > 1e-11]
    f = exact_solve(cols, rhs, support, res.x)
    vals = [f.get(j, Q(0)) for j in range(nv)]
    if min(vals) < 0:
        print('exact support solution has a negative force; no certificate')
        sys.exit(1)
    forces = []
    for k, (u, low, a, b) in enumerate(contacts):
        fa, fb = vals[2 * k], vals[2 * k + 1]
        if fa or fb:
            forces.append([u, low, str(fa), str(fb)])
    ok, why = check.check_force_certificate(
        n, blocks, contacts, [(u, l, Q(a), Q(b)) for u, l, a, b in forces])
    print('certificate check:', ok, why)
    doc = json.loads(Path(src if src.is_file() else src / 'stack.json').read_text())
    doc['forces'] = forces
    dst.parent.mkdir(parents=True, exist_ok=True)
    dst.write_text(json.dumps(doc, indent=1) + '\n')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
