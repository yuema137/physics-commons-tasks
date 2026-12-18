"""Write split.json: time-ordered split of Run2016G by run number (unit = run).
train: runs <= 279841, validation: 279844..280018, test: runs >= 280024 (boundaries chosen once, by
cumulative Z-candidate count ~61% / ~15% / ~24%, before any correction was evaluated on test).
Usage: python -I make_split.py work/skim.npz split.json"""
import json
import sys
import numpy as np

d = np.load(sys.argv[1])
runs = np.unique(d["run"])
lumis = {}
for r, l in zip(d["run"], d["lumi"]):
    lumis.setdefault(int(r), set()).add(int(l))
TRAIN_MAX, TEST_MIN = 279841, 280024
sets = {"train": [int(r) for r in runs if r <= TRAIN_MAX],
        "validation": [int(r) for r in runs if TRAIN_MAX < r < TEST_MIN],
        "test": [int(r) for r in runs if r >= TEST_MIN]}
out = {"unit": "run", "description": "time-ordered split of the task skim by CMS run number",
       "skim_sha256_note": "membership refers to the skim produced by skim.py from the files in data_manifest.json"}
for k, v in sets.items():
    sel = np.isin(d["run"], v)
    out[k] = {"runs": v, "n_runs": len(v), "n_pairs": int(sel.sum()),
              "n_lumisections": int(sum(len(lumis[r]) for r in v))}
json.dump(out, open(sys.argv[2], "w"), indent=1)
for k in sets:
    print(k, out[k]["n_runs"], out[k]["n_pairs"], out[k]["n_lumisections"])
