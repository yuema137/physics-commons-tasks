"""Simple reference with seeds: HistGBDT on (jet mass, tau21, tau32) of the 30 leading constituents, JetNet labels only.

For seed k the JetNet 80/20 split and the GBDT use seed k. Writes <out>/predictions_seed<k>.csv.gz.
Usage: python -I gbdt_seeds.py <work dir> <out dir> [seeds...]
"""
import os
import sys
import time

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import jetnet_split, write_predictions  # noqa: E402
from features import load_hl, load_jetclass  # noqa: E402

work, out = sys.argv[1], sys.argv[2]
seeds = [int(s) for s in sys.argv[3:]] or [1, 2, 3, 4, 5]
d = dict(np.load(os.path.join(work, "jetnet.npz")))
y = d["label"]
hl = np.load(os.path.join(work, "jetnet.hl.npy"))[:, :3]
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz")
hc = load_hl(work)[:, :3]
for s in seeds:
    tr, va = jetnet_split(len(y), seed=s)
    t0 = time.time()
    clf = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.1, class_weight={0: 1.0, 1: 2.0},
                                         random_state=s)
    clf.fit(hl[tr], y[tr])
    tt = time.time() - t0
    acc_va = float(((clf.predict_proba(hl[va])[:, 1] > 0.5) == y[va]).mean())
    t1 = time.time()
    p = clf.predict_proba(hc)[:, 1]
    write_predictions(out, c["event_id"], p, {"method": "HistGBDT(mass30, tau21, tau32) on JetNet", "seed": s,
                                              "jetnet_val_acc": acc_va, "train_seconds": tt,
                                              "inference_seconds_excluding_features": time.time() - t1})
    os.replace(os.path.join(out, "predictions.csv.gz"), os.path.join(out, f"predictions_seed{s}.csv.gz"))
    print("seed", s, "JetNet val acc", acc_va, "train s", round(tt, 1), flush=True)
