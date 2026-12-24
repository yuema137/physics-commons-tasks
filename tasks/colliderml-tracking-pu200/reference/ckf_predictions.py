"""Write the released CKF tracks as a prediction file (a check with real tracks; they are not a submission).

  python reference/ckf_predictions.py --data sample-data --inputs inputs-sample --out submission-ckf/run0.parquet
"""
import argparse
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data_io as io_  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("--data", "--inputs", "--out"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    emap = io_.read_json(os.path.join(a.inputs, "event_map.json"))
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    by = {}
    for x in emap["events"]:
        by.setdefault(x["event_id"] // io_.PER_FILE, {})[x["event_id"]] = x
    w = io_.PredictionWriter(a.out)
    for shard, want in sorted(by.items()):
        for e, t in io_.iter_events(io_.local_file(a.data, "tracks", shard), ["hit_ids", "track_id"], want):
            n = want[e]["n_hits"]
            new = np.empty(n, dtype=np.int64)
            new[io_.hit_order(emap["seed"], e, n)] = np.arange(n)      # original row -> input index
            tracks = [new[io_.to_np(v.values)] for v in t["hit_ids"]]
            ids = io_.to_np(t["track_id"])
            order = sorted(range(len(tracks)), key=lambda k: (-len(tracks[k]), ids[k]))
            w.add(want[e]["label"], n, [tracks[k] for k in order])
    w.close()


if __name__ == "__main__":
    main()
