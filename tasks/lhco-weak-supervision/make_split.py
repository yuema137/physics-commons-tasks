"""Builds split.json from the pinned files (deterministic, public hash rule).

Units are simulated events (rows of the pinned feature files); events are generated independently.
  rnd:<row>   row of events_anomalydetection_v2.features.h5 (Zenodo 6466204 v5 / 4536377 v4, identical file)
  extra:<row> row of events_anomalydetection_qcd_extra_inneronly_features.h5 (Zenodo 8370758 v2)
Pools:
  train_background  all R&D rows with label 0 (1,000,000), unlabeled data for every training sample
  injection_pool    R&D signal rows with hash parity 0; injected signal is drawn only from here
  test_signal       20,000 SR signal rows from the other half (smallest hash first)
  test_background   340,000 extra-QCD rows (smallest hash first)
  reserved          remaining extra-QCD rows and unused signal rows: forbidden to submissions
"""
import json, sys, hashlib
import numpy as np
sys.path.insert(0, "reference")
import lhco_reader as L

DATA = sys.argv[1] if len(sys.argv) > 1 else "data"
r, e = L.load(DATA)
sig = np.flatnonzero(r.label.to_numpy() == 1)
bkg = np.flatnonzero(r.label.to_numpy() == 0)
hs = L.unit_hash("lhco-ws-v1:sig", sig)
inj = np.sort(sig[hs % 2 == 0])
rest = sig[hs % 2 == 1]
rest_h = hs[hs % 2 == 1]
m = r.mjj.to_numpy()
in_sr = (m[rest] > L.SR[0]) & (m[rest] < L.SR[1])
cand = rest[in_sr][np.argsort(rest_h[in_sr], kind="stable")]
test_sig = np.sort(cand[:20000])
he = L.unit_hash("lhco-ws-v1:extra", np.arange(len(e)))
order = np.argsort(he, kind="stable")
test_bkg = np.sort(order[:340000])
reserved_extra = np.sort(order[340000:])
reserved_sig = np.sort(np.setdiff1d(rest, test_sig))
split = {
    "version": "lhco-weak-supervision split v1",
    "unit": "simulated event (row of a pinned feature file)",
    "files": {"rnd": L.RND_FILE, "extra": L.EXTRA_FILE},
    "signal_region_TeV": list(L.SR),
    "train_background_rule": "all rnd rows with label == 0",
    "n_train_background": int(len(bkg)),
    "injection_pool": inj.tolist(),
    "test_signal": test_sig.tolist(),
    "test_background": test_bkg.tolist(),
    "reserved_signal": reserved_sig.tolist(),
    "reserved_extra": reserved_extra.tolist(),
}
json.dump(split, open("split.json", "w"))
print({k: (len(v) if isinstance(v, list) else v) for k, v in split.items()})
print("split.json sha256", hashlib.sha256(open("split.json", "rb").read()).hexdigest())
