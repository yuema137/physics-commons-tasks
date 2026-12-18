"""Split check for xenon1t-er-nr. Usage: python -I split_check.py [--data data/derived]

1. each set has its expected, non-empty size;
2. sets are pairwise disjoint by event_id;
3. with --data: sets are also disjoint by event content (hash of hit patterns and waveforms), which catches the
   same simulated event stored twice under two ids;
4. plants a leak (one train id replaced by a test id, sizes unchanged) and shows the check then fails;
5. prints the data and code versions checked.
"""
import hashlib
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
SETS = ["train", "validation", "test", "test_aux"]


def check(split, content_hash=None):
    errs = []
    for s in SETS:
        n = len(split[s])
        if n == 0 or n != split["expected_sizes"][s]:
            errs.append(f"{s}: size {n}, expected {split['expected_sizes'][s]}")
        if len(set(split[s])) != n:
            errs.append(f"{s}: duplicated ids")
    for i, a in enumerate(SETS):
        for b in SETS[i + 1:]:
            ov = set(split[a]) & set(split[b])
            if ov:
                errs.append(f"{a} and {b} share {len(ov)} event id(s)")
            if content_hash is not None:
                ha = {content_hash[e] for e in split[a]}
                hb = {content_hash[e] for e in split[b]}
                if ha & hb:
                    errs.append(f"{a} and {b} share {len(ha & hb)} identical event(s) by content")
    return errs


def hashes(datadir):
    out = {}
    for f in sorted(os.listdir(datadir)):
        if not f.endswith(".npz"):
            continue
        d = dict(np.load(os.path.join(datadir, f)))
        for i, e in enumerate(d["event_id"]):
            h = hashlib.sha256()
            h.update(d["hits_bot"][i].tobytes())
            h.update(d["hits_top"][i].tobytes())
            h.update(d["s1_raw"][d["s1_off"][i]:d["s1_off"][i + 1]].tobytes())
            h.update(d["s2_raw"][d["s2_off"][i]:d["s2_off"][i + 1]].tobytes())
            out[str(e)] = h.hexdigest()
    return out


def main():
    split = json.load(open(os.path.join(HERE, "split.json")))
    ch = None
    if "--data" in sys.argv:
        ch = hashes(sys.argv[sys.argv.index("--data") + 1])
    print("split.json sha256:", hashlib.sha256(open(os.path.join(HERE, "split.json"), "rb").read()).hexdigest())
    print("data:", split["data_source"], "| content check:", "yes" if ch else "no (pass --data data/derived)")
    print("sizes:", {s: len(split[s]) for s in SETS})
    errs = check(split, ch)
    print("real split:", "PASS" if not errs else "FAIL " + "; ".join(errs))

    planted = {k: (list(v) if isinstance(v, list) else v) for k, v in split.items()}
    planted["train"] = planted["train"][:-1] + [planted["test"][0]]  # same size: only disjointness can catch it
    perrs = check(planted, ch)
    print("planted leak (one train id replaced by a test id):", "detected: " + "; ".join(perrs) if perrs else "NOT DETECTED")
    ok = not errs and bool(perrs)
    print("SPLIT CHECK", "OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
