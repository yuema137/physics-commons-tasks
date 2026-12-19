"""Pilot: simple-reference GBDT + unsupervised threshold calibration on the unlabelled JetClass QCD pool.

Allowed by the protocol (pool files used without labels; the test set is not used). For each seed the threshold t*
is set so that the pool fraction above t* equals the QCD mistag rate at 0.5 on the JetNet validation split; scores
are mapped monotonically so that t* -> 0.5. Pool: val_5M/ZJetsToNuNu_120, 121 (200k jets).
Usage: python -I gbdt_qcd_calib.py <work dir> <out dir>
"""
import os
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import jetnet_split, write_predictions  # noqa: E402
from features import high_level, load_hl, load_jetclass  # noqa: E402

work, out = sys.argv[1], sys.argv[2]
d = dict(np.load(os.path.join(work, "jetnet.npz")))
y = d["label"]
hl = np.load(os.path.join(work, "jetnet.hl.npy"))[:, :3]
pool_hl_path = os.path.join(work, "jetclass_val", "pool.hl.npy")
if not os.path.exists(pool_hl_path):
    np.save(pool_hl_path, high_level(load_jetclass(os.path.join(work, "jetclass_val"), "*.npz")))
hp = np.load(pool_hl_path)[:, :3]
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz")
hc = load_hl(work)[:, :3]
for s in [1, 2, 3, 4, 5]:
    tr, va = jetnet_split(len(y), seed=s)
    clf = HistGradientBoostingClassifier(max_iter=300, learning_rate=0.1, class_weight={0: 1.0, 1: 2.0},
                                         random_state=s).fit(hl[tr], y[tr])
    pv = clf.predict_proba(hl[va])[:, 1]
    mistag = float((pv[y[va] == 0] > 0.5).mean())
    t = float(np.quantile(clf.predict_proba(hp)[:, 1], 1 - mistag))
    p = clf.predict_proba(hc)[:, 1]
    p2 = np.where(p <= t, 0.5 * p / t, 0.5 + 0.5 * (p - t) / (1 - t))
    write_predictions(out, c["event_id"], p2, {"method": "HistGBDT(mass30,tau21,tau32) + QCD-pool threshold",
                                               "seed": s, "t_star": t, "jetnet_qcd_mistag": mistag},
                      unlabelled_jetclass_files=["val_5M/ZJetsToNuNu_120.root", "val_5M/ZJetsToNuNu_121.root"],
                      threshold_calibration="cut set so that the QCD-pool acceptance (val_5M ZJetsToNuNu_120,121) equals "
                                            "the JetNet-validation QCD mistag at 0.5; scores mapped monotonically to put it at 0.5")
    os.replace(os.path.join(out, "predictions.csv.gz"), os.path.join(out, f"predictions_seed{s}.csv.gz"))
    print("seed", s, "mistag", mistag, "t*", t, flush=True)
