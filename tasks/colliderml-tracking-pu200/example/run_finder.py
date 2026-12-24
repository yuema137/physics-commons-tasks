"""Run the example finder on input files and write a complete submission directory.

  python example/run_finder.py --inputs inputs-sample --out submission-sample
"""
import argparse
import os
import shutil
import sys
import time

import pyarrow.parquet as pq

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import data_io as io_  # noqa: E402
import finder  # noqa: E402

TEMPLATES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "templates")


def read_inputs(directory):
    """Yield (label, {column: array}) of every event."""
    for name in sorted(n for n in os.listdir(directory) if n.startswith("part-")):
        for label, cols in io_.iter_events(os.path.join(directory, name), io_.INPUT_COLUMNS):
            yield label, {c: io_.to_np(v) for c, v in cols.items()}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    finder.init(None)
    w = io_.PredictionWriter(os.path.join(a.out, "run0.parquet"))
    for label, ev in read_inputs(a.inputs):
        t = time.time()
        tracks = finder.predict([ev])[0]
        w.add(label, len(ev["x"]), tracks)
        print(f"event {label}: {len(ev['x'])} hits, {len(tracks)} tracks, {time.time() - t:.1f} s", flush=True)
    w.close()
    for name in ("submission.json", "training_manifest.json", "statement.json", "compute.json"):
        if not os.path.exists(os.path.join(a.out, name)):
            shutil.copy(os.path.join(TEMPLATES, name), a.out)
    print("written:", a.out)


if __name__ == "__main__":
    main()
