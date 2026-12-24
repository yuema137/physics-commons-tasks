"""Check the three data files: event counts, columns, labels, and repeated events within and between the files.

  python split_check.py data/full                     all three files (reads 11.6 GB)
  python split_check.py data/full --skip-training     test and validation only; exit code 2, "INCOMPLETE"
  python split_check.py data/sample --sample          the files made by download.py --sample

Two events are "the same" if all 390 track and cluster columns are equal as numbers (-0.0 equals 0.0). They are compared through a
128-bit hash of these columns. At the end one test event is planted in the training data in memory, and the search must find it.
Exit code 0: all checks passed. 1: a check failed. 2: passed, but the training file was skipped.
"""
import argparse
import os
import sys

import numpy as np
import pyarrow.parquet as pq

NAMES = {"training": "TFlaT_training_samples.parquet", "validation": "TFlaT_validation_samples.parquet",
         "test": "TFlaT_test_samples.parquet"}
# rows, sum of labels (None: not known to us, printed only)
FULL = {"training": (9795199, None), "validation": (1000001, 500278), "test": (1000000, 499206)}
SAMPLE = {"training": (67199, 33487), "validation": (78401, 39102), "test": (78400, 39337)}
COLUMNS = 397
KEYS = 390


def mix(x):
    """splitmix64 finaliser on uint64 arrays."""
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


def row_hash(columns):
    """columns: iterable of float64 arrays. Returns an (n, 2) uint64 array."""
    out = None
    for k, a in enumerate(columns):
        a = np.where(np.isnan(a), np.nan, a + 0.0)  # one NaN, and -0.0 becomes 0.0
        bits = a.view(np.uint64)
        if out is None:
            out = np.zeros((2, len(a)), np.uint64)
        for j in (0, 1):
            salt = mix(np.array([2 * k + j + 1], np.uint64) * np.uint64(0x9E3779B97F4A7C15))[0]
            out[j] += mix(bits ^ salt)
    return out.T.copy()


def scan(path):
    """Hashes, label sum and column names of one file, one row group at a time."""
    f = pq.ParquetFile(path)
    names = f.schema_arrow.names
    parts, labels, bad = [], 0, 0
    for g in range(f.num_row_groups):
        t = f.read_row_group(g, columns=names[:KEYS] + ["qrCombined"])
        parts.append(row_hash(t[c].to_numpy().astype(np.float64) for c in names[:KEYS]))
        y = t["qrCombined"].to_numpy()
        labels += int(y.sum())
        bad += int(((y != 0) & (y != 1)).sum())
        if f.num_row_groups > 20 and g % 10 == 9:
            print(f"  {os.path.basename(path)}: row group {g + 1} of {f.num_row_groups}", flush=True)
    return np.concatenate(parts), labels, bad, names


def repeats(hashes):
    """Number of events that repeat an earlier event of the same set."""
    v = np.sort(hashes.copy().view([("a", "u8"), ("b", "u8")]).ravel(), order=("a", "b"))
    return int((v[1:] == v[:-1]).sum())


def shared(a, b):
    """Number of different events that occur in both sets."""
    kind = [("a", "u8"), ("b", "u8")]
    a, b = np.unique(a.copy().view(kind).ravel()), np.unique(b.copy().view(kind).ravel())
    return len(np.intersect1d(a, b, assume_unique=True))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("folder")
    ap.add_argument("--sample", action="store_true", help="expect the counts of the sample files")
    ap.add_argument("--skip-training", action="store_true")
    ap.add_argument("--counts", type=int, nargs=3, metavar=("TRAINING", "VALIDATION", "TEST"), help="expect these counts (tests)")
    a = ap.parse_args()
    missing = [NAMES[k] for k in NAMES if not (a.skip_training and k == "training") and not os.path.isfile(os.path.join(a.folder, NAMES[k]))]
    if missing:
        print(f"FAIL  not found in {a.folder}: {', '.join(missing)}. Use download.py, or --skip-training for test and validation only.")
        return 1
    want = {k: (n, None) for k, n in zip(NAMES, a.counts)} if a.counts else SAMPLE if a.sample else FULL
    failed = 0

    def report(ok, text):
        nonlocal failed
        failed += not ok
        print(("ok    " if ok else "FAIL  ") + text, flush=True)

    H, columns = {}, {}
    for k in ["test", "validation"] + ([] if a.skip_training else ["training"]):
        H[k], labels, bad, columns[k] = scan(os.path.join(a.folder, NAMES[k]))
        n, s = want[k]
        report(len(H[k]) == n, f"{k}: {len(H[k])} events, expected {n}")
        report(bad == 0 and s in (None, labels), f"{k}: labels are 0 or 1, sum {labels}" + (f", expected {s}" if s is not None else ""))
        report(len(columns[k]) == COLUMNS and columns[k] == columns["test"], f"{k}: {len(columns[k])} columns, same as in the test file")
        r = repeats(H[k])
        report(r == 0, f"{k}: {r} repeated events within the file")
    keys = list(H)
    for i, p in enumerate(keys):
        for q in keys[i + 1:]:
            m = shared(H[p], H[q])
            report(m == 0, f"{p} and {q}: {m} events in common")
    host = "validation" if a.skip_training else "training"
    planted = H[host].copy()
    planted[len(planted) // 2] = H["test"][len(H["test"]) // 3]
    before = shared(H["test"], H[host])
    report(shared(H["test"], planted) == before + 1, f"one test event planted in the {host} data in memory is found")
    if failed:
        print(f"{failed} checks failed")
        return 1
    if a.skip_training:
        print("INCOMPLETE: passed, but the training file was not checked")
        return 2
    print("all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
