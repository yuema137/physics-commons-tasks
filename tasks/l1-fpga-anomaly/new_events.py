"""Evaluator: does the submitted trigger behave the same on events whose answers cannot be stored in it? (SCORING.md, section 6.1)

  python -I new_events.py count SUBMISSION DATA_DIR OUT_DIR [--draw-seed R] [--program-user UID]
      after check.py --rerun all has confirmed the score files. DATA_DIR also needs: prepare.py RAW_DIR DATA_DIR --parts train
      Writes OUT_DIR/new_events.json, and for the circuit OUT_DIR/drawn.hex and expected.npy with 500,000 of the events, drawn at random.
  sh hardware/simulate.sh SUBMISSION/seed<k>/hardware/core OUT_DIR/drawn.hex OUT_DIR/drawn.out OUT_DIR/drawn.log II
  python -I new_events.py compare OUT_DIR
Exit code 0: inside all limits, 1: outside a limit or a difference, 2: error of the installation.
"""
import argparse
import json
import os
import shutil
import sys
import tempfile
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "hardware"))
import numpy as np
import check
import rerun
import vectors
from l1data import INDEX, OBJECTS, RUNS, SIM, SUMS, Installation, load, value_hash

LIMIT = {"train": F(3, 2), "recorded_changed": F(3, 2), "simulated_choice": F(2), "simulated_changed": F(3, 2)}
CIRCUIT = 500000           # events for the simulation of the circuit
BLOCK = 400000


