"""Build the canonical arrays from the archives.

  python -I prepare.py RAW_DIR DATA_DIR                      test and valid, counted signals and backgrounds (about 5 GB)
  python -I prepare.py RAW_DIR DATA_DIR --parts train        recorded zero bias for unsupervised training (about 4 GB)
  python -I prepare.py RAW_DIR DATA_DIR --sample             every 20th row only (about 0.2 GB); gives no level
  add --all-signals to build the signals that are reported and not counted
The archives are read in blocks, so the memory does not grow with the size of a sample.
The value hashes are compared with reference/data_hashes.json.
"""
import argparse
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
from l1data import ARCHIVES, Archive, COUNTED, EXCLUDED, N_COL, RUNS, SIM, canonical, file_sha256, pileup_hash, read_blocks, sample_rows


def open_npy(path, dtype, shape):
    """A .npy file with its header written; the rows follow in C order."""
    f = open(path, "wb")
    np.lib.format.write_array_header_1_0(f, {"descr": np.lib.format.dtype_to_descr(dtype), "fortran_order": False, "shape": shape})
    return f


ap = argparse.ArgumentParser()
ap.add_argument("raw")
ap.add_argument("out")
ap.add_argument("--parts", nargs="+", default=["test", "valid"], choices=["train", "valid", "test"])
ap.add_argument("--sample", action="store_true")
ap.add_argument("--all-signals", action="store_true")
ap.add_argument("--hash-only", action="store_true", help="write hashes, keep no arrays")
ap.add_argument("--write-hashes", help="write the hashes to this file instead of comparing them")
a = ap.parse_args()
known = {}
p = os.path.join(HERE, "reference", "data_hashes.json")
if os.path.exists(p) and not a.write_hashes:
    known = json.load(open(p))["sample" if a.sample else "full"]
found, bad = {}, 0
for part in a.parts:
    tar = os.path.join(a.raw, part + ".tar")
    if not os.path.isfile(tar):
        sys.exit("missing archive %s; run download.py" % tar)
    if file_sha256(tar) != ARCHIVES[part + ".tar"]:
        sys.exit(tar + ": wrong SHA-256; run download.py")
    arc = Archive(tar)
    os.makedirs(os.path.join(a.out, part), exist_ok=True)
    for s in arc.samples():
        if s in EXCLUDED or not (a.all_signals or s in RUNS + [SIM] + COUNTED):
            continue
        n = arc.rows(s, part)
        keep = sample_rows(n) if a.sample else None
        rows = len(keep) if a.sample else n
        name = os.path.join(a.out, part, s)
        out = None if a.hash_only else open_npy(name + ".x.npy.tmp", np.dtype(np.int16), (rows, N_COL))
        h, menu, start = hashlib.sha256(), [], 0
        for X, V in read_blocks(arc, s, part):
            m = len(V)
            if a.sample:
                k = keep[(keep >= start) & (keep < start + m)] - start
                X, V = X[k], V[k]
            X = canonical(X).astype("<i2").tobytes()
            h.update(X)
            if out:
                out.write(X)
            menu.append(V)
            start += m
        V = np.concatenate(menu)
        if start != n or len(V) != rows:
            sys.exit("%s: row count" % s)
        h.update(V.tobytes())                          # same value as l1data.value_hash
        key = part + "/" + s
        found[key] = {"rows": rows, "menu": int(V.sum()), "sha256": h.hexdigest()}
        pv = None
        if s == SIM:
            pv = arc.flat(s, part, "event_info", "nPV_True").astype(np.int64)
            pv = pv[keep] if a.sample else pv
            found[key]["pileup_sha256"] = pileup_hash(pv)
        ok = "not listed" if key not in known else "ok" if known[key] == found[key] else "MISMATCH"
        bad += ok == "MISMATCH"
        print(key, found[key]["rows"], found[key]["menu"], found[key]["sha256"][:16], ok, flush=True)
        if out:
            out.close()
            os.replace(name + ".x.npy.tmp", name + ".x.npy")
            np.save(name + ".v.npy", V)
            if pv is not None:
                np.save(name + ".pv.npy", pv)
if a.write_hashes:
    json.dump(found, open(a.write_hashes, "w"), indent=1, sort_keys=True)
if bad:
    sys.exit("%d arrays differ from the published hashes" % bad)
