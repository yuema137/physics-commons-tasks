"""Train the example: boosted trees, one booster per seed.  python example/training/train.py --public prep/public --out submission [--seeds 1 2 3] [--rows N]"""
import argparse, os, shutil, sys, time
import numpy as np, lightgbm as lgb
H = os.path.dirname(os.path.abspath(__file__)); M = H + '/../model' if os.path.exists(H + '/../model/model.py') else None
sys.path.insert(0, M); from model import features
p = argparse.ArgumentParser(); p.add_argument('--public', required=True); p.add_argument('--out', required=True); p.add_argument('--seeds', type=int, nargs='+', default=[1, 2, 3]); p.add_argument('--rows', type=int); a = p.parse_args()
for d in ('model', 'training'): os.makedirs(f'{a.out}/{d}', exist_ok=True)
log = open(f'{a.out}/training/log.txt', 'w')


def get(q):
    x, n, l, w = [np.load(f'{a.public}/{q}_{k}.npy')[:a.rows] for k in ('jets', 'njet', 'label', 'weight')]; s = l == 2; w = np.maximum(w, 0).astype(float)
    w[s] /= w[s].sum(); w[~s] /= w[~s].sum(); return features(x, n), s.astype(int), w * 1e5


t, v = get('train'), get('val')
for k in a.seeds:
    c = time.time(); q = dict(objective='binary', learning_rate=.04, num_leaves=48, min_data_in_leaf=100, feature_fraction=.7, bagging_fraction=.8, bagging_freq=1, verbose=-1, num_threads=4, seed=k, deterministic=True, force_row_wise=True)
    b = lgb.train(q, lgb.Dataset(t[0], t[1], weight=t[2]), 1500, valid_sets=[lgb.Dataset(v[0], v[1], weight=v[2])], callbacks=[lgb.early_stopping(60, verbose=False)])
    b.save_model(f'{a.out}/model/trees_{k}.txt', num_iteration=b.best_iteration); s = f"seed {k}: {b.best_iteration} trees, validation loss {b.best_score['valid_0']['binary_logloss']:.5f}, {time.time() - c:.0f} s"; print(s, flush=True); print(s, file=log)
log.close(); shutil.copy(M + '/model.py', f'{a.out}/model/model.py'); shutil.copy(__file__, f'{a.out}/training/train.py')
