"""Draw the level 1 verification subset (task.md section 12).

subset = 20,000 test jets (4.95 % of all 404,000), drawn without replacement with a PRNG seeded by
HMAC-SHA256(secret, submission commit hash). The evaluator feeds these jets to the submitted inference code in
the drawn (random) order, in batches of at most 32, never in file order, and compares with predictions.csv.

Usage: python -I level1_subset.py SECRET_FILE COMMIT_HASH [--n 20000]   -> prints the row numbers as JSON
"""
import argparse
import hashlib
import hmac
import json
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def draw(secret: bytes, commit: str, n: int = 20000):
    seed = hmac.new(secret.strip(), commit.strip().encode(), hashlib.sha256).digest()
    rng = np.random.Generator(np.random.PCG64(int.from_bytes(seed, "big")))
    n_test = json.load(open(os.path.join(HERE, "split.json")))["sets"]["test"]["n"]
    return sorted(rng.choice(n_test, size=n, replace=False).tolist(), key=lambda _: rng.random())


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("secret_file")
    ap.add_argument("commit")
    ap.add_argument("--n", type=int, default=20000)
    a = ap.parse_args()
    print(json.dumps(draw(open(a.secret_file, "rb").read(), a.commit, a.n)))
