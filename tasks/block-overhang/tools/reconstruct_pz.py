"""Reconstruct exact rational versions of the Paterson-Zwick figure stacks.

Usage: python3 -I tools/reconstruct_pz.py reconstruction/pz_figures_approx.json OUTDIR [n ...]

For each figure stack: keep the combinatorial structure read from the figure,
locally re-optimise positions and forces in floating point with every endpoint
force >= tau (development tool, scipy), round the positions to rationals with
denominator 10^12, then decide balance with the exact verifier (exact simplex
+ re-checked certificate). The written stack.json contains the exact forces
found by the verifier, so later checks only need the linear certificate test.
"""
import json
import os
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'verifier'))
import optimize_stack as O  # noqa: E402
import check  # noqa: E402

DEN = 10 ** 12


def reconstruct(rec, tau=1e-9):
    xs = [b['x'] for b in rec['blocks']]
    lv = [b['level'] for b in rec['blocks']]
    n = len(xs)
    p = max(range(n), key=lambda i: (xs[i], -lv[i]))
    if n <= 3:   # exact closed forms: 2-block harmonic stack and inverted 2-triangle
        return [Q(round(v * 4), 4) for v in xs], lv, None
    x, f, c, eF, eM = O.slp(xs, lv, p, tau=tau, mu=1e4, iters=200)
    for _ in range(3):
        x, f, c, res, info = O.nlp(xs, lv, p, x0=x, f0=f, tau=tau, maxiter=5000)
    return [Q(round(v * DEN), DEN) for v in x], lv, float(x[p] + 1)


def main():
    src = json.load(open(sys.argv[1]))
    out = Path(sys.argv[2])
    keys = sys.argv[3:] or list(src)
    summary = {}
    for key in keys:
        rec = src[key]
        t0 = time.time()
        xs, lv, float_val = reconstruct(rec)
        n = len(xs)
        blocks = [(x, l) for x, l in zip(xs, lv)]
        contacts = check.contacts_of(blocks)
        cols, rhs = check.equilibrium_rows(n, blocks, contacts)
        work = check.Work()
        kind, vec = check.exact_phase_one(cols, rhs, work)
        entry = {'n': n, 'printed': rec['printed_overhang'], 'float_local_optimum': float_val,
                 'simplex_pivots': work.pivots, 'seconds': round(time.time() - t0, 2)}
        if kind != 'feasible':
            entry['exact_balance'] = False
            print(key, entry, flush=True)
            summary[key] = entry
            continue
        forces = []
        for k, (u, low, a, b) in enumerate(contacts):
            fa, fb = vec[2 * k], vec[2 * k + 1]
            if fa or fb:
                forces.append([u, low, str(fa), str(fb)])
        overhang = max(xs) + 1
        entry.update(exact_balance=True, overhang=str(overhang),
                     overhang_decimal=check.decimal_bound(overhang, places=15))
        d = out / f'pz-n{n}'
        d.mkdir(parents=True, exist_ok=True)
        doc = {'schema': 1, 'n': n,
               'comment': (f'Exact rational reconstruction of the Paterson-Zwick (2009) Fig. '
                           f'{rec["figure_file"]} stack, printed overhang {rec["printed_overhang"]}. '
                           'Block order as in the figure source; forces from the exact simplex.'),
               'blocks': [[str(x), l] for x, l in blocks],
               'forces': forces}
        (d / 'stack.json').write_text(json.dumps(doc, indent=1) + '\n')
        summary[key] = entry
        print(key, entry, flush=True)
    (out / 'pz_reconstruction_summary.json').write_text(json.dumps(summary, indent=1) + '\n')


if __name__ == '__main__':
    main()
