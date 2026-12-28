"""Real submission -> vector file for the second implementation, and comparison with check.py.  python second/real.py PREP SUBMISSION WORKDIR   (needs Node.js)
Labels, weights and kinds come straight from PREP/truth and are compared with what the package loads. Copies (kinds 3 and 4) are not passed on."""
import json, os, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/..', H + '/../conformance']
prep, sub, work = sys.argv[1:4]; SETS = {'val': 'public/val', 'test': 'predict/test', 'shift': 'predict/shift'}
A = {q: np.load(f'{prep}/truth/{q}.npy') for q in [f'{s}_{k}' for s in SETS for k in ('label', 'weight')] + ['test_group', 'test_region', 'shift_kind', 'shift_origin']}
for s, d in SETS.items():   # one label and weight per row of the model inputs
    n = len(np.load(f'{prep}/{d}_njet.npy', mmap_mode='r')); assert n == len(np.load(f'{prep}/{d}_jets.npy', mmap_mode='r')) == len(A[s + '_label']) == len(A[s + '_weight']), s
for k in ('label', 'weight'): assert np.array_equal(np.load(f'{prep}/public/val_{k}.npy'), A['val_' + k]), k
kind = A['shift_kind']; new = kind < 3; assert np.array_equal(new, A['shift_origin'] < 0) and set(np.unique(kind)) <= set(range(5))
for k, s in ((3, 'val'), (4, 'test')):   # copies carry label and weight of their originals
    for q in ('label', 'weight'): assert np.array_equal(A['shift_' + q][kind == k], A[f'{s}_{q}'][A['shift_origin'][kind == k]]), (k, q)
import check, scoring as S, generate as G, run as R
T = check.load_truth(prep); L = json.load(open(H + '/../levels.json')); runs, res = [], []
for q, a in A.items(): assert q not in T or np.array_equal(T[q], a), q
one = lambda s, x, m=slice(None), **more: {'score': [float(z).hex() for z in x[m]], **{k: A[f'{s}_{k}'][m].tolist() for k in ('label', 'weight', *more.get('also', ()))}}
for k in (1, 2, 3):
    v, t, z = [np.load(f'{sub}/seed_{k}/{s}.npy') for s in SETS]; res.append(S.score_run(v, t, T, z))
    runs.append({'totals': [int(x) for x in T['totals']], 'val': one('val', v), 'test': one('test', t, also=('group', 'region')), 'shift': one('shift', z, new, also=('kind',)), 'expect': G.write_run(res[-1])})
doc = {'levels': L, 'runs': runs, 'sets': [{'runs': [0, 1, 2], 'expect': G.write_set(S.combine(res, L))}]}; blind = {**doc, 'runs': [{q: c[q] for q in ('totals', 'val', 'test', 'shift')} for c in runs], 'sets': [{'runs': [0, 1, 2]}]}
json.dump(blind, open(work + '/real.json', 'w')); subprocess.run(['node', H + '/second.mjs', work + '/real.json', work + '/real_answers.json'], check=True, stdout=subprocess.DEVNULL)
n, bad = R.compare(doc, json.load(open(work + '/real_answers.json'))); print(f'{n - len(bad)} of {n} real cases agree', bad); sys.exit(bool(bad))
