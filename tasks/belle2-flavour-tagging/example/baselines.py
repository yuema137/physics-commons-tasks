"""Two simple methods on the 395 allowed inputs, from the data files to a submission folder. They set the value of level L1 (task.md section 9).

  python example/baselines.py --method trees --data data/sample --out submission/trees --signed-by "Your Name"      (needs: pip install lightgbm==4.6.0)
  python example/baselines.py --method dense --data data/sample --out submission/dense --signed-by "Your Name"      (needs: pip install torch==2.9.1)

trees: gradient-boosted trees (LightGBM) with common settings. dense: a plain network with four hidden layers. Neither was tuned.
Fits on the training file; the validation loss only decides when to stop. The test file is read once, at the end; its label is never read.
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
TREES = {"objective": "binary", "learning_rate": 0.1, "num_leaves": 255, "max_bin": 63, "min_data_in_leaf": 100, "feature_fraction": 0.5,
         "bagging_fraction": 0.8, "bagging_freq": 1, "verbosity": -1}
ROUNDS, STOP = 1500, 30          # trees: largest number, and rounds without a better validation loss
WIDTH, LAYERS, EPOCHS, BATCH, RATE = 300, 4, 15, 2048, 1e-3   # dense: the rate falls to 0 along a cosine

STATEMENT = """Statement for the task belle2-flavour-tagging

1. What was tried: the method '{method}' of example/baselines.py with fixed settings. Nothing else.
2. Artefact checks: none for this example.
3. Outside data, weights or model outputs: none.
4. None of the forbidden shortcuts was used: no training on test events, no stored answers, no use of the index column, row order
   or file layout, no adaptation to the test file, no undeclared outside information.

Signed: {name}
"""


def read(path, names, label):
    f = pq.ParquetFile(path)
    x, y, at = np.empty((f.metadata.num_rows, len(names)), np.float32), np.empty(f.metadata.num_rows, np.float32), 0
    for g in range(f.num_row_groups):
        t = f.read_row_group(g, columns=names + (["qrCombined"] if label else []))
        for j, c in enumerate(names):
            x[at:at + len(t), j] = t[c].to_numpy()
        if label:
            y[at:at + len(t)] = t["qrCombined"].to_numpy()
        at += len(t)
    return x, y if label else None


def log_loss(z, y):
    return float(np.mean(np.logaddexp(0, z.astype(np.float64)) - y * z))


def trees(seeds, train, valid, log):
    import lightgbm as lgb
    data = lgb.Dataset(train[0], train[1], params={"max_bin": TREES["max_bin"]}, free_raw_data=False)
    check = lgb.Dataset(valid[0], valid[1], reference=data)
    for s in seeds:
        m = lgb.train({**TREES, "seed": s}, data, ROUNDS, valid_sets=[check], callbacks=[lgb.early_stopping(STOP, verbose=False), lgb.log_evaluation(100)])
        log(f"seed {s}: {m.best_iteration} trees, validation loss {m.best_score['valid_0']['binary_logloss']:.5f}")
        yield (lambda x, m=m: m.predict(x, raw_score=True, num_iteration=m.best_iteration)), m.current_iteration() * len(train[0]), m.best_iteration * TREES["num_leaves"]


def dense(seeds, train, valid, log):
    import torch
    mean, scale = train[0][:1000000].mean(0, dtype=np.float64).astype(np.float32), train[0][:1000000].std(0, dtype=np.float64).astype(np.float32)
    scale[scale < 1e-6] = 1

    def inputs(x):
        return torch.from_numpy(np.clip((x - mean) / scale, -5, 5))

    def apply(net, x):
        with torch.no_grad():
            return np.concatenate([net(inputs(x[i:i + 65536])).numpy().ravel() for i in range(0, len(x), 65536)])
    for s in seeds:
        torch.manual_seed(s)
        g, n = np.random.default_rng(s), len(train[0])
        size = [train[0].shape[1]] + [WIDTH] * LAYERS
        net = torch.nn.Sequential(*[m for a, b in zip(size, size[1:]) for m in (torch.nn.Linear(a, b), torch.nn.ReLU())], torch.nn.Linear(WIDTH, 1))
        opt = torch.optim.Adam(net.parameters(), RATE)
        steps = max(n // BATCH, 1)
        plan = torch.optim.lr_scheduler.CosineAnnealingLR(opt, EPOCHS * steps)
        best, keep = np.inf, None
        for e in range(EPOCHS):
            order = g.permutation(n)
            for i in range(steps):
                j = np.sort(order[i * BATCH:(i + 1) * BATCH])
                loss = torch.nn.functional.binary_cross_entropy_with_logits(net(inputs(train[0][j])).ravel(), torch.from_numpy(train[1][j]))
                opt.zero_grad()
                loss.backward()
                opt.step()
                plan.step()
            now = log_loss(apply(net, valid[0]), valid[1])
            log(f"seed {s} epoch {e + 1}: validation loss {now:.5f}")
            if now < best:
                best, keep = now, {k: v.clone() for k, v in net.state_dict().items()}
        net.load_state_dict(keep)
        yield (lambda x, net=net: apply(net, x)), EPOCHS * steps * BATCH, sum(p.numel() for p in net.parameters())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--method", required=True, choices=("trees", "dense"))
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--signed-by", required=True, help="your name, for statement.txt")
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3])
    a = ap.parse_args()
    start = time.time()

    def log(text):
        print(f"{text}  ({time.time() - start:.0f} s)", flush=True)
    path = {k: os.path.join(a.data, k) for k in (TRAIN, VALIDATION, TEST)}
    names = [c for c in pq.ParquetFile(path[TRAIN]).schema_arrow.names if c not in FORBIDDEN]
    assert len(names) == 395
    train, valid = read(path[TRAIN], names, True), read(path[VALIDATION], names, True)
    log(f"read {len(train[0])} training and {len(valid[0])} validation events")
    test = read(path[TEST], names, False)[0]
    os.makedirs(a.out, exist_ok=True)
    hashes, seen, size = {}, 0, 0
    for s, (predict, events, size) in zip(a.seeds, {"trees": trees, "dense": dense}[a.method](a.seeds, train, valid, log)):
        qr = np.tanh(predict(test).astype(np.float64) / 2)
        file = os.path.join(a.out, f"predictions_seed{s}.parquet")
        pq.write_table(pa.table({"row": pa.array(np.arange(len(qr)), pa.int64()), "qr": pa.array(qr, pa.float64())}), file)
        with open(file, "rb") as f:
            hashes[os.path.basename(file)] = hashlib.sha256(f.read()).hexdigest()
        seen = max(seen, events)
        log(f"seed {s}: predictions written")
    manifest = {
        "fit_files": [TRAIN], "choose_files": [VALIDATION], "outside_information": [], "recipe_only": False, "test_evaluations": 1,
        "sha256": hashes, "submission": {"networks_per_seed": 1, "training_events_per_seed": int(seen)}, "reference": None, "eps_without_id_columns": None,
        "cost": {"parameters_trainable": int(size), "parameters_non_trainable": 0}}
    with open(os.path.join(a.out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)
    with open(os.path.join(a.out, "statement.txt"), "w", encoding="utf-8") as f:
        f.write(STATEMENT.format(method=a.method, name=a.signed_by))
    log(f"wrote {a.out}")


if __name__ == "__main__":
    main()
