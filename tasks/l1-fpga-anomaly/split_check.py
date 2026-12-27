"""Checks that the parts are disjoint.  python -I split_check.py DATA_DIR [--raw RAW_DIR]

DATA_DIR: no row of a simulated test sample may occur in valid (compared by all 150 codes and the menu decision).
RAW_DIR:  recorded zero bias is compared by crossing (run, orbit, bx) over all archives that are present.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from l1data import Archive, COUNTED, RUNS, SIM, load


def row_keys(X, V):
    """Two 64-bit linear hashes per row; a collision could only cause a false alarm."""
    rng = np.random.default_rng(7)
    w = rng.integers(1, 2 ** 63, (X.shape[1] + 1, 2), dtype=np.uint64) | np.uint64(1)
    k = np.zeros((len(X), 2), np.uint64)
    for i in range(0, len(X), 1 << 17):
        b = np.asarray(X[i:i + (1 << 17)]).astype(np.int64).astype(np.uint64)
        k[i:i + len(b)] = b @ w[:-1] + V[i:i + len(b), None].astype(np.uint64) * w[-1]
    return k.view([("a", "<u8"), ("b", "<u8")])[:, 0]


def overlap(parts):
    """Number of keys present in more than one of the arrays."""
    u = np.sort(np.concatenate([np.unique(p) for p in parts]))
    return int((u[1:] == u[:-1]).sum())


def main(args=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("data")
    ap.add_argument("--raw")
    a = ap.parse_args(args)
    bad = 0
    for s in [SIM] + COUNTED:
        k = [row_keys(*load(a.data, p, s)) for p in ("valid", "test")]
        if min(map(len, k)) == 0:
            sys.exit("empty part for " + s)
        n = overlap(k)
        bad += n
        print("%-34s valid %8d test %8d  shared rows %d" % (s, len(k[0]), len(k[1]), n), flush=True)
    if a.raw:
        keys = {}
        for part in ("train", "valid", "test"):
            p = os.path.join(a.raw, part + ".tar")
            if os.path.exists(p):
                arc = Archive(p)
                keys[part] = np.concatenate([np.rec.fromarrays([arc.flat(r, part, "event_info", c).astype(np.uint64) for c in ("run", "orbit", "bx")]) for r in RUNS])
                print("recorded %s: %d crossings, %d different" % (part, len(keys[part]), len(np.unique(keys[part]))), flush=True)
        n = overlap(list(keys.values()))
        bad += n
        print("recorded crossings in more than one of %s: %d" % (", ".join(keys), n))
    print("split check", "FAILED" if bad else "passed")
    return bad


if __name__ == "__main__":
    sys.exit(main() != 0)
