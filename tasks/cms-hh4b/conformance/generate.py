"""Write conformance/vectors.json.  python conformance/generate.py   (deterministic; expected values from scoring.py)"""
import json, math, os, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H + '/..'); import scoring as S
def net(p, m, c=1., r=1.): return {'primary': p, 'mixed': m, 'changed': dict.fromkeys(S.SHIFTS, c), 'regions': dict.fromkeys(S.REGIONS, r)}


LEVELS = {'entry': 28.0, 'L1': 22.0, 'L2': 19.0, 'L3': 18.0, 'L4': 14.0, 'reference': {'primary': 28.0, 'mixed': 30.0}, 'network': net(20., 22., 22., 40.)}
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
    # ranges of the four-jet mass, and the shifted simulation: copies of the test events with labels 1 and 2, a little lower in score, some lost
    c['test']['region'] = np.minimum(2, g.integers(0, 3, len(c['test']['group']))); a, n = c['test'], len(c['test']['label']); i = np.concatenate([np.flatnonzero((a['label'] % 3 > 0) & (g.random(n) < 1 - .02 * k)) for k in range(3)])
    kind = np.cumsum(np.r_[0, np.diff(i) < 0]); o = g.permutation(len(i)); i, kind = i[o], kind[o]; x = a['score'][i].astype(np.float64) - np.array([.12, .05, .03])[kind] * (a['label'][i] == 2) + np.array([.02, .12, .1])[kind] * g.normal(size=len(i))
    c['shift'] = {'score': (np.round(x * quant) / quant if quant else x).astype(np.float32), 'label': a['label'][i], 'weight': a['weight'][i], 'kind': kind}
    if special == 'shift gone': j = c['shift']['label'] == 2; c['shift']['score'][j] = -9
    if special == 'blocks':       # groups of events in a wrong order: the ranges of the score are exchanged, the grouping stays
        for q in ('val', 'test', 'shift'): x = c[q]['score']; k = np.digitize(x, [-.4, .4, 1., 1.7, 2.4]); c[q]['score'] = (np.array([5, 1, 3, 0, 4, 2])[k] + 1 / (1 + np.exp(-x.astype(np.float64)))).astype(np.float32)
    if special == 'false validation':   # background of validation events moved between ranges of the score, so that the order of the bins there is wrong
        x = c['val']['score']; m = c['val']['label'] < 2; z = x[m]; e = np.array([-.4, .4, 1., 1.7]); k = np.digitize(z, e); lo = np.r_[-1.5, e]; hi = np.r_[e, 3.]; j = np.array([3, 4, 2, 0, 1])[k]; x[m] = (lo[j] + (hi - lo)[j] * g.random(len(z))).astype(np.float32)
    if special == 'one bin': c['test']['score'][:] = np.where(c['test']['label'] == 2, 9, -9)
    return {k: ({q: [float(z).hex() for z in a] if q == 'score' else [int(z) for z in a] for q, a in x.items()} if k != 'totals' else [int(z) for z in x]) for k, x in c.items()}


def solve(c):
    f = lambda q: np.array([float.fromhex(x) for x in q], np.float32); t = {'totals': c['totals']}
    for s in ('val', 'test'): t[s + '_label'] = np.array(c[s]['label']); t[s + '_weight'] = np.array(c[s]['weight'], np.int64)
    t['test_group'] = np.array(c['test']['group']); t['test_region'] = np.array(c['test']['region'])
    for q in ('label', 'weight', 'kind'): t['shift_' + q] = np.array(c['shift'][q], np.int64)
    return S.score_run(f(c['val']['score']), f(c['test']['score']), t, f(c['shift']['score']))


def plain(v):
    if isinstance(v, dict): return {k: plain(x) for k, x in v.items()}
    return [plain(x) for x in v] if isinstance(v, (list, tuple)) else num(v)


RUN = ('cells', 'limit', 'limit_stat', 'shape_size', 'changed', 'regions', 'signal', 'background', 'variance', 'jackknife', 'jackknife_stat')
def write_run(r): return {'edges': [float(x).hex() for x in r['edges']], **{k: {q: plain(r[k][q]) for q in RUN} for k in ('primary', 'mixed')}}