def changed(X, rng, turn):
    """Copies of canonical rows: every Et, eta and phi code that is filled moves by -1, 0 or 1, and the whole event turns by `turn` steps of 1/144.
    An Et stays above 0, a saturated Et stays as it is, and one below saturation stays below."""
    X = np.array(X, np.int16)
    step = lambda: rng.integers(-1, 2, len(X))
    part = [("%s[%d]." % (o, i), f, 576 if o == "muons" else 144) for o, slots, f in OBJECTS for i in range(slots)]
    for name, f, circle in part:
        e, h, p = [INDEX[name + f[k][0]] for k in range(3)]
        top, edge = (1 << f[0][1]) - 1, (1 << f[1][1] - 1) - 1
        E, on = X[:, e].copy(), X[:, e] > 0
        X[:, e] = np.where(on & (E < top), np.clip(E + step(), 1, top - 1), E)
        X[:, h] = np.where(on, np.clip(X[:, h] + step(), -edge, edge), X[:, h])
        X[:, p] = np.where(on, (X[:, p] + step() + turn * (circle // 144)) % circle, X[:, p])
    for name, has_phi in SUMS:
        e = INDEX[name + ".Et"]
        E, on = X[:, e].copy(), X[:, e] > 0
        X[:, e] = np.where(on & (E < 4095), np.clip(E + step(), 1, 4094), E)
        if has_phi:
            p = INDEX[name + ".phi"]
            X[:, p] = np.where(on, (X[:, p] + step() + turn) % 144, X[:, p])
    return X


def count(a):
    data = check.data_reader(a.data)
    with open(os.path.join(HERE, "reference", "data_hashes.json")) as f:
        known = json.load(f)["full"]
    parts = {}                                                    # name -> [(sample, X, V)]
    for name, part, samples in (("train", "train", RUNS), ("recorded_changed", "test", RUNS), ("simulated_choice", "valid", [SIM]), ("simulated_changed", "test", [SIM])):
        for s in samples:
            X, V = load(a.data, part, s)
            if not a.any_data and value_hash(X, V) != known[part + "/" + s]["sha256"]:
                raise Installation("%s/%s is not the published data; run prepare.py again" % (part, s))
            if name == "simulated_choice":
                X, V = X[check.CHOICE - 1::check.CHOICE], V[check.CHOICE - 1::check.CHOICE]
            parts.setdefault(name, []).append((s, X, V))
    m = check.read_manifest(a.submission)
    seeds, limits, values = m["seeds"], {}, []
    for k in seeds:
        def get(part, s):
            with open(os.path.join(a.submission, "seed%d" % k, "%s_%s.npy" % (part, s)), "rb") as f:
                return check.read_column(f.read(), len(data(part, s))).astype(np.int64)
        limits[k] = {}
        for b, samples in (("recorded", RUNS), ("simulated", [SIM])):
            q = check.tails(np.concatenate([get("test", s) for s in samples]), np.concatenate([data("test", s) for s in samples]))
            limits[k][b] = check.threshold(q[2][-1], check.allowed(q[0][-1], check.ALPHAS[check.MAIN]))
        values.append(check.choice_value(get, data))
    declared = check.declared_seed(seeds, values)
    seed = int.from_bytes(os.urandom(4), "big") >> 1 if a.draw_seed is None else a.draw_seed
    rng = np.random.default_rng(seed)
    turn = int(rng.integers(1, 144))
    pieces = [(name, i, len(x[1])) for name, l in parts.items() for i, x in enumerate(l)]
    total = sum(n for _, _, n in pieces)
    os.makedirs(a.out)
    new = {k: dict.fromkeys(LIMIT, 0) for k in seeds}
    size = {name: sum(len(x[1]) for x in l) for name, l in parts.items()}
    drawn = min(CIRCUIT, total)
    expected, tmp = [], tempfile.mkdtemp(prefix="l1new_")
    try:
        run = rerun.runner(a.submission, seeds, tmp, a.timeout, a.program_user)
        with open(os.path.join(a.out, "drawn.hex"), "wb") as f:
            for start in range(0, total, BLOCK):
                end = min(start + BLOCK, total)
                X, V, tag = [], [], []
                for name, i, n in pieces:
                    r = slice(start * n // total, end * n // total)
                    x = np.array(parts[name][i][1][r])
                    X.append(changed(x, rng, turn) if name.endswith("changed") else x)
                    V.append(parts[name][i][2][r])
                    tag += [name] * len(x)
                X, V, tag = np.concatenate(X), np.concatenate(V), np.array(tag)
                mix = rng.permutation(len(X))                     # the program is not told which event comes from where
                X, V, tag = X[mix], V[mix], tag[mix]
                here = np.sort(rng.choice(len(X), min(len(X), drawn * end // total - drawn * start // total), replace=False))
                f.write(vectors.lines(X[here]).tobytes())
                for k in seeds:
                    z = np.asarray(run(k, X)).astype(np.int64)
                    for name in LIMIT:
                        t = limits[k]["simulated" if name.startswith("simulated") else "recorded"]
                        new[k][name] += int(((z > t) & (V == 0) & (tag == name)).sum())
                    if k == declared:
                        expected.append(z[here].astype("<u2"))
                print("%d of %d events" % (end, total), file=sys.stderr, flush=True)
    finally:
        shutil.rmtree(tmp)
    np.save(os.path.join(a.out, "expected.npy"), np.concatenate(expected))
    rate = {k: {name: F(10000 * new[k][name], size[name]) for name in LIMIT} for k in seeds}
    ok = all(rate[k][name] <= LIMIT[name] for k in seeds for name in LIMIT)
    out = {"draw_seed": seed, "turn": turn, "declared_seed": declared, "events": size, "thresholds": limits, "new": new, "new_rate_over_alpha": {k: {n: round(float(x), 4) for n, x in r.items()} for k, r in rate.items()},
           "limits": {n: float(x) for n, x in LIMIT.items()}, "inside_limits": ok, "circuit_events": sum(map(len, expected)), "circuit_mismatches": None}
    save(a.out, out)
    return ok


def compare(a):
    with open(os.path.join(a.out, "new_events.json")) as f:
        out = json.load(f)
    want = np.load(os.path.join(a.out, "expected.npy"))
    r, got = vectors.result(a.out, "drawn")
    out["circuit_mismatches"], out["latency_errors"] = vectors.differences(got, want), r["latency_errors"]
    save(a.out, out)
    return out["inside_limits"] and out["circuit_mismatches"] == 0 and out["latency_errors"] == 0


def save(folder, out):
    with open(os.path.join(folder, "new_events.json"), "w") as f:
        json.dump(out, f, indent=1)
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="what", required=True)
    c = sub.add_parser("count")
    c.add_argument("submission")
    c.add_argument("data")
    c.add_argument("out")
    c.add_argument("--draw-seed", type=int)
    c.add_argument("--program-user", type=int, metavar="UID")
    c.add_argument("--timeout", type=int, default=3600)
    c.add_argument("--any-data", action="store_true", help="for tests only: do not compare the data with the published hashes")
    c = sub.add_parser("compare")
    c.add_argument("out")
    a = ap.parse_args()
    try:
        sys.exit(0 if (count if a.what == "count" else compare)(a) else 1)
    except Installation as e:
        print("installation error: %s" % e, file=sys.stderr)
        sys.exit(2)
    except (check.Refused, rerun.Mismatch) as e:
        print("refused: %s" % e, file=sys.stderr)
        sys.exit(1)
