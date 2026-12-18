"""Split check for `top-tagging`.

Unit of independence: the jet (one jet per simulated event). The official split is by file (train.h5 / val.h5 /
test.h5); unit ids are '<split>-<row>'. Because ids are file positions, disjointness of ids is trivial, so this check
also compares the jets themselves: every jet is fingerprinted by a 64-bit BLAKE2b hash of its 200 x 4 constituent
four-vector (float32 bytes), and the sets must not share a fingerprint.

  1. each set has the size given in split.json and is non-empty;
  2. the test set shares no id with train or val, and shares jet content with train or val in exactly the 6,296
     documented duplicate rows of split.json (`duplicate_rows`, a known property of the published files); any other
     shared jet is an error. train/val sharing is a warning;
  3. a planted leak (one test jet copied into train) makes the check fail;
  4. prints the data checksums and code version it checked.

Usage: python -I split_check.py [--data DATA_DIR]      exit code 0 = pass
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reference"))
from reader import load  # noqa: E402


def fingerprints(path, n, chunk=100000):
    out = np.empty(n, dtype=np.uint64)
    for s in range(0, n, chunk):
        p4 = np.ascontiguousarray(load(path, s, min(n, s + chunk), n_const=200)["p4"])
        for k, row in enumerate(p4.reshape(len(p4), -1)):
            out[s + k] = int.from_bytes(hashlib.blake2b(row.tobytes(), digest_size=8).digest(), "little")
    return out


def check(sets, fp, ids):
    """Errors: wrong sizes; any shared id; any test jet identical to a train/val jet other than the documented
    duplicate rows. train/val sharing is reported as a warning only (val is optional)."""
    errors, warnings = [], []
    for name, spec in sets.items():
        if spec["n"] <= 0 or len(fp[name]) != spec["n"]:
            errors.append(f"{name}: expected {spec['n']} jets, found {len(fp[name])}")
    documented = set(int(r) for r in sets["test"].get("duplicate_rows", []))
    seen = np.isin(fp["test"], np.concatenate([fp["train"], fp["val"]]))
    test_rows = np.array([int(i.split("-")[1]) for i in ids["test"]])
    found = set(test_rows[seen].tolist())
    if found != documented:
        errors.append(f"test jets identical to train/val jets: {len(found)} found, {len(documented)} documented, "
                      f"{len(found - documented)} undocumented")
    for a, b in (("train", "test"), ("val", "test"), ("train", "val")):
        n_id = len(set(ids[a]) & set(ids[b]))
        if n_id:
            errors.append(f"{a}/{b}: {n_id} shared ids")
    n_tv = len(np.intersect1d(fp["train"], fp["val"]))
    if n_tv:
        warnings.append(f"train/val: {n_tv} identical jets")
    return errors, warnings


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", default=os.path.normpath(os.path.join(HERE, "..", "..", "toptag", "data")))
    a = ap.parse_args()
    split = json.load(open(os.path.join(HERE, "split.json")))
    man = json.load(open(os.path.join(HERE, "data_manifest.json")))
    sets = split["sets"]
    print("data:", man["source"], "|", man["version"])
    for f in man["files"]:
        print(f"  {f['name']} sha256 {f['sha256']} (from data_manifest.json; check.py verifies test.h5)")
    code = hashlib.sha256(open(__file__, "rb").read()).hexdigest()[:16]
    print("split_check.py sha256[:16]", code)

    fp, ids = {}, {}
    for name, spec in sets.items():
        lo, hi = spec["rows"]
        full = fingerprints(os.path.join(a.data, spec["file"]), hi)
        keep = np.ones(hi, dtype=bool)
        keep[:lo] = False
        fp[name] = full[keep]
        ids[name] = [f"{name}-{r}" for r in np.flatnonzero(keep)]
        if spec.get("duplicate_rows"):
            print(f"{name}: {len(spec['duplicate_rows'])} documented rows identical to a train/val jet (scored; finding)")
    for name in sets:
        d = len(fp[name]) - len(np.unique(fp[name]))
        print(f"{name}: {len(fp[name])} jets, {d} redundant copies inside the set (reported, not an error)")
        agg = hashlib.sha256(np.sort(fp[name]).tobytes()).hexdigest()
        if "fingerprint" in sets[name] and sets[name]["fingerprint"] != agg:
            print(f"FAIL {name}: content fingerprint {agg} != split.json {sets[name]['fingerprint']}")
            sys.exit(1)

    errors, warnings = check(sets, fp, ids)
    for w in warnings:
        print("warning (allowed):", w)
    print("real split:", "PASS" if not errors else "FAIL " + "; ".join(errors))

    # planted leak: move one scored test jet into train (its content and its id)
    planted, pids = dict(fp), dict(ids)
    dup = set(int(r) for r in sets["test"].get("duplicate_rows", []))
    j = next(r for r in range(12345, len(ids["test"])) if r not in dup)
    planted["train"] = np.append(fp["train"][:-1], fp["test"][j])
    pids["train"] = ids["train"][:-1] + [ids["test"][j]]
    perrors, _ = check(sets, planted, pids)
    print(f"planted leak ({ids['test'][j]} moved into train):", "detected: " + "; ".join(perrors) if perrors else "NOT DETECTED")
    ok = not errors and bool(perrors)
    print("split check", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
