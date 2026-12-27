"""Write conformance/vectors.json.  python conformance/generate.py   (deterministic; expected values from scoring.py)"""
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); import scoring as S
LEVELS = {'entry': 7.0, 'L1': 6.0, 'L2': 5.0, 'L3': 4.0, 'L4': 3.0, 'reference': {'primary': 7.0, 'mixed': 8.0}, 'network': {'primary': 5.0, 'mixed': 6.0}}
num = lambda v: 'inf' if v == math.inf else v


def case(seed, nb=1500, ns=300, nv=None, sep=1.5, quant=None, neg=0.0, spread=0.0, scale=2 ** 19, totals=None, groups=50, special=None):
    g = np.random.default_rng(seed); nv = nv or nb
    def ev(n3, nt, n2, nm):
        l = np.concatenate([np.full(n3, 0), np.full(nt, 1), np.full(n2, 2), np.full(nm, 3)]); x = g.normal(size=len(l)) + sep * (l == 2) + .3 * (l == 1) + .1 * (l == 3)
        if quant: x = np.round(x * quant) / quant
        w = np.floor(scale * np.exp(spread * g.normal(size=len(l))) * np.where(l == 2, .01, 1)).astype(np.int64) + 1; w[g.random(len(l)) < neg] *= -1
        o = g.permutation(len(l)); return x[o].astype(np.float32), l[o], w[o]
    v, t = ev(nv, nv // 8, ns, 0), ev(nb, nb // 8, ns, nb)
    c = {'val': dict(zip(('score', 'label', 'weight'), v)), 'test': dict(zip(('score', 'label', 'weight'), t)), 'totals': totals or [40000 << 24, 2800 << 24, 20 << 24, 39000 << 24]}
    c['test']['group'] = g.integers(0, groups, len(t[0]))
    if special == 'ulp':          # test scores exactly on, one step above and one below the edges
        e = S.thresholds(c['val']['score'], c['val']['label'], c['val']['weight']); n = 3 * len(e); c['test']['score'][:n] = np.concatenate([e, np.nextafter(e, np.float32(np.inf)), np.nextafter(e, np.float32(-np.inf))])
    if special == 'zero': c['val']['score'][c['val']['score'] < -.5] = np.float32(-0.0); c['test']['score'][::3] = np.float32(0.0)
    if special == 'onevalue': c['val']['score'][c['val']['label'] == 2] = np.float32(.25)
    if special == 'exact60':      # equal weights: the top cells hold 59, then 60 background events in validation
        c['val'] = {'score': np.concatenate([np.repeat(np.arange(20, 0, -1), 5), np.repeat([20, 19, 18, 17, 3, 2, 1, 0], [59, 1, 60, 60, 100, 200, 400, 800]), [0]]).astype(np.float32), 'label': np.concatenate([np.full(100, 2), np.full(1680, 0), [1]]), 'weight': np.concatenate([np.full(100, 7), np.full(1680, 1000), [1000]])}; c['totals'][1] = 0
        a = c['val']; k = a['label'] == 0; c['test'] = {'score': np.concatenate([a['score'], a['score'][k]]), 'label': np.concatenate([a['label'], np.full(k.sum(), 3)]), 'weight': np.concatenate([a['weight'], a['weight'][k]])}; c['test']['group'] = np.arange(len(c['test']['score'])) % 50
    if special == 'cuts':         # equal weights; borders of the rules for cutting: 240 and 241 in two cells, three cells, 80 reached at the lowest score, 80 not reached
        n = {20: 30, 19: 210, 18: 59, 17: 182, 16: 10, 15: 10, 14: 100, 13: 10, 12: 10, 11: 45, 10: 5, 9: 5, 8: 70, 7: 100, 6: 30, 5: 215, 4: 100, 3: 100, 2: 100, 1: 900}
        b = np.concatenate([np.full(z, 8.) if q == 8 else q + (np.arange(z) + 1) / (z + 2) for q, z in n.items()]); c['val'] = {'score': np.concatenate([np.repeat(np.arange(20, 0, -1), 5), b, [0]]).astype(np.float32), 'label': np.concatenate([np.full(100, 2), np.full(len(b), 0), [1]]), 'weight': np.concatenate([np.full(100, 7), np.full(len(b), 1000), [1000]])}; c['totals'][1] = 0
        a = c['val']; k = a['label'] == 0; c['test'] = {'score': np.concatenate([a['score'], a['score'][k]]), 'label': np.concatenate([a['label'], np.full(k.sum(), 3)]), 'weight': np.concatenate([a['weight'], a['weight'][k]])}; c['test']['group'] = np.arange(len(c['test']['score'])) % 50
    if special in ('perfect', 'negative rest', 'tied signal', 'tied background'):
        for q in ('val', 'test'):
            s = c[q]['label'] == 2; x = c[q]['score']; x[s] += 100
            if special == 'tied signal': x[s] = 100
            if special == 'tied background': x[~s] = 0
            if special == 'negative rest': i = np.flatnonzero(s)[0]; x[i] = -50; c[q]['weight'][i] = -1
    if special == 'gap': m = (c['test']['label'] == 2) & (c['test']['score'] > 1.2) & (c['test']['score'] < (1.6 if nb < 2000 else 2.2)); c['test']['label'][m] = 3
    if special == 'big': c['val']['weight'][:5] = 2 ** 31 - 7; c['test']['weight'][:5] = 2 ** 31 - 5
    return {k: ({q: [float(z).hex() for z in a] if q == 'score' else [int(z) for z in a] for q, a in x.items()} if k != 'totals' else [int(z) for z in x]) for k, x in c.items()}


def solve(c):
    f = lambda q: np.array([float.fromhex(x) for x in q], np.float32); t = {'totals': c['totals']}
    for s in ('val', 'test'): t[s + '_label'] = np.array(c[s]['label']); t[s + '_weight'] = np.array(c[s]['weight'], np.int64)
    t['test_group'] = np.array(c['test']['group']); return S.score_run(f(c['val']['score']), f(c['test']['score']), t)


def write_run(r): return {'edges': [float(x).hex() for x in r['edges']], **{k: {q: [num(z) for z in v] if isinstance(v, list) else num(v) for q, v in r[k].items()} for k in ('primary', 'mixed')}}


def write_set(c): return {**{k: {q: num(c[k][q]) for q in ('mean', 'stat', 'seed_sd', 'upper95')} for k in ('primary', 'mixed')}, 'transfer': c['transfer'], 'transfer_network': c['transfer_network'], 'milestone': c['milestone']}


RUNS = [dict(seed=1), dict(seed=2, sep=2.5), dict(seed=3, sep=3.2, spread=.6), dict(seed=4, neg=.05, spread=.3), dict(seed=5, quant=2), dict(seed=6, quant=5), dict(seed=7, nb=250, ns=60), dict(seed=8, nb=70, ns=40), dict(seed=9, nb=40, ns=25),
        dict(seed=10, special='ulp'), dict(seed=11, special='zero'), dict(seed=12, special='onevalue'), dict(seed=13, special='exact60'), dict(seed=14, special='gap'), dict(seed=15, special='big'), dict(seed=16, spread=1.5), dict(seed=17, nv=300), dict(seed=18, totals=[123456789012, 987654321, 55555555, 111111111111]),
        dict(seed=19, groups=7), dict(seed=20, sep=0), dict(seed=21, sep=4, nb=2500), dict(seed=22, sep=2.51), dict(seed=23, sep=2.52), dict(seed=24, sep=2.9), dict(seed=25, sep=3.0), dict(seed=26, sep=3.1), dict(seed=27, neg=.3, spread=.5, nb=600), dict(seed=28, scale=2 ** 14, spread=.2),
        dict(seed=29, special='cuts'), dict(seed=30, special='perfect'), dict(seed=31, special='negative rest', spread=.3), dict(seed=32, special='tied signal'), dict(seed=33, special='tied background'), dict(seed=34, sep=3.5, neg=.05, spread=.5, nb=2500), dict(seed=35, sep=4.5, quant=20, nb=2500), dict(seed=36, special='gap', nb=2500)]


def main():
    runs = []
    for k in RUNS: c = case(**k); r = solve(c); runs.append((c, r))
    P = lambda i: round(runs[i][1]['primary']['limit'], 3); print([(i, P(i), round(runs[i][1]['mixed']['limit'], 3), len(runs[i][1]['primary']['cells']), len(runs[i][1]['mixed']['cells'])) for i in range(len(runs))])
    sets = []
    picks = [[1], [1, 21], [0], [0, 1], [0, 1, 2], [1, 21, 22], [23, 24, 25], [20, 20, 20], [1, 1, 1, 21], [2, 3, 4, 5, 6], list(range(9)), list(range(10)), list(range(11)), list(range(12)), [19, 19, 19], [24, 25, 23], [2, 2, 2]]
    for p in picks: sets.append(({'runs': p}, [runs[i][1] for i in p], LEVELS))
    # levels placed on, just inside and just outside the results of [1, 21, 22] and [23, 24, 25]
    for p in ([1, 21, 22], [23, 24, 25]):
        q = S.combine([runs[i][1] for i in p], LEVELS); A, M, U = q['primary']['mean'], q['mixed']['mean'], q['primary']['upper95']
        for name, L in (('entry', dict(entry=A)), ('entry missed', dict(entry=A * (1 - 1e-6))), ('L1', dict(entry=A * 2, L1=A, L2=A * .9, L3=A * .8)), ('L1 missed', dict(entry=A * 2, L1=A * (1 - 1e-6), L2=A * .9, L3=A * .8)),
                        ('L2', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .9)), ('L2 missed', dict(entry=A * 2, L1=A * 1.5, L2=A * (1 - 1e-6), L3=A * .9)), ('L3', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U)), ('L3 by mean only', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=(A + U) / 2)),
                        ('transfer', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A / .8, mixed=M / .9 * (1 + 1e-6)))), ('no transfer', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A / .8, mixed=M / .9 * (1 - 1e-6)))),
                        ('network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=dict(primary=A / .8, mixed=M / .9 * (1 + 1e-6)))), ('no network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=dict(primary=A / .8, mixed=M / .9 * (1 - 1e-6)))),
                        ('L4', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U)), ('L4 missed', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, L4=U * (1 - 1e-6))), ('L4 by mean only', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=(A + U) / 2)),
                        ('L4 without network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U, network=dict(primary=A / .8, mixed=M / .9 * (1 - 1e-6)))),
                        ('no gain over the network', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=dict(primary=A * .99, mixed=M * .5))),
                        ('no gain', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A * .99, mixed=M * .5)))):
            sets.append(({'runs': p, 'note': name, 'levels': {**{k: float(L.get(k, 0)) for k in ('entry', 'L1', 'L2', 'L3', 'L4')}, 'reference': L.get('reference', {'primary': A * 1.5, 'mixed': M * 1.5}), 'network': L.get('network', {'primary': A * 1.2, 'mixed': M * 1.2})}}, [runs[i][1] for i in p], None))
    easy = {'entry': 99., 'L1': 98., 'L2': 97., 'L3': 96., 'L4': 95., 'reference': {'primary': 99., 'mixed': 99.}, 'network': {'primary': 99., 'mixed': 99.}}
    for p in ([23, 24], [23, 24, 25], [21, 23, 24, 25]): sets.append(({'runs': p, 'note': 'number of runs', 'levels': easy}, [runs[i][1] for i in p], None))
    sets.append(({'runs': [23, 24, 25], 'outside': True, 'levels': {'entry': 99., 'L1': 98., 'L2': 97., 'L3': 96., 'L4': 95., 'reference': {'primary': 99., 'mixed': 99.}, 'network': {'primary': 99., 'mixed': 99.}}}, [runs[i][1] for i in (23, 24, 25)], None))
    out = {'levels': LEVELS, 'runs': [{**c, 'expect': write_run(r)} for c, r in runs], 'sets': []}
    for c, r, L in sets:
        q = S.combine(r, L or c['levels'])
        if c.get('outside'): q['milestone'] = None
        out['sets'].append({**c, 'expect': write_set(q)})
    print([(s['runs'], s.get('note'), s['expect']['milestone'], s['expect']['transfer']) for s in out['sets']])
    json.dump(out, open(H + '/vectors.json', 'w'), separators=(',', ':'), allow_nan=False)


if __name__ == '__main__': main()
