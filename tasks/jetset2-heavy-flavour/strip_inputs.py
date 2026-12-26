"""Write copies of the test files that hold only the allowed input fields (whitelist.json). The evaluator runs the model on these.

  python strip_inputs.py --source DIR_OR_URL --index files.json --out stripped
  python strip_inputs.py ... --match ttbar_0 --perturb P1 --out stripped_P1        # stress tests of metric M9"""
import argparse
import json
import os

import h5py
import numpy as np

from remote import add_options, limit, open_file

HERE = os.path.dirname(os.path.abspath(__file__))
WHITELIST = json.load(open(os.path.join(HERE, "whitelist.json")))
BLOCK = 50_000


def mix(x):
    """splitmix64 finaliser on uint64 arrays."""
    x = (x + np.uint64(0x9E3779B97F4A7C15)).astype(np.uint64)
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    return x ^ (x >> np.uint64(31))


def perturb(kind, obj, a, start):
    if kind == "P1" and obj == "tracks":                          # drop 5% of the tracks, chosen from (row, position)
        pos = np.arange(start, start + len(a), dtype=np.uint64)[:, None] * np.uint64(64) + np.arange(a.shape[1], dtype=np.uint64)
        a[mix(pos) % np.uint64(20) == 0] = np.zeros((), a.dtype)
    if kind == "P2":
        for n in a.dtype.names:
            if obj == "tracks" and n in ("d0Uncertainty", "z0SinThetaUncertainty", "d0RelativeToBeamspotUncertainty", "z0RelativeToBeamspotUncertainty"):
                a[n] *= np.float32(1.1)
            if n in ("lifetimeSignedD0Significance", "lifetimeSignedZ0SinThetaSignificance", "d0RelativeToBeamspotSignificance"):
                a[n] /= np.float32(1.1)
    if kind == "P3" and obj == "flows":
        for n in ("pt", "energy"):
            a[n] = np.where(a["isCharged"], a[n], a[n] * np.float32(1.05))
    return a


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    add_options(ap)
    ap.add_argument("--index", default=os.path.join(HERE, "files.json"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--match", default="")
    ap.add_argument("--perturb", choices=["P1", "P2", "P3"])
    a = ap.parse_args()
    limit(a.connections)
    os.makedirs(a.out, exist_ok=True)
    for e in json.load(open(a.index))["test"]:
        dst = os.path.join(a.out, os.path.basename(e["name"]))
        if a.match not in e["name"]:
            continue
        made = f"{e['name']};{e['rows']};{e.get('adler32') or e.get('value_sha256', '')};{a.perturb}"
        if os.path.exists(dst):
            with h5py.File(dst, "r") as g:
                if g.attrs.get("made") != made:
                    raise SystemExit(f"{dst} was made from other data or with another perturbation; delete it or choose another --out")
            continue
        f, reader = open_file(a.source, e["name"])
        with h5py.File(dst + ".part", "w") as g:
            g.attrs["made"] = made
            for obj, fields in WHITELIST.items():
                read = reader(obj)
                dt = np.dtype([(n, f[obj].dtype[n]) for n in fields])
                d = g.create_dataset(obj, f[obj].shape, dt, chunks=(1000,) + f[obj].shape[1:], compression="gzip", compression_opts=1)
                for s in range(0, e["rows"], BLOCK):
                    x = read(s, min(s + BLOCK, e["rows"]), fields)
                    y = np.zeros(x.shape, dt)
                    for n in fields:
                        y[n] = x[n]
                    d[s:s + len(y)] = perturb(a.perturb, obj, y, s)
        os.replace(dst + ".part", dst)
        print("stripped", os.path.basename(dst), flush=True)


if __name__ == "__main__":
    main()