SET = ('mean', 'stat', 'seed_sd', 'upper95', 'stat_only', 'stat_only_error', 'changed', 'regions')
def write_set(c): return {**{k: {q: plain(c[k][q]) for q in SET} for k in ('primary', 'mixed')}, **{q: c[q] for q in ('transfer', 'transfer_network', 'frozen', 'all_regions', 'milestone')}}


RUNS = [dict(seed=1), dict(seed=2, sep=2.5), dict(seed=3, sep=3.2, spread=.6), dict(seed=4, neg=.05, spread=.3), dict(seed=5, quant=2), dict(seed=6, quant=5), dict(seed=7, nb=250, ns=60), dict(seed=8, nb=70, ns=40), dict(seed=9, nb=40, ns=25),
        dict(seed=10, special='ulp'), dict(seed=11, special='zero'), dict(seed=12, special='onevalue'), dict(seed=13, special='exact60'), dict(seed=14, special='gap'), dict(seed=15, special='big'), dict(seed=16, spread=1.5), dict(seed=17, nv=300), dict(seed=18, totals=[123456789012, 987654321, 55555555, 111111111111]),
        dict(seed=19, groups=7), dict(seed=20, sep=0), dict(seed=21, sep=4, nb=2500), dict(seed=22, sep=2.51), dict(seed=23, sep=2.52), dict(seed=24, sep=2.9), dict(seed=25, sep=3.0), dict(seed=26, sep=3.1), dict(seed=27, neg=.3, spread=.5, nb=600), dict(seed=28, scale=2 ** 14, spread=.2),
        dict(seed=29, special='cuts'), dict(seed=30, special='perfect'), dict(seed=31, special='negative rest', spread=.3), dict(seed=32, special='tied signal'), dict(seed=33, special='tied background'), dict(seed=34, sep=3.5, neg=.05, spread=.5, nb=2500), dict(seed=35, sep=4.5, quant=20, nb=2500), dict(seed=36, special='gap', nb=2500), dict(seed=37, special='shift gone'), dict(seed=38, special='one bin'), dict(seed=39, special='blocks'), dict(seed=40, special='blocks', nb=4000, sep=2), dict(seed=41, special='blocks', nb=2500, neg=.05, spread=.5), dict(seed=42, sep=.3, nb=2500, nv=600), dict(seed=43, special='false validation', nb=4000, sep=2)]


