"""Input words at the edges of the number ranges, with the score of an integer network of example/net.py.

  python -I hardware/edge_vectors.py MODEL.json OUT_DIR       writes edge.hex (input words) and edge.expected (scores)
Contents: all fields 0; all bits 1; all fields at their largest and at their smallest code; every field alone at its largest, smallest, 1 and -1;
20,000 words with each field drawn from {0, 1, largest, smallest, -1}; 20,000 words of random bits.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
for d in (HERE, os.path.join(HERE, ".."), os.path.join(HERE, "..", "example")):
    sys.path.insert(0, d)
import numpy as np
from l1data import COLS, N_COL
import net
from vectors import pack


def words():
    hi = np.array([(1 << b - s) - 1 for _, b, s in COLS])
    lo = np.array([-(1 << b - 1) if s else 0 for _, b, s in COLS])
    one = np.array([-1 if s else 1 for _, _, s in COLS])
    ones = np.where(lo < 0, -1, hi)
    rows = [0 * hi, ones, hi, lo]
    for v in (hi, lo, 0 * hi + 1, one):
        rows += list(np.diag(v))
    rng = np.random.default_rng(20261223)
    pool = np.stack([0 * hi, 0 * hi + 1, hi, lo, one])
    a = pool[rng.integers(0, 5, (20000, N_COL)), np.arange(N_COL)]
    b = rng.integers(lo, hi + 1, (20000, N_COL))
    return np.concatenate([np.array(rows), a, b]).astype(np.int16)


if __name__ == "__main__":
    X = words()
    os.makedirs(sys.argv[2], exist_ok=True)
    with open(os.path.join(sys.argv[2], "edge.hex"), "wb") as f:
        f.write(np.hstack([pack(X), np.full((len(X), 1), 10, np.uint8)]).tobytes())
    y = net.score(net.load(sys.argv[1]), X)
    with open(os.path.join(sys.argv[2], "edge.expected"), "w") as f:
        f.writelines("%04x\n" % v for v in y)
    print(len(X), "words, scores", y.min(), "to", y.max(), "different", len(np.unique(y)))
