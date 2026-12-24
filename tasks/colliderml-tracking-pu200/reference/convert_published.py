"""Turn the public code's output (one directory event<id>/ per event) into a prediction file of this task.

  python reference/convert_published.py --published work/predictions/dynknn --inputs inputs-test --out run0.parquet

Track rank: most hits first, ties to the smaller track label. The published per-hit score is not used.
"""
import argparse
import os
import sys

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data_io as io_  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("--published", "--inputs", "--out"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    emap = io_.read_json(os.path.join(a.inputs, "event_map.json"))
    w, missing = io_.PredictionWriter(a.out), []
    for x in emap["events"]:
        e, n = x["event_id"], x["n_hits"]
        path = os.path.join(a.published, f"event{e}", "predictions.parquet")
        if not os.path.exists(path):
            missing.append(e)
            continue
        t = pq.read_table(path, columns=["event_id", "hit_id", "predicted_track_id"])
        ev, hit, trk = (t.column(c).to_numpy().astype(np.int64) for c in t.column_names)
        if not (ev == e).all() or hit.max() >= n:
            sys.exit(f"{path}: rows of another event or unknown hits")
        new = np.empty(n, dtype=np.int64)
        new[io_.hit_order(emap["seed"], e, n)] = np.arange(n)
        on = trk >= 0
        hit, trk = new[hit[on]], trk[on]
        labels, ti = np.unique(trk, return_inverse=True)
        o = np.argsort(ti, kind="stable")
        tracks = np.split(hit[o], np.cumsum(np.bincount(ti))[:-1]) if len(labels) else []
        order = sorted(range(len(tracks)), key=lambda k: (-len(tracks[k]), labels[k]))
        w.add(x["label"], n, [tracks[k] for k in order])
    w.close()
    print(f"{len(emap['events']) - len(missing)} events written; {len(missing)} without published output {missing[:5]}")


if __name__ == "__main__":
    main()