def main():
    runs = []
    for k in RUNS: c = case(**k); r = solve(c); runs.append((c, r))
    P = lambda i: round(runs[i][1]['primary']['limit'], 3); print([(i, P(i), round(runs[i][1]['mixed']['limit'], 3), len(runs[i][1]['primary']['cells']), len(runs[i][1]['mixed']['cells'])) for i in range(len(runs))])
    sets = []
    picks = [[1], [1, 21], [0], [0, 1], [0, 1, 2], [1, 21, 22], [23, 24, 25], [20, 20, 20], [1, 1, 1, 21], [2, 3, 4, 5, 6], list(range(9)), *[[0, 1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13][:n] for n in (8, 9, 10, 12)], [19, 19, 19], [24, 25, 23], [2, 2, 2], [0, 7, 1], [7, 8, 14]]
    for p in picks: sets.append(({'runs': p}, [runs[i][1] for i in p], LEVELS))
    # levels placed on, just inside and just outside the results of [1, 21, 22] and [23, 24, 25]
    for p in ([1, 21, 22], [23, 24, 25]):
        q = S.combine([runs[i][1] for i in p], LEVELS); A, M, U = q['primary']['mean'], q['mixed']['mean'], q['primary']['upper95']; C, Z = q['primary']['changed'], q['primary']['regions']
        def N(p, m, c=2., r=1., one=None):               # c, r: reference relative to the result; one: (key, factor) for a single entry
            d = {'primary': p, 'mixed': m, 'changed': {k: x * c for k, x in C.items()}, 'regions': {k: x * r for k, x in Z.items()}}
            for part in ('changed', 'regions'):
                if one and one[0] in d[part]: d[part][one[0]] *= one[1]
            return d
        f = 1 / .9            # gain 20%, so the changed conditions need 10%
        for name, L in (('entry', dict(entry=A)), ('entry missed', dict(entry=A * (1 - 1e-6))), ('L1', dict(entry=A * 2, L1=A, L2=A * .9, L3=A * .8)), ('L1 missed', dict(entry=A * 2, L1=A * (1 - 1e-6), L2=A * .9, L3=A * .8)),
                        ('L2', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .9)), ('L2 missed', dict(entry=A * 2, L1=A * 1.5, L2=A * (1 - 1e-6), L3=A * .9)), ('L3', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U)), ('L3 by mean only', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=(A + U) / 2)),
                        ('transfer', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A / .8, mixed=M / .9 * (1 + 1e-6)))), ('no transfer', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A / .8, mixed=M / .9 * (1 - 1e-6)))),
                        ('network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=N(A / .8, M / .9 * (1 + 1e-6)))), ('no network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=N(A / .8, M / .9 * (1 - 1e-6)))),
                        ('L4', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U)), ('L4 missed', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, L4=U * (1 - 1e-6))), ('L4 by mean only', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=(A + U) / 2)),
                        ('L4 without network transfer', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U, network=N(A / .8, M / .9 * (1 - 1e-6)))),
                        *[(f'changed {k}, {t}', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U, network=N(A / .8, M / .7, 2., 1., (k, f / 2 * (1 + e))))) for k in S.SHIFTS for t, e in (('enough', 1e-6), ('not enough', -1e-6))],
                        *[(f'region {k}, {t}', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U * 1.2, L4=U, network=N(A / .8, M / .7, 2., 1., (k, (1 + e) / 1.05)))) for k in S.REGIONS for t, e in (('at the limit', 1e-6), ('too high', -1e-6))],
                        ('no gain over the network', dict(entry=A * 2, L1=A * 1.8, L2=A * 1.7, L3=U, network=N(A * .99, M * .5, .5))),
                        ('no gain', dict(entry=A * 2, L1=A * 1.5, L2=A, L3=A * .5, reference=dict(primary=A * .99, mixed=M * .5)))):
            sets.append(({'runs': p, 'note': name, 'levels': {**{k: float(L.get(k, 0)) for k in ('entry', 'L1', 'L2', 'L3', 'L4')}, 'reference': L.get('reference', {'primary': A * 1.5, 'mixed': M * 1.5}), 'network': L.get('network', N(A * 1.2, M * 1.2))}}, [runs[i][1] for i in p], None))
    easy = {'entry': 99., 'L1': 98., 'L2': 97., 'L3': 96., 'L4': 95., 'reference': {'primary': 99., 'mixed': 99.}, 'network': net(99., 99., 199., 199.)}
    for p in ([23, 24], [23, 24, 25], [21, 23, 24, 25]): sets.append(({'runs': p, 'note': 'number of runs', 'levels': easy}, [runs[i][1] for i in p], None))
    sets.append(({'runs': [23, 24, 25], 'outside': True, 'levels': {'entry': 99., 'L1': 98., 'L2': 97., 'L3': 96., 'L4': 95., 'reference': {'primary': 99., 'mixed': 99.}, 'network': net(99., 99., 199., 199.)}}, [runs[i][1] for i in (23, 24, 25)], None))
    out = {'levels': LEVELS, 'runs': [{**c, 'expect': write_run(r)} for c, r in runs], 'sets': []}
    for c, r, L in sets:
        q = S.combine(r, L or c['levels'])
        if c.get('outside'): q['milestone'] = None
        out['sets'].append({**c, 'expect': write_set(q)})
    print([(s['runs'], s.get('note'), s['expect']['milestone'], s['expect']['transfer']) for s in out['sets']])
    json.dump(out, open(H + '/vectors.json', 'w'), separators=(',', ':'), allow_nan=False)


if __name__ == '__main__': main()
