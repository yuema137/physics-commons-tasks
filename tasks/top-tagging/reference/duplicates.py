"""Characterise exact duplicate jets inside and across the official files (found by split_check.py)."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from reader import load  # noqa: E402
from split_check import fingerprints  # noqa: E402

D = sys.argv[1]
fp, lab, nc, rowidx = {}, {}, {}, {}
for s, n in (("train", 1211000), ("val", 403000), ("test", 404000)):
    fp[s] = fingerprints(os.path.join(D, s + ".h5"), n)
    d = load(os.path.join(D, s + ".h5"), n_const=200, with_forbidden=True)
    lab[s] = d["label"]
    nc[s] = (d["p4"][..., 0] > 0).sum(1)
    rowidx[s] = d["index"]
out = {}
for s in fp:
    u, inv, cnt = np.unique(fp[s], return_inverse=True, return_counts=True)
    dup = cnt[inv] > 1
    out[f"{s}_internal_dup_jets"] = int(dup.sum())
    out[f"{s}_internal_dup_signal_frac"] = float(lab[s][dup].mean()) if dup.any() else None
    out[f"{s}_internal_dup_nconst_median"] = float(np.median(nc[s][dup])) if dup.any() else None
for a, b in (("train", "test"), ("val", "test"), ("train", "val")):
    m = np.isin(fp[b], fp[a])
    out[f"{b}_jets_also_in_{a}"] = int(m.sum())
    out[f"{b}_jets_also_in_{a}_signal_frac"] = float(lab[b][m].mean())
    out[f"{b}_jets_also_in_{a}_nconst_median"] = float(np.median(nc[b][m]))
    # label agreement for matched pairs
    order = np.argsort(fp[a])
    pos = np.searchsorted(fp[a][order], fp[b][m])
    la = lab[a][order][pos]
    out[f"{b}_in_{a}_label_agreement"] = float((la == lab[b][m]).mean())
out["test_nconst_median_all"] = float(np.median(nc["test"]))
leak = np.isin(fp["test"], np.concatenate([fp["train"], fp["val"]]))
out["test_jets_seen_in_train_or_val"] = int(leak.sum())
out["test_jets_seen_in_train_or_val_frac"] = float(leak.mean())
np.save(os.path.join(HERE, "runs", "test_seen_mask.npy"), leak)
print(json.dumps(out, indent=1))
json.dump(out, open(os.path.join(HERE, "runs", "duplicates.json"), "w"), indent=1)
