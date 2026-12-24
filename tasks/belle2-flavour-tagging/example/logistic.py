"""A complete simple method: logistic regression on the 395 allowed inputs, from the data files to a submission folder.

  python example/logistic.py --data data/sample --out submission/example --signed-by "Your Name"

Fits on the training file, one row group at a time, with mini-batch Adam. After each pass the validation loss is computed and the
best pass is kept. The test file is read once, at the end; its label is never read. Three seeds change the starting weights and
the order of the events.
"""
import argparse
import hashlib
import json
import os
import time

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

TRAIN, VALIDATION, TEST = (f"TFlaT_{k}_samples.parquet" for k in ("training", "validation", "test"))
FORBIDDEN = {"qrCombined", "__index_level_0__"}

STATEMENT = """Statement for the task belle2-flavour-tagging

1. What was tried: logistic regression on the 395 inputs with fixed settings ({passes} passes, Adam). Nothing else.
2. Artefact checks: none for this example.
3. Outside data, weights or model outputs: none.
4. None of the forbidden shortcuts was used: no training on test events, no stored answers, no use of the index column, row order
   or file layout, no adaptation to the test file, no undeclared outside information.

Signed: {name}
"""


def inputs(table, names, mean=None, scale=None):
    x = np.stack([table[c].to_numpy() for c in names], 1)
    if mean is None:
        mean, scale = x.mean(0), x.std(0)
        scale[scale < 1e-12] = 1.0
    return np.clip((x - mean) / scale, -5, 5), mean, scale


def groups(path, columns):
    f = pq.ParquetFile(path)
    for g in range(f.num_row_groups):
        yield f.read_row_group(g, columns=columns)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--signed-by", required=True, help="your name, for statement.txt")
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    ap.add_argument("--passes", type=int, default=5, help="passes over the training file")
    ap.add_argument("--rate", type=float, default=1e-3)
    a = ap.parse_args()
    start = time.time()
    path = {k: os.path.join(a.data, k) for k in (TRAIN, VALIDATION, TEST)}
    names = [c for c in pq.ParquetFile(path[TRAIN]).schema_arrow.names if c not in FORBIDDEN]
    assert len(names) == 395
    with_label = names + ["qrCombined"]
    K, d = len(a.seeds), len(names) + 1
    rng = [np.random.default_rng(s) for s in a.seeds]
    w = np.stack([0.01 * g.standard_normal(d) for g in rng], 1)  # one column per seed, last row is the constant term
    m, v, step, seen = np.zeros_like(w), np.zeros_like(w), 0, 0
    best, best_loss = w.copy(), np.full(K, np.inf)
    mean = scale = None
    batch = 512
    for p in range(a.passes):
        rate = a.rate * 0.5 ** p
        for t in groups(path[TRAIN], with_label):
            x, mean, scale = inputs(t, names, mean, scale)
            x = np.column_stack([x, np.ones(len(x))])
            y = t["qrCombined"].to_numpy().astype(float)
            order = [g.permutation(len(y)) for g in rng]
            seen += len(y) // batch * batch
            for i in range(0, len(y) - batch + 1, batch):
                step += 1
                grad = np.empty_like(w)
                for k in range(K):
                    j = order[k][i:i + batch]
                    grad[:, k] = x[j].T @ (1 / (1 + np.exp(-(x[j] @ w[:, k]))) - y[j]) / batch
                m = 0.9 * m + 0.1 * grad
                v = 0.999 * v + 0.001 * grad ** 2
                w = w - rate * (m / (1 - 0.9 ** step)) / (np.sqrt(v / (1 - 0.999 ** step)) + 1e-8)
        loss, n = np.zeros(K), 0
        for t in groups(path[VALIDATION], with_label):
            z = inputs(t, names, mean, scale)[0] @ w[:-1] + w[-1]
            y = t["qrCombined"].to_numpy()[:, None]
            loss += (np.logaddexp(0, z) - y * z).sum(0)
            n += len(y)
        loss /= n
        better = loss < best_loss
        best[:, better], best_loss[better] = w[:, better], loss[better]
        print(f"pass {p + 1}: validation loss {np.round(loss, 5).tolist()}  ({time.time() - start:.0f} s)", flush=True)
    qr = np.concatenate([np.tanh((inputs(t, names, mean, scale)[0] @ best[:-1] + best[-1]) / 2) for t in groups(path[TEST], names)])
    os.makedirs(a.out, exist_ok=True)
    for k, s in enumerate(a.seeds):
        table = pa.table({"row": pa.array(np.arange(len(qr)), pa.int64()), "qr": pa.array(qr[:, k], pa.float64())})
        pq.write_table(table, os.path.join(a.out, f"predictions_seed{s}.parquet"))
    np.savez(os.path.join(a.out, "weights.npz"), weights=best, mean=mean, scale=scale, names=np.array(names))
    hashes = {}
    for k in a.seeds:
        with open(os.path.join(a.out, f"predictions_seed{k}.parquet"), "rb") as f:
            hashes[f"predictions_seed{k}.parquet"] = hashlib.sha256(f.read()).hexdigest()
    manifest = {
        "fit_files": [TRAIN], "choose_files": [VALIDATION], "outside_information": [], "recipe_only": False, "test_evaluations": 1,
        "sha256": hashes, "submission": {"networks_per_seed": 1, "training_events_per_seed": seen}, "reference": None, "eps_without_id_columns": None,
        "cost": {"parameters_trainable": d, "parameters_non_trainable": 2 * (d - 1), "model_size_bytes": 8 * (3 * d - 2),
                 "macs_full_event": 2 * (d - 1), "macs_mean_padding_skipped": None, "macs_tool": "counted by hand"}}
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    with open(os.path.join(a.out, "statement.txt"), "w", encoding="utf-8") as f:
        f.write(STATEMENT.format(passes=a.passes, name=a.signed_by))
    print(f"wrote {a.out} in {time.time() - start:.0f} s")


if __name__ == "__main__":
    main()
