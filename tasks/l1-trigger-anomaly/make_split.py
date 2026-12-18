"""Build split.json for l1-trigger-anomaly from the pinned files (run with python -I from the task folder).

Unit of independence: one simulated collision event, identified by its content key (reader.event_keys).
Exact duplicate events share a key and therefore always fall in the same set.

Rule: background key k is in TEST if int(k[:8], 16) % 100 < 50, else in TRAIN (participants may split TRAIN
further for validation). Every signal event is TEST only and may never be used for training or model selection.

split.json stores the rule, the counts and, per set, a SHA-256 over the sorted unique keys, so the membership is
exactly reproducible without shipping millions of keys. split_check.py recomputes everything from the data.
"""
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reference"))
import reader  # noqa: E402

TEST_PERCENT = 50


def in_test(keys):
    return np.array([int(k[:8], 16) % 100 < TEST_PERCENT for k in keys])


def digest(keys):
    h = hashlib.sha256()
    for k in sorted(set(keys.tolist())):
        h.update(k.encode() + b"\n")
    return h.hexdigest()


def build(data_dir=reader.DATA):
    out = {"rule": {
        "unit": "event content key = sha256(57 float32 values (pT, eta, phi) per event)[:16]",
        "background_test_if": f"int(key[:8], 16) % 100 < {TEST_PERCENT}",
        "signals": "all signal events are test-only",
    }, "sets": {}}
    bkg = reader.load_flat("background", data_dir)
    kb = reader.event_keys(bkg)
    t = in_test(kb)
    out["sets"]["train_background"] = {"events": int((~t).sum()), "unique_units": int(len(set(kb[~t]))),
                                       "keys_sha256": digest(kb[~t])}
    out["sets"]["test_background"] = {"events": int(t.sum()), "unique_units": int(len(set(kb[t]))),
                                      "keys_sha256": digest(kb[t])}
    for s in reader.SIGNALS:
        x = reader.load_flat(s, data_dir)
        ks = reader.event_keys(x)
        out["sets"]["test_" + s] = {"events": int(len(ks)), "unique_units": int(len(set(ks))),
                                    "keys_sha256": digest(ks)}
    return out


if __name__ == "__main__":
    res = build()
    with open(os.path.join(HERE, "split.json"), "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))
