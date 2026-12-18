"""Merge lorentznet_rerun.py shard outputs into predictions.csv + manifest.json.
Usage: python merge_shards.py OUT_DIR NSHARDS"""
import json, os, sys
import numpy as np
out, ns = sys.argv[1], int(sys.argv[2])
s = np.full(404000, np.nan)
for k in range(ns):
    z = np.load(os.path.join(out, f"predictions.csv.shard{k}of{ns}.npz"))
    assert np.isnan(s[z["rows"]]).all()
    s[z["rows"]] = z["scores"]
assert not np.isnan(s).any(), int(np.isnan(s).sum())
with open(os.path.join(out, "predictions.csv"), "w") as f:
    f.write("event_id,score\n")
    for i, v in enumerate(s):
        f.write(f"test-{i:06d},{v:.8f}\n")
json.dump({"training": ["train:0-1211000"], "selection": ["val:0-403000"], "external_data": [], "seeds": [99],
           "description": "LorentzNet released weights (sdogsq/LorentzNet-release@14bbe78, logs/top/pretrained), "
                          "trained by its authors on train.h5 with best-val selection; inference re-implemented here"},
          open(os.path.join(out, "manifest.json"), "w"), indent=1)
print("merged", len(s))
