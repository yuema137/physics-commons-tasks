"""Train the example network: counted signals against simulated zero bias, events with V = 0, fit rows only (index mod 5 = 0..3).

  python -I example/train.py DATA_DIR --seed 1 --out example/model_seed1.json      3 minutes on a laptop CPU, 1.5 GB of memory
Needs only numpy. Training is in float32, so another machine gives other weights with similar performance; the published weights are the reference.
It runs with one thread: the matrices are small, and with many threads the same training took 62 minutes on one machine.
"""
import argparse
import json
import os
import sys
import time

for name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[name] = "1"              # must be set before numpy is imported
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, ".."))
import numpy as np
from l1data import COUNTED, SIM, load
import net

ap = argparse.ArgumentParser()
ap.add_argument("data")
ap.add_argument("--seed", type=int, required=True)
ap.add_argument("--out", required=True)
ap.add_argument("--steps", type=int, default=12000)
a = ap.parse_args()
rng = np.random.default_rng(a.seed)


def part(s, fit=True):
    X, V = load(a.data, "valid", s)
    i = np.arange(len(V))
    keep = (V == 0) & ((i % 5 < 4) if fit else (i % 5 == 4))
    return net.features(X[keep]).astype(np.float32) / 128


B = part(SIM)
P = [part(s) for s in COUNTED]
n = [B.shape[1], 32, 16, 1]
W = [rng.normal(0, (2 / n[i]) ** 0.5, (n[i + 1], n[i])).astype(np.float32) for i in range(3)]
b = [np.zeros(n[i + 1], np.float32) for i in range(3)]
par = W + b
m1, m2 = [np.zeros_like(p) for p in par], [np.zeros_like(p) for p in par]
nb, ns = 4096, 512
CAP = 255 / 64
start = time.time()
print("data read; training starts", flush=True)
for step in range(1, a.steps + 1):
    x = np.concatenate([B[rng.integers(len(B), size=nb)]] + [p[rng.integers(len(p), size=ns)] for p in P])
    y = np.r_[np.zeros(nb), np.ones(ns * len(P))].astype(np.float32)
    h, z = [x], []
    for i in range(3):
        z.append(h[-1] @ W[i].T + b[i])
        h.append(np.clip(z[-1], 0, CAP) if i < 2 else z[-1])
    p = 1 / (1 + np.exp(-h[3][:, 0]))
    # background at high score weighs more: the working point keeps one event in 10,000
    w = np.where(y == 0, 0.1 + 20 * p * p, 1.0).astype(np.float32)
    g = ((p - y) * w)[:, None] / len(y)
    grad = [None] * 6
    for i in (2, 1, 0):
        grad[i], grad[3 + i] = g.T @ h[i], g.sum(0)
        if i:
            g = (g @ W[i]) * ((z[i - 1] > 0) & (z[i - 1] < CAP))
    lr = 3e-3 * 0.5 * (1 + np.cos(np.pi * step / a.steps)) + 1e-5
    for q, gr, u, v in zip(par, grad, m1, m2):
        u += 0.1 * (gr - u)
        v += 0.001 * (gr * gr - v)
        q -= (lr * (u / (1 - 0.9 ** step)) / (np.sqrt(v / (1 - 0.999 ** step)) + 1e-8)).astype(np.float32)
        if q.ndim == 2:
            np.clip(q, -4, 4, out=q)
    if step % 1000 == 0:
        print("step %d of %d, loss %.4f, %d s" % (step, a.steps, float(np.mean(w * np.logaddexp(0, np.where(y == 1, -1, 1) * h[3][:, 0]))), time.time() - start), flush=True)
# integers: input = x * 128, hidden = h * 64, weights with a power-of-two scale so that they fit 8 bits
model = {}
sin = 128
for i, sout in ((0, 64), (1, 64), (2, 1024)):
    f = int(np.floor(np.log2(127 / np.abs(W[i]).max())))
    model["W%d" % (i + 1)] = np.rint(W[i] * 2.0 ** f).astype(int).tolist()
    shift = f + int(np.log2(sin / sout))
    off = 32768 if i == 2 else 0
    model["b%d" % (i + 1)] = np.rint(b[i] * 2.0 ** f * sin + off * 2.0 ** shift).astype(int).tolist()
    model["s%d" % (i + 1)] = shift
    sin = sout
assert all(model["s%d" % k] >= 0 for k in (1, 2, 3)), "negative shift"
model["seed"] = a.seed
json.dump(model, open(a.out, "w"))
print("written", a.out)
