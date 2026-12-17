"""Basin hopping over contact structures + SLP polish + exact certification (development tool).

Usage:
  python3 -I tools/basin_polish.py BASE.json N OUT_DIR --trials T [--seed S] [--sigma s] [--tau t]

Each trial builds an N-block start from BASE (a stack.json):
  * if BASE has fewer than N blocks, the missing blocks are added at random free
    brick-grid sites that rest on the stack (left of the reach), keeping float balance;
  * optionally (sigma > 0) all positions are jittered by Gaussian noise, overlaps are
    repaired by pushing blocks apart, and unsupported blocks are discarded/re-added;
then it is polished by tools/slp_polish.py (fixed contact structure, forces >= tau)
and certified exactly. Each certified result is re-checked by the verifier. The best
certified stack and a JSON history of all trials are written to OUT_DIR.
"""
import argparse
import json
import random
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE)); sys.path.insert(0, str(HERE.parent / 'verifier'))
import check  # noqa: E402
import slp_polish as P  # noqa: E402
from scipy.optimize import linprog  # noqa: E402
from scipy.sparse import coo_matrix  # noqa: E402


def float_balanced(blocks):
    bl = [(Q(x).limit_denominator(10**9), l) for x, l in blocks]
    try:
        cons = check.contacts_of(bl)
    except check.Invalid:
        return False
    n = len(bl)
    cols, rhs = check.equilibrium_rows(n, bl, cons)
    d, ri, ci = [], [], []
    for j, col in enumerate(cols):
        for r, a in col.items():
            d.append(float(a)); ri.append(r); ci.append(j)
    A = coo_matrix((d, (ri, ci)), shape=(2 * n, len(cols))).tocsr()
    res = linprog(np.zeros(len(cols)), A_eq=A, b_eq=[float(v) for v in rhs], bounds=(0, None),
                  method='highs')
    return res.status == 0


def free_sites(blocks, reach):
    occ = {}
    for x, l in blocks:
        occ.setdefault(l, []).append(x)
    out = []
    for x, l in blocks:
        for dx in (-0.5, 0.5):
            y, L = x + dx, l + 1
            if y + 1 > reach + 1e-12:
                continue
            if all(abs(y - z) >= 1 - 1e-12 for z in occ.get(L, [])):
                out.append((y, L))
    for x0 in np.arange(-0.5, -12, -1.0):
        if all(abs(x0 - z) >= 1 for z in occ.get(0, [])):
            out.append((float(x0), 0))
    return out


def build_start(base, N, rng, sigma):
    blocks = [(float(Q(x)), l) for x, l in base]
    reach = max(x for x, _ in blocks) + 1
    tries = 0
    while len(blocks) < N and tries < 500:
        tries += 1
        site = rng.choice(free_sites(blocks, reach))
        cand = blocks + [site]
        if float_balanced(cand):
            blocks = cand
    if len(blocks) < N:
        return None
    if sigma > 0:
        p = max(range(len(blocks)), key=lambda i: blocks[i][0])
        xs = [x + (rng.gauss(0, sigma) if i != p else 0.0) for i, (x, l) in enumerate(blocks)]
        lev = [l for _, l in blocks]
        by = {}
        for i, l in enumerate(lev):
            by.setdefault(l, []).append(i)
        for l, idx in by.items():
            idx.sort(key=lambda i: xs[i])
            for i, j in zip(idx, idx[1:]):
                if xs[j] - xs[i] < 1:
                    xs[j] = xs[i] + 1
        blocks = list(zip(xs, lev))
        if max(x for x, _ in blocks) > blocks[p][0] + 1e-12:
            return None
    return blocks


def polish(blocks, tau, N, rounds=2):
    x = np.array([b[0] for b in blocks]); lev = [b[1] for b in blocks]
    best = None
    for _ in range(rounds):
        target = max(range(len(x)), key=lambda i: (x[i], -lev[i]))
        cons, neigh = P.structure(x, lev)
        try:
            x2, f, err = P.slp(x, lev, cons, neigh, target, tau, iters=300, verbose=False)
        except Exception as e:      # noqa: BLE001
            return best
        if err > 1e-8:
            return best
        try:
            out = P.finalize(x2, lev, target, N, tau)
        except ValueError:
            return best
        if out is None:
            return best
        bl, forces, back = out
        res = check.evaluate(len(bl), bl, [(u, l, Q(a), Q(b)) for u, l, a, b in forces])
        ov = Q(res['overhang'])
        if best is None or ov > best[0]:
            best = (ov, bl, forces)
        x = np.array([float(b[0]) for b in bl]); lev = [b[1] for b in bl]
    return best


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('base'); ap.add_argument('N', type=int); ap.add_argument('out')
    ap.add_argument('--trials', type=int, default=20)
    ap.add_argument('--seed', type=int, default=0)
    ap.add_argument('--sigma', type=float, default=0.0)
    ap.add_argument('--tau', type=float, default=1e-9)
    ap.add_argument('--hours', type=float, default=10.0)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    d = json.loads(Path(a.base).read_text())
    base = [(x, l) for x, l in d['blocks'] if not (l == 0 and Q(x) < -50)]
    rng = random.Random(a.seed)
    t0 = time.time()
    hist, best = [], None
    for t in range(a.trials):
        if time.time() - t0 > 3600 * a.hours:
            break
        start = build_start(base, a.N, rng, a.sigma)
        if start is None:
            hist.append({'trial': t, 'result': 'no start'}); continue
        r = polish(start, a.tau, a.N)
        if r is None:
            hist.append({'trial': t, 'result': 'not certified', 's': round(time.time() - t0)})
            print(t, 'not certified', flush=True); continue
        ov, bl, forces = r
        hist.append({'trial': t, 'overhang': str(ov), 'decimal': float(ov), 's': round(time.time() - t0)})
        print(t, 'certified', float(ov), round(time.time() - t0), 's', flush=True)
        if best is None or ov > best[0]:
            best = r
            doc = {'schema': 1, 'n': len(bl), 'comment': f'basin_polish trial {t} seed {a.seed}',
                   'blocks': [[str(x), l] for x, l in bl], 'forces': forces}
            (out / 'stack.json').write_text(json.dumps(doc) + '\n')
        (out / 'history.json').write_text(json.dumps({'best': None if best is None else str(best[0]),
                                                      'trials': hist}) + '\n')
    print('BEST', None if best is None else float(best[0]), flush=True)


if __name__ == '__main__':
    main()
