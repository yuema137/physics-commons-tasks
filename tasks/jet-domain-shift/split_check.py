"""Split check for jet-domain-shift.

1. each set has the expected, non-empty size;
2. the sets are pairwise disjoint at the unit (file) level, including the JetClass file stems;
3. a planted leak (one test unit moved into the unlabelled pretraining pool) makes the check fail;
4. prints the data and code versions checked.
Optionally (--key) checks that the answer key covers exactly the test units with 100k jets each.
Usage: python -I split_check.py [--key work/answer_key.npz]
"""
import copy
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def stem(u):
    return os.path.basename(u).replace(".root", "")


def check(split):
    errs = []
    lt = split["labelled_train"]["units"]
    pool = split["unlabelled_pretrain_pool"]["units"]
    test = split["test"]["units"]
    if sorted(lt) != ["g.hdf5", "q.hdf5", "t.hdf5"]:
        errs.append("labelled_train must be exactly JetNet g, q, t")
    if len(test) != 40 or sum(u.startswith("TTBar_") for u in test) != 20:
        errs.append(f"test must be 20 TTBar + 20 ZJetsToNuNu files, got {len(test)}")
    if len(pool) != 105:
        errs.append(f"unlabelled pool must hold 100 train + 5 validation QCD files, got {len(pool)}")
    if any(not stem(u).startswith("ZJetsToNuNu_") for u in pool):
        errs.append("unlabelled pool contains a non-QCD file")
    if any(u.startswith("test_20M/") for u in pool):
        errs.append("unlabelled pool contains a test_20M member")
    for a, b, name in ((set(map(stem, pool)), set(test), "pool/test"),
                       (set(lt), set(test) | set(map(stem, pool)), "jetnet/jetclass")):
        inter = a & b
        if inter:
            errs.append(f"{name} overlap: {sorted(inter)[:3]}")
    if len(set(test)) != len(test) or len(set(pool)) != len(pool):
        errs.append("duplicated unit")
    return errs


def main():
    path = os.path.join(HERE, "split.json")
    raw = open(path, "rb").read()
    split = json.loads(raw)
    print("split.json sha256", hashlib.sha256(raw).hexdigest())
    print("split_check.py sha256", hashlib.sha256(open(__file__, "rb").read()).hexdigest())
    print("data: JetNet zenodo:6975118 v2; JetClass zenodo:6619768 v1.0.0")
    errs = check(split)
    if "--key" in sys.argv:
        import numpy as np
        key = np.load(sys.argv[sys.argv.index("--key") + 1])
        if sorted(key["files"]) != sorted(split["test"]["units"]) or (key["n"] != 100000).any():
            errs.append("answer key does not match the test units")
    print("real split:", "PASS" if not errs else f"FAIL {errs}")
    leak = copy.deepcopy(split)
    moved = [u for u in leak["test"]["units"] if u.startswith("ZJetsToNuNu_")][0]  # passes the QCD-only rule
    leak["unlabelled_pretrain_pool"]["units"][0] = "train_100M/" + moved + ".root"
    lerrs = check(leak)
    print(f"planted leak ({moved} moved into the pretraining pool):", "FAIL (as required)" if lerrs else "PASS (BAD)")
    ok = not errs and bool(lerrs)
    print("split check", "OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
