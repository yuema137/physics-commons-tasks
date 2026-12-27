"""Prediction file of joined.py for an input directory.   run.sh predict.py --artifacts DIR --inputs DIR --out run0.parquet [--part K/N]
Also prints the median time of each stage, measured with torch.cuda.synchronize() after two warm-up passes over 20 events."""
import argparse
import itertools
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PACKAGE = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [PACKAGE, os.path.join(PACKAGE, "example"), HERE]
import data_io as io_  # noqa: E402
import joined  # noqa: E402
from run_finder import read_inputs  # noqa: E402

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
for k in ("--artifacts", "--inputs", "--out"):
    ap.add_argument(k, required=True)
ap.add_argument("--part", default="0/1", help="K/N: only the events K, K + N, ... of the inputs, for N GPUs")
a = ap.parse_args()
part, parts = map(int, a.part.split("/"))
joined.init(a.artifacts)
for _ in range(2):
    for _, ev in itertools.islice(read_inputs(a.inputs), 20):
        joined.predict([ev])
joined.TIMES, w = [], io_.PredictionWriter(a.out)
for label, ev in itertools.islice(read_inputs(a.inputs), part, None, parts):
    w.add(label, len(ev["x"]), joined.predict([ev])[0])
w.close()
print(len(joined.TIMES), "events; median ms:", {k: round(float(np.median([r[k] for r in joined.TIMES])), 1) for k in joined.TIMES[0]})
