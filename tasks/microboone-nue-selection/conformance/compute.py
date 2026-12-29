"""Runs one score vector through the reference implementation."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import numpy as np
import scoring as sc

INTS = ('b', 'b_low', 'c', 'c_low'); REAL = ('threshold', 'efficiency', 'purity', 'M', 'F', 'F_f0', 'F_f0.1', 'S', 'N', 'sigma_M', 'sigma_F', 'bound_M', 'bound_F', 'exposure')


def tables(lines):
    a = [l.split(',') for l in lines]; k = np.array([int(r[0], 16) for r in a], 'u8'); x = np.array([[int(v) for v in r[1:]] for r in a], 'i8'); return [sc.Truth(k[x[:, 0] == s], *[x[x[:, 0] == s, j] for j in range(1, 6)]) for s in (1, 2)]


def pred(lines, truth):
    a = [l.split(',') for l in lines]; o = np.argsort(np.array([int(r[0], 16) for r in a], 'u8')); assert len(a) == len(truth.key); return np.array([float(r[1]) for r in a])[o], np.array([float(r[2]) for r in a])[o]


def run_case(c):
    keep = sc.W_FULL, sc.EXT_EVENTS; sc.W_FULL, sc.EXT_EVENTS = float(c['W_full']), float(c['X'])
    try: return case(c)
    finally: sc.W_FULL, sc.EXT_EVENTS = keep


def case(c):
    v, t = tables(c['truth']); r = sc.score_run(v, t, pred(c['val'], v), pred(c['test'], t), None if c['S1'] is None else {s: pred(c[s], t) for s in sc.SHIFTS})
    return pick(r)


def pick(r, skip=()):
    e = {k: r[k] for k in INTS + REAL if k not in skip}; e.update(r['sample']); e['shifts'] = r.get('shifts'); e['one'], e['three'] = sc.level([r])[0], sc.level([r] * 3)[0]; return e


def run_counts(c):
    def one(rows, x):
        a = {k: np.zeros((100, 81), 'i8') for k in ('n', 'sel', 'low')}
        for g, j, n, s, l in rows: a['n'][g, j], a['sel'][g, j], a['low'][g, j] = n, s, l
        return sc.evaluate(dict(a, b=x['b'], b_low=x['b_low'], c=x['c'], c_low=x['c_low'], n_inc=c['n_inc'], n_cos=c['n_cos']))
    r = one(c['rows'], c); n1, k1, n2, k2 = sum(x[2] for x in c['rows']), sum(x[3] for x in c['rows']), c['n2'], c['k2']; r['sample'] = dict(k1=k1, n1=n1, k2=k2, n2=n2, z=sc.two_sample(k1, n1, k2, n2))
    r['shifts'] = {q: {k: v for k, v in one([[*a[:3], *b] for a, b in zip(c['rows'], x['rows'])], x).items() if k in ('M', 'F', 'c')} for q, x in c['shifts'].items()}; return pick(r, ('threshold',))



def run_levels(c):
    runs = [{**r, 'sample': {'z': r['z']}} for r in c['runs']]; return dict(level=sc.level(runs)[0], score=runs[sc.headline(runs)]['M'])
