"""Simple references trained on JetNet labels only, applied to the JetClass test jets.

  mass window   : top-mass window [lo, hi] on the 30-constituent jet mass, chosen on JetNet train
  hl_gbdt       : gradient-boosted trees on (mass, tau21, tau32) trained on JetNet train
  hl_gbdt_boost : the same with mass/pT-scaled inputs (mass * 1000 GeV / pT), a boost-invariant variant

Usage: python -I train_reference.py <work dir> <out dir>
Writes <out dir>/<name>/predictions.csv.gz and training_manifest.json.
"""
import json
import os
import sys
import time

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import load_hl, load_jetclass  # noqa: E402
from common import jetnet_split, write_predictions  # noqa: E402

work, out = sys.argv[1], sys.argv[2]
d = dict(np.load(os.path.join(work, "jetnet.npz")))
tr, va = jetnet_split(len(d["label"]))
t0 = time.time()
hl = np.load(os.path.join(work, "jetnet.hl.npy"))
y = d["label"]
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz")
hc = load_hl(work)
print("features", time.time() - t0, flush=True)

res = {}
# 1. mass window: maximise class-balanced accuracy on JetNet train
m = hl[tr, 0]
grid = np.arange(60, 260, 2.0)
best = (0, None)
for lo in grid:
    for hi in grid[grid > lo]:
        s = (m > lo) & (m < hi)
        bacc = 0.5 * (s[y[tr] == 1].mean() + (~s[y[tr] == 0]).mean())
        if bacc > best[0]:
            best = (bacc, (lo, hi))
lo, hi = best[1]
print("mass window", lo, hi, best[0])
score = ((hc[:, 0] > lo) & (hc[:, 0] < hi)).astype(np.float32)
# a hard cut gives ties; break them by distance to the window centre so the AUC is defined
score = score * 0.5 + 0.5 * np.exp(-np.abs(hc[:, 0] - 0.5 * (lo + hi)) / 100.0) * 0.999
write_predictions(os.path.join(out, "mass_window"), c["event_id"], score,
                  {"method": "mass window on JetNet", "window_GeV": [lo, hi], "jetnet_units": ["g", "q", "t"]})


def gbdt(X, Xc, name, desc):
    clf = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.1, class_weight={0: 1.0, 1: 2.0},
                                         random_state=1)
    clf.fit(X[tr], y[tr])
    p_va = clf.predict_proba(X[va])[:, 1]
    acc_va = ((p_va > 0.5) == y[va]).mean()
    print(name, "JetNet val acc", acc_va, flush=True)
    write_predictions(os.path.join(out, name), c["event_id"], clf.predict_proba(Xc)[:, 1],
                      {"method": desc, "jetnet_val_acc": float(acc_va), "seed": 1, "jetnet_units": ["g", "q", "t"]})


gbdt(hl[:, :3], hc[:, :3], "hl_gbdt", "HistGBDT on (mass, tau21, tau32), JetNet train")
sc = (1000.0 / d["jet"][:, 0]); scc = (1000.0 / c["jet"][:, 0])
gbdt(np.c_[hl[:, 0] * sc, hl[:, 1:3]], np.c_[hc[:, 0] * scc, hc[:, 1:3]], "hl_gbdt_boost",
     "HistGBDT on (mass*1TeV/pT, tau21, tau32), JetNet train")
