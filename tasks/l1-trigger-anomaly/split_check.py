"""Split check for l1-trigger-anomaly. Run with `python -I split_check.py [--skip-sha256]`.

1. verifies the pinned files against data_manifest.json (size, sha256);
2. recomputes the event keys, applies the split rule, and asserts each set has the size and key digest in
   split.json (non-empty);
3. asserts train_background is disjoint from test_background and from every signal set at the unit (key) level;
4. verifies the decoded cache/ arrays equal the recomputed sets (so check.py scores exactly these units);
5. plants a leak (moves one test unit into train) and shows that the check then fails;
6. prints the data and code versions checked.
"""
import argparse
import hashlib
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reference"))
sys.path.insert(0, HERE)
import reader  # noqa: E402
from make_split import digest, in_test  # noqa: E402


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 24), b""):
            h.update(b)
    return h.hexdigest()


def check_sets(keys, expected):
    """keys: dict set name -> array of keys. Returns list of failures."""
    fails = []
    for name, exp in expected.items():
        k = keys[name]
        if len(k) == 0:
            fails.append(f"{name} empty")
        if len(k) != exp["events"]:
            fails.append(f"{name}: {len(k)} events, expected {exp['events']}")
        if digest(k) != exp["keys_sha256"]:
            fails.append(f"{name}: key digest differs from split.json")
    tr = set(keys["train_background"].tolist())
    for name in keys:
        if name == "train_background":
            continue
        ov = tr & set(keys[name].tolist())
        if ov:
            fails.append(f"train_background and {name} share {len(ov)} unit(s)")
    # every train key must satisfy the train rule
    bad = in_test(keys["train_background"]).sum()
    if bad:
        fails.append(f"{bad} train unit(s) violate the split rule")
    return fails


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--skip-sha256", action="store_true")
    a = ap.parse_args()
    man = json.load(open(os.path.join(HERE, "data_manifest.json")))
    split = json.load(open(os.path.join(HERE, "split.json")))
    ok = True
    for f in man["files"]:
        p = os.path.join(reader.DATA, f["name"])
        size_ok = os.path.getsize(p) == f["bytes"]
        sha_ok = True if a.skip_sha256 else sha256(p) == f["sha256"]
        print(f"data {f['record']} {f['name']}: size {'ok' if size_ok else 'BAD'}, "
              f"sha256 {'skipped' if a.skip_sha256 else ('ok' if sha_ok else 'BAD')}")
        ok &= size_ok and sha_ok

    x = reader.load_flat("background")
    kb = reader.event_keys(x)
    t = in_test(kb)
    keys = {"train_background": kb[~t], "test_background": kb[t]}
    cache_ok = True
    c = os.path.join(HERE, "cache")
    if os.path.isdir(c):
        cache_ok &= np.array_equal(np.load(os.path.join(c, "train_background.npy"), mmap_mode="r"), x[~t])
        cache_ok &= np.array_equal(np.load(os.path.join(c, "test_background.npy"), mmap_mode="r"), x[t])
    del x
    for s in reader.SIGNALS:
        xs = reader.load_flat(s)
        keys["test_" + s] = reader.event_keys(xs)
        if os.path.isdir(c):
            cache_ok &= np.array_equal(np.load(os.path.join(c, f"test_{s}.npy")), xs)
    print("cache matches recomputed sets:", cache_ok if os.path.isdir(c) else "no cache present")
    ok &= bool(cache_ok)

    fails = check_sets(keys, split["sets"])
    for name in split["sets"]:
        print(f"set {name}: {len(keys[name])} events, {len(set(keys[name].tolist()))} unique units")
    print("split check:", "PASS" if not fails else "FAIL " + "; ".join(fails))
    ok &= not fails

    # planted leak: one test-background unit and one signal event moved into train
    leak = dict(keys)
    leak["train_background"] = np.concatenate([keys["train_background"], keys["test_background"][:1]])
    lf = check_sets(leak, split["sets"])
    print("planted leak (test background unit into train):", "detected: " + "; ".join(lf) if lf else "NOT DETECTED")
    leak2 = dict(keys)
    leak2["train_background"] = np.concatenate([keys["train_background"][:-1], keys["test_Ato4l"][:1]])
    lf2 = check_sets(leak2, split["sets"])
    print("planted leak (signal event into train):", "detected: " + "; ".join(lf2) if lf2 else "NOT DETECTED")
    ok &= bool(lf) and bool(lf2)

    try:
        rev = subprocess.run(["git", "-C", HERE, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    except Exception:  # noqa: BLE001
        rev = "unknown"
    code = hashlib.sha256(open(os.path.join(HERE, "make_split.py"), "rb").read()
                          + open(os.path.join(HERE, "reference", "reader.py"), "rb").read()).hexdigest()[:16]
    print(f"data: {man['version']}; records {[f['record'] for f in man['files']]}")
    print(f"code: git {rev or 'unknown'}; sha256(make_split.py+reader.py)[:16] = {code}")
    print("RESULT:", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
