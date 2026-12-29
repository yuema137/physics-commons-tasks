"""Second stage of the reference. stage2.py SEED FEATURES LABELS.csv NETDIR OUT
First-stage trees: training events of subrun groups 0 to 74, settings of the package example, always 1500 rounds. Second-stage trees: groups 75 to 99, on the 170 features, the network score and the first-stage tree score; mean of three models. The network has seen groups 0 to 74 only. Validation events are not used."""
import sys, os, numpy as np, lightgbm as lgb
seed, cache, labels, net, out = int(sys.argv[1]), *sys.argv[2:6]; os.makedirs(out, exist_ok=True); lab = {l[:16]: [int(x) for x in l[17:].split(',')] for l in open(labels).read().split('\n')[1:-1]}; nt = int(os.environ.get('OMP_NUM_THREADS', 32))
def feats(s): z = [np.load(f'{cache}/{s}_{x:x}.npz') for x in range(16)]; k = np.concatenate([q['key'] for q in z]); return k, np.concatenate([q['F'] for q in z]), np.array([lab['%016x' % i] for i in k.tolist()])
def table(f, k): d = {l[:16]: [float(x) for x in l[17:].split(',')] for l in open(f).read().split('\n')[1:-1]}; return np.array([d['%016x' % i] for i in k.tolist()])
k, F, L = feats('train'); kind, grp = L[:, 1], L[:, 3]; one = lambda F, t: np.where(F[:, 0] == 1, t.predict(F, raw_score=True), -50.)
a = (F[:, 0] == 1) & (kind < 2) & (grp < 75); y = kind == 1
t1 = lgb.train(dict(objective='binary', learning_rate=.03, num_leaves=24, min_data_in_leaf=60, feature_fraction=.5, bagging_fraction=.8, bagging_freq=1, lambda_l2=5, verbose=-1, num_threads=nt, seed=seed, deterministic=True), lgb.Dataset(F[a], y[a].astype(int)), 1500); t1.save_model(f'{out}/trees1_{seed}.txt')
b = (kind < 2) & (grp >= 75); n = table(f'{net}/part2.csv', k[b]); X = np.c_[F[b], n[:, 0], one(F[b], t1)]; 
for j in range(3):
    t = lgb.train(dict(objective='binary', learning_rate=.03, num_leaves=15, min_data_in_leaf=60, feature_fraction=.5, bagging_fraction=.8, bagging_freq=1, lambda_l2=10, verbose=-1, num_threads=nt, seed=(10 * seed + j) % 2 ** 31, deterministic=True), lgb.Dataset(X, y[b].astype(int)), 300); t.save_model(f'{out}/trees2_{seed}_{j}.txt')
print('seed', seed, 'first-stage trees: signal', int((a & y).sum()), 'background', int((a & ~y).sum()), '; second stage: signal', int((b & y).sum()), 'background', int((b & ~y).sum()))
