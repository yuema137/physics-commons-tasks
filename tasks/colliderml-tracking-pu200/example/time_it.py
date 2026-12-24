"""Timing template for the Speed track (task.md 7.4, SCORING.md section 7). Replace `finder` by your own module with
init(artifact_dir) and predict(events). Writes timing.json and timed.parquet into the submission directory.

  python example/time_it.py --inputs inputs-test --warmup inputs-val --submission my-submission --card "NVIDIA H100 NVL"

The submission directory must already hold a submission.json with "track": "speed"; this program does not change it.
Run it once per submission, on an otherwise idle machine. With a small sample it is a pipeline test only.
"""
import argparse
import importlib
import os
import platform
import subprocess
import sys

THREADS = "16"                                                   # must be set before numerical libraries load
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, THREADS)
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.dirname(HERE), HERE]
import data_io as io_  # noqa: E402
import scoring as S  # noqa: E402
from run_finder import read_inputs  # noqa: E402

PASSES = 10


def gpu_report():
    q = "name,driver_version,power.limit,clocks.max.sm,memory.used"
    try:
        return subprocess.run(["nvidia-smi", f"--query-gpu={q}", "--format=csv"], capture_output=True, text=True,
                              timeout=20).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return "no nvidia-smi"


def quantiles(ns, qs):
    return {f"p{q}": S.nearest_rank(ns, q) for q in qs}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--warmup", help="input files of other events, e.g. validation")
    ap.add_argument("--warmup-events", type=int, default=100)
    ap.add_argument("--submission", required=True)
    ap.add_argument("--module", default="finder")
    ap.add_argument("--artifacts")
    ap.add_argument("--run", type=int, default=0, help="index of the run whose weights are used")
    ap.add_argument("--batch", type=int, default=1)
    ap.add_argument("--card", required=True)
    a = ap.parse_args()
    try:
        s = io_.read_json(os.path.join(a.submission, "submission.json"))
    except (OSError, ValueError) as e:
        sys.exit(f"{a.submission}/submission.json cannot be read, so nothing was timed: {e}")
    if s.get("track") != "speed":
        sys.exit(f'nothing was timed: "track" in {a.submission}/submission.json is not "speed". Use a copy of an accuracy '
                 "submission, and set the track there.")
    if not 0 <= a.run < len(s.get("runs", [])):
        sys.exit("nothing was timed: --run is not the index of a run of submission.json")
    if not os.access(a.submission, os.W_OK):
        sys.exit(f"nothing was timed: {a.submission} is not writable")
    method = importlib.import_module(a.module)
    order = io_.read_json(os.path.join(a.inputs, "timing_labels.json"))
    want, have = set(order), {}
    for label, ev in read_inputs(a.inputs):
        if label in want:
            have[label] = ev
    events = [have[x] for x in order]                            # every array is in CPU memory from here on
    method.init(a.artifacts)
    if a.warmup:
        warm = [ev for _, (_, ev) in zip(range(a.warmup_events), read_inputs(a.warmup))]
        for i in range(0, len(warm), a.batch):
            method.predict(warm[i:i + a.batch])
    pass_ns, batch_ns, tracks = [], [], None
    for _ in range(PASSES):
        tracks, marks = [], [time.perf_counter_ns()]
        for i in range(0, len(events), a.batch):
            tracks += method.predict(events[i:i + a.batch])       # returns lists in CPU memory
            marks.append(time.perf_counter_ns())
        pass_ns.append(marks[-1] - marks[0])
        batch_ns += [y - x for k, (x, y) in enumerate(zip(marks, marks[1:]))
                     for _ in events[k * a.batch:(k + 1) * a.batch]]
    single = []
    for ev in events:
        t = time.perf_counter_ns()
        method.predict([ev])
        single.append(time.perf_counter_ns() - t)
    w = io_.PredictionWriter(os.path.join(a.submission, "timed.parquet"))
    for label, ev, tr in zip(order, events, tracks):              # the last pass
        w.add(label, len(ev["x"]), tr)
    w.close()
    io_.write_json(os.path.join(a.submission, "timing.json"), {
        "card": a.card, "run": a.run, "events": len(events), "batch": a.batch, "pass_ns": pass_ns,
        "predictions": "timed.parquet", "single_event_latency_ns": quantiles(single, (16, 50, 84, 99)),
        "latency_at_ranked_setting_ns": quantiles(batch_ns, (50, 99)), "gpu": gpu_report(),
        "cpu": platform.processor() or platform.machine(), "threads": os.environ["OMP_NUM_THREADS"],
        "python": platform.python_version(), "numpy": np.__version__})
    print(f"{len(events)} events, {PASSES} passes, {sum(pass_ns) / PASSES / len(events) / 1e6:.1f} ms per event")


if __name__ == "__main__":
    main()
