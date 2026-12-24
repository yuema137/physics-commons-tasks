"""Run a submitted model on stripped test files and write predictions. This is the call the evaluator makes.

  python run_model.py --model SUBMISSION/model --seed 1 --inputs stripped --out SUBMISSION/seed_1 [--batch 10000] [--shuffle 7] [--device cpu]

Interface: the model directory holds `model.py` with

    load(seed: int, device: str) -> object with predict(batch) -> numpy float32 array (n, 4)

`batch` is a dict of numpy structured arrays with n rows: jets (n,), tracks (n, 40), electrons (n, 10), flows (n, 50), holding exactly the
fields of whitelist.json in their stored types and units (MeV). The columns of the result are the probabilities of b, c, light and tau.
A finished file is kept when the command is repeated; an interruption loses at most the file in progress.
The model sees no file name, row number or label, and must treat each row on its own."""
import argparse
import hashlib
import importlib.util
import json
import os
import sys

import h5py
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
WHITELIST = json.load(open(os.path.join(HERE, "whitelist.json")))
NAMES = ("p_b", "p_c", "p_light", "p_tau")
BLOCK = 100_000
sys.dont_write_bytecode = True                                    # no __pycache__ in the submission


def load_model(path, seed, device):
    path = os.path.abspath(path)
    sys.path.insert(0, path)
    spec = importlib.util.spec_from_file_location("submitted_model", os.path.join(path, "model.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.load(seed, device)


def fingerprint(a):
    """Identifies model, seed and settings. A finished file is kept only if it was made with the same ones."""
    d = hashlib.sha256()
    for root, ds, fs in sorted(os.walk(a.model)):
        for n in sorted(fs):
            if not n.endswith(".pyc"):
                with open(os.path.join(root, n), "rb") as f:
                    d.update(f"{os.path.relpath(os.path.join(root, n), a.model)}:{hashlib.file_digest(f, 'sha256').hexdigest()};".encode())
    d.update(f"{a.seed};{a.batch};{a.shuffle};{a.device}".encode())
    return d.hexdigest()


def read(f, a, b):
    for k, v in WHITELIST.items():
        if set(f[k].dtype.names) != set(v):
            raise SystemExit(f"{k} does not hold exactly the allowed fields; run strip_inputs.py first")
    return {k: f[k][a:b] for k in WHITELIST}


def predict(model, x, batch, order):
    n = len(x["jets"])
    out = np.zeros((n, 4), np.float32)
    for s in range(0, n, batch):
        i = order[s:s + batch]
        p = np.asarray(model.predict({k: v[i] for k, v in x.items()}))
        if p.shape != (len(i), 4) or p.dtype != np.float32:
            raise SystemExit(f"predict returned {p.dtype} {p.shape}, expected float32 ({len(i)}, 4)")
        out[i] = p
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--seed", type=int, required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--batch", type=int, default=10_000)
    ap.add_argument("--shuffle", type=int, help="shuffle the rows inside each block with this random seed, and undo it afterwards")
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--match", default="")
    a = ap.parse_args()
    model = load_model(a.model, a.seed, a.device)
    os.makedirs(a.out, exist_ok=True)
    made = fingerprint(a)
    for name in sorted(os.listdir(a.inputs)):
        dst = os.path.join(a.out, name)
        if not name.endswith(".h5") or a.match not in name:
            continue
        src = os.path.join(a.inputs, name)
        with h5py.File(src, "r") as f:
            run = f"{made};{f.attrs.get('made', '')};{f['jets'].shape[0]}"
        if os.path.exists(dst):
            with h5py.File(dst, "r") as f:
                if f.attrs.get("made") != run:
                    raise SystemExit(f"{dst} was made with another model, other inputs or other settings; delete it or choose another --out")
            print("already done", name, flush=True)
            continue
        with h5py.File(src, "r") as f, h5py.File(dst + ".part", "w") as g:
            n = f["jets"].shape[0]
            g.attrs["made"] = run
            d = [g.create_dataset(k, (n,), "<f4") for k in NAMES]
            for s in range(0, n, BLOCK):
                x = read(f, s, min(s + BLOCK, n))
                m = len(x["jets"])
                order = np.arange(m) if a.shuffle is None else np.random.default_rng([a.shuffle, s]).permutation(m)
                p = predict(model, x, a.batch, order)
                for i in range(4):
                    d[i][s:s + m] = p[:, i]
        os.replace(dst + ".part", dst)
        print("predicted", name, flush=True)


if __name__ == "__main__":
    main()
