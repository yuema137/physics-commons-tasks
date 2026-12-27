"""Real submission -> vector file for the second implementation, and comparison.  python second/real.py PREP SUBMISSION WORKDIR   (needs Node.js)"""
import json, os, subprocess, sys
import numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H + '/..', H + '/../conformance']
import check, scoring as S, generate as G, run as R
prep, sub, work = sys.argv[1:4]; T = check.load_truth(prep); L = json.load(open(H + '/../levels.json')); runs, res = [], []
for k in (1, 2, 3):
    v, t = [np.load(f'{sub}/seed_{k}/{q}.npy') for q in ('val', 'test')]; res.append(S.score_run(v, t, T)); one = lambda s, x: {'score': [float(z).hex() for z in x], 'label': T[s + '_label'].tolist(), 'weight': T[s + '_weight'].tolist()}
    runs.append({'totals': T['totals'], 'val': one('val', v), 'test': {**one('test', t), 'group': T['test_group'].tolist()}, 'expect': G.write_run(res[-1])})
doc = {'levels': L, 'runs': runs, 'sets': [{'runs': [0, 1, 2], 'expect': G.write_set(S.combine(res, L))}]}; blind = {**doc, 'runs': [{q: c[q] for q in ('totals', 'val', 'test')} for c in runs], 'sets': [{'runs': [0, 1, 2]}]}
json.dump(blind, open(work + '/real.json', 'w')); subprocess.run(['node', H + '/second.mjs', work + '/real.json', work + '/real_answers.json'], check=True, stdout=subprocess.DEVNULL)
n, bad = R.compare(doc, json.load(open(work + '/real_answers.json'))); print(f'{n - len(bad)} of {n} real cases agree', bad); sys.exit(bool(bad))
