"""Trains the example on the labelled training and validation events. Called by train.sh: train.py --inputs INPUTS --cache CACHE --out submission/model [--seed 1]"""
import argparse, json, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.environ.get('PACKAGE', os.path.dirname(HERE)), HERE]
import numpy as np, lightgbm as lgb
from concurrent.futures import ProcessPoolExecutor
from run_model import batches
from features import features


def shard(a):
    path, out = a
    if not os.path.exists(out):
        r = [(b.pop('key'), features(b)) for b in batches(path, 64, with_key=True)]; np.savez(out + '.tmp.npz', key=np.concatenate([x for x, _ in r]) if r else np.zeros(0, 'u8'), F=np.concatenate([x for _, x in r]) if r else np.zeros((0, 170), 'f4')); os.replace(out + '.tmp.npz', out)
    z = np.load(out); return z['key'], z['F']


def main():
    p = argparse.ArgumentParser(); p.add_argument('--inputs', default='inputs'); p.add_argument('--cache', default='cache'); p.add_argument('--out', default='submission/model'); p.add_argument('--seed', type=int, default=1); p.add_argument('--workers', type=int, default=4); a = p.parse_args()
    os.makedirs(a.cache, exist_ok=True); os.makedirs(a.out, exist_ok=True); lab = {l[:16]: [int(x) for x in l[17:].split(',')] for l in open(f'{a.inputs}/labels.csv').read().split('\n')[1:-1]}; D = {}
    with ProcessPoolExecutor(a.workers) as ex:
        for s in ('train', 'val'):
            r = list(ex.map(shard, [(f'{a.inputs}/{s}/{x:x}.h5', f'{a.cache}/{s}_{x:x}.npz') for x in range(16)])); k = np.concatenate([x for x, _ in r]); L = np.array([lab['%016x' % i] for i in k.tolist()]); F = np.concatenate([x for _, x in r])
            m = (F[:, 0] == 1) & (L[:, 1] < 2); D[s] = F[m], L[m, 1] == 1, 50. * L[m, 4] + 25                                    # kinds 0 (background) and 1 (signal)
    F, y, E = D['train']; c = np.array([np.nanmedian(E[y] / np.where(F[y][:, i] > 0, F[y][:, i], np.nan)) for i in (101, 106, 111)])
    ds = lgb.Dataset(F, y.astype(int)); dv = lgb.Dataset(D['val'][0], D['val'][1].astype(int))
    t = lgb.train(dict(objective='binary', metric='average_precision', learning_rate=.03, num_leaves=24, min_data_in_leaf=20 if len(y) < 5000 else 60, feature_fraction=.5, bagging_fraction=.8, bagging_freq=1, lambda_l2=5, verbose=-1, num_threads=4, seed=a.seed, deterministic=True), ds, 1500, [dv], callbacks=[lgb.early_stopping(100, verbose=False)])
    t.save_model(f'{a.out}/trees_{a.seed}.txt'); json.dump(c.tolist(), open(f'{a.out}/energy_{a.seed}.json', 'w')); [shutil.copy(f'{HERE}/{f}', a.out) for f in ('model.py', 'features.py', 'train.py', 'train.sh') if os.path.abspath(HERE) != os.path.abspath(a.out)]
    print(f'seed {a.seed}: {len(y)} training events with a neutrino slice, {int(y.sum())} signal; {t.best_iteration} trees; validation average precision {t.best_score["valid_0"]["average_precision"]:.3f}')


if __name__ == '__main__': main()
