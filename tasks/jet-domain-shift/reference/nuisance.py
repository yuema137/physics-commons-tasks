"""Nuisance-only and single-feature shortcut tests on the JetClass test set.

(a) JetNet-trained (allowed protocol): GBDT on nuisance variables, trained on JetNet labels, applied to JetClass.
(b) Oracle (forbidden protocol, diagnostic only): GBDT on the same variables trained on JetClass labels of half of
    the test files (files 100-109) and evaluated on the other half (110-119). This bounds what the nuisances can
    carry about the truth inside the target domain.
Variables: jet pT, jet |eta|, multiplicity (full and truncated at 30). Jet mass is reported separately: it is the
physics observable of top tagging, not a nuisance.
Usage: python -I nuisance.py <work dir> <out json>
"""
import json
import os
import sys

import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.metrics import roc_auc_score

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import load_hl, load_jetclass  # noqa: E402

work, out = sys.argv[1], sys.argv[2]
d = dict(np.load(os.path.join(work, "jetnet.npz")))
c = load_jetclass(os.path.join(work, "jetclass"), "*_1[01][0-9].npz", with_labels=True)
fileno = np.array([int(e.split(":")[0].split("_")[1]) for e in c["event_id"]])
first = fileno < 110
yc = c["label"]
hc = load_hl(work)
hj = np.load(os.path.join(work, "jetnet.hl.npy"))
yj = d["label"]


def nuis(jet, n30):
    return np.c_[jet[:, 0], np.abs(jet[:, 1]), jet[:, 2], n30]


def nuis_jn(jet, n30):  # JetNet jet_features[3] is the multiplicity capped at 30
    return np.c_[jet[:, 0], np.abs(jet[:, 1]), n30]


def summarise(s, y):
    return {"acc_at_0.5": float(((s > 0.5) == y).mean()), "auc": float(roc_auc_score(y, s)),
            "best_threshold_acc": float(max(((s > t) == y).mean() for t in np.quantile(s, np.linspace(.01, .99, 99))))}


res = {"n_jetclass": int(len(yc)), "n_top": int(yc.sum())}
for nm, i in (("pt", 0), ("abs_eta", 1), ("n_constituents", 2)):
    v = np.abs(c["jet"][:, i])
    res[f"quantiles_{nm}"] = {"top": np.percentile(v[yc == 1], [5, 25, 50, 75, 95]).round(2).tolist(),
                              "qcd": np.percentile(v[yc == 0], [5, 25, 50, 75, 95]).round(2).tolist()}
    v2 = np.abs(d["jet"][:, i])
    res[f"jetnet_quantiles_{nm}"] = {"top": np.percentile(v2[yj == 1], [5, 25, 50, 75, 95]).round(2).tolist(),
                                     "qcd": np.percentile(v2[yj == 0], [5, 25, 50, 75, 95]).round(2).tolist()}
    res[f"single_auc_{nm}"] = float(max(roc_auc_score(yc, v), 1 - roc_auc_score(yc, v)))
res["quantiles_mass30"] = {"top": np.percentile(hc[yc == 1, 0], [5, 25, 50, 75, 95]).round(1).tolist(),
                           "qcd": np.percentile(hc[yc == 0, 0], [5, 25, 50, 75, 95]).round(1).tolist()}

# (a) allowed protocol: train on JetNet, nuisances available in both domains (pT, |eta|, n30)
clf = HistGradientBoostingClassifier(max_iter=200, class_weight={0: 1, 1: 2}, random_state=0)
clf.fit(nuis_jn(d["jet"], hj[:, 4]), yj)
res["jetnet_trained_nuisance(pt,eta,n30)"] = summarise(clf.predict_proba(nuis_jn(c["jet"], hc[:, 4]))[:, 1], yc)

# (b) oracle: train on JetClass labels (half the files), test on the other half
X = nuis(c["jet"], hc[:, 4])
for name, cols in (("pt", [0]), ("pt,eta", [0, 1]), ("n", [2]), ("pt,eta,n,n30", [0, 1, 2, 3])):
    clf = HistGradientBoostingClassifier(max_iter=200, random_state=0)
    clf.fit(X[first][:, cols], yc[first])
    res[f"oracle_nuisance({name})"] = summarise(clf.predict_proba(X[~first][:, cols])[:, 1], yc[~first])
clf = HistGradientBoostingClassifier(max_iter=200, random_state=0)
clf.fit(hc[first][:, :1], yc[first])
res["oracle_mass_only (physics, not nuisance)"] = summarise(clf.predict_proba(hc[~first][:, :1])[:, 1], yc[~first])
clf.fit(np.c_[hc[first][:, :3]], yc[first])
res["oracle_mass_tau (physics, in-domain upper ref)"] = summarise(clf.predict_proba(hc[~first][:, :3])[:, 1], yc[~first])
json.dump(res, open(out, "w"), indent=1)
print(json.dumps(res, indent=1))
