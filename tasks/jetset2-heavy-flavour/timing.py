"""Timing template for metric M10: throughput and single-jet latency from inputs in host memory to probabilities in host memory.

  python timing.py --model SUBMISSION/model --inputs stripped --device cpu --hardware "CPU or GPU name" [--threads 1]

For a GPU, `predict` must return only after the result is back in host memory. Reported, not ranked."""
import argparse
import json
import os
import platform
import sys
import time


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--model", required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--device", default="cpu")
    ap.add_argument("--hardware", required=True)
    ap.add_argument("--threads", type=int, default=1)
    ap.add_argument("--jets", type=int, default=20_000)
    ap.add_argument("--single", type=int, default=1000, help="number of single-jet calls (use 10000 for a submission)")
    ap.add_argument("--batches", type=int, nargs="+", default=[100, 1000, 10_000])
    a = ap.parse_args()
    for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
        os.environ[k] = str(a.threads)                             # must be set before numpy is imported
    import h5py
    import numpy as np
    import run_model as R
    model = R.load_model(a.model, a.seed, a.device)
    name = next(n for n in sorted(os.listdir(a.inputs)) if "ttbar" in n and n.endswith(".h5"))
    with h5py.File(os.path.join(a.inputs, name), "r") as f:
        x = R.read(f, 0, min(a.jets, f["jets"].shape[0]))
    pt = x["jets"]["pt_btagJes"]
    i = np.flatnonzero((pt >= 20000) & (pt < 250000) & (x["jets"]["absEta_btagJes"] < 2.5))       # region M
    x = {k: v[i] for k, v in x.items()}
    n = len(i)
    thr = {}
    for b in a.batches:
        R.predict(model, {k: v[:b] for k, v in x.items()}, b, np.arange(min(b, n)))               # warm-up
        t = time.perf_counter()
        R.predict(model, x, b, np.arange(n))
        thr[b] = n / (time.perf_counter() - t)
    lat = []
    for j in range(min(100, a.single) + a.single):
        one = {k: v[j % n:j % n + 1] for k, v in x.items()}
        t = time.perf_counter()
        model.predict(one)
        lat.append(1e3 * (time.perf_counter() - t))
    lat = np.array(lat[min(100, a.single):])
    print(json.dumps({"hardware": a.hardware, "device": a.device, "threads": a.threads, "platform": platform.platform(), "python": sys.version.split()[0],
                      "numpy": np.__version__, "jets": n, "throughput_jets_per_s": max(thr.values()), "best_batch": max(thr, key=thr.get),
                      "latency_ms": {"mean": lat.mean(), "median": np.median(lat), "p99": np.percentile(lat, 99)}}, indent=1))


if __name__ == "__main__":
    main()
