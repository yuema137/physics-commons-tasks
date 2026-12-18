"""Check split.json: non-empty sets of the expected size, pairwise disjoint at the run level, test runs
strictly later than train runs, membership consistent with the skim; then plant a leak (one test run
copied into train) and show that the check fails.

Usage: python -I split_check.py [split.json] [work/skim.npz]
"""
import copy
import json
import os
import subprocess
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dimuon as D  # noqa: E402

EXPECTED = {"train": 35, "validation": 11, "test": 13}


def check(split, d=None):
    errs = []
    sets = {k: set(split[k]["runs"]) for k in EXPECTED}
    for k, n in EXPECTED.items():
        if len(split[k]["runs"]) != n or len(sets[k]) != n:
            errs.append(f"{k}: expected {n} distinct runs, found {len(split[k]['runs'])} ({len(sets[k])} distinct)")
    names = list(EXPECTED)
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            inter = sets[names[i]] & sets[names[j]]
            if inter:
                errs.append(f"{names[i]} and {names[j]} share runs {sorted(inter)}")
    if sets["train"] and sets["test"] and max(sets["train"]) >= min(sets["test"]):
        errs.append("time order violated: a train run is not earlier than every test run")
    if d is not None:
        allruns = set(int(r) for r in np.unique(d["run"]))
        union = set().union(*sets.values())
        if union != allruns:
            errs.append(f"split does not cover exactly the runs of the skim ({len(union)} vs {len(allruns)})")
        for k in EXPECTED:
            n = int(np.isin(d["run"], sorted(sets[k])).sum())
            if n != split[k]["n_pairs"]:
                errs.append(f"{k}: n_pairs {split[k]['n_pairs']} does not match skim ({n})")
    return errs


def main():
    sp_path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "split.json")
    sk_path = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "work", "skim.npz")
    split = json.load(open(sp_path))
    d = D.load_skim(sk_path) if os.path.exists(sk_path) else None
    man = json.load(open(os.path.join(HERE, "data_manifest.json")))
    try:
        commit = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True,
                                text=True).stdout.strip() or "n/a"
    except Exception:  # noqa: BLE001
        commit = "n/a"
    print(f"data: {man['source']} ({man['doi']}), {len(man['files'])} files; skim "
          f"{'digest ' + D.skim_digest(d)[:16] if d is not None else 'not found (membership-only check)'}; code commit {commit}")
    for k in EXPECTED:
        print(f"  {k}: {split[k]['n_runs']} runs, {split[k]['n_pairs']} pairs, runs {min(split[k]['runs'])}..{max(split[k]['runs'])}")
    errs = check(split, d)
    if errs:
        print("SPLIT CHECK FAILED:", *errs, sep="\n  ")
        sys.exit(1)
    print("split check passed")
    leaked = copy.deepcopy(split)
    moved = leaked["test"]["runs"][0]
    leaked["train"]["runs"].append(moved)
    errs = check(leaked)
    if not errs:
        print("PLANTED LEAK NOT DETECTED")
        sys.exit(1)
    print(f"planted leak (test run {moved} copied into train) detected:", *errs, sep="\n  ")
    print("OK")


if __name__ == "__main__":
    main()
