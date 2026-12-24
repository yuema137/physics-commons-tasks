"""Merge two prediction files by the procedure of task.md section 10 (GraphMF-kNN and GNN).

  python reference/merge.py --inputs inputs-test --a kmf.parquet --fits-a kmf-fits.parquet \
                            --b gnn.parquet --fits-b gnn-fits.parquet --out merged.parquet

The fits come from fit_tracks.py --no-cleanup. Order: fitted tracks before failed ones, then more hits, then smaller
chi2/ndf, then file a before file b, then smaller label. Tracks with fewer than 7 hits are dropped. The clean-up is done
by check.py.
"""
import argparse
import os
import sys

import numpy as np
import pyarrow.parquet as pq

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data_io as io_  # noqa: E402


def read_fits(path):
    t = pq.read_table(path, columns=["event_id", "predicted_track_id", "fitted", "chi2", "ndf"]).to_pydict()
    return {(e, k): (0, c / n) if ok and n > 0 else (1, 0.0) for e, k, ok, c, n in zip(*t.values())}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    for k in ("--inputs", "--a", "--fits-a", "--b", "--fits-b", "--out"):
        ap.add_argument(k, required=True)
    a = ap.parse_args()
    emap = io_.read_json(os.path.join(a.inputs, "event_map.json"))
    src = [(io_.PredictionFile(a.a), read_fits(a.fits_a)), (io_.PredictionFile(a.b), read_fits(a.fits_b))]
    w = io_.PredictionWriter(a.out)
    for x in emap["events"]:
        box = []
        for k, (f, fits) in enumerate(src):
            hit, trk, _, _ = f.get(x["label"])
            o = np.argsort(trk, kind="stable")
            lab, start = np.unique(trk[o], return_index=True)
            for lb, h in zip(lab.tolist(), np.split(hit[o], start[1:])):
                if lb >= 0 and len(h) >= 7:
                    failed, c = fits[(x["label"], lb)]
                    box.append(((failed, -len(h), c, k, lb), h))
        box.sort(key=lambda t: t[0])
        w.add(x["label"], x["n_hits"], [h for _, h in box])
    w.close()


if __name__ == "__main__":
    main()
