"""Decode the pinned HDF5 files once into float32 .npy arrays under cache/ (run with python -I).

cache/train_background.npy  (N_train, 57)   background TRAIN units (the only data a submission may train on)
cache/test_background.npy   (N_test, 57)    background TEST units
cache/test_<signal>.npy     (N_s, 57)       signal events, test only
The split rule is the one in split.json / make_split.py; split_check.py verifies the cache against it.
"""
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reference"))
sys.path.insert(0, HERE)
import reader  # noqa: E402
from make_split import in_test  # noqa: E402

CACHE = os.path.join(HERE, "cache")


def main():
    os.makedirs(CACHE, exist_ok=True)
    x = reader.load_flat("background")
    t = in_test(reader.event_keys(x))
    np.save(os.path.join(CACHE, "train_background.npy"), x[~t])
    np.save(os.path.join(CACHE, "test_background.npy"), x[t])
    del x
    for s in reader.SIGNALS:
        np.save(os.path.join(CACHE, f"test_{s}.npy"), reader.load_flat(s))
    print("cache written to", CACHE)


if __name__ == "__main__":
    main()
