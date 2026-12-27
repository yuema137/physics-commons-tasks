"""Tests of reference/run_tflat.py and reference/gpu.py without training: no TensorFlow, no GPU, no data.  Usage: python tests/test_run_tflat.py

TensorFlow is replaced by a small stand-in, which reports a GPU only if FAKE_GPU is set.
"""
import json
import multiprocessing
import os
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HERE, "reference"))
import gpu  # noqa: E402
import run_tflat  # noqa: E402

STAND_IN = """import os, sys, types
print("Cannot dlopen some GPU libraries (stand-in)", file=sys.stderr)
config = types.SimpleNamespace(list_physical_devices=lambda kind: [types.SimpleNamespace(name="/physical_device:GPU:0")] * bool(os.environ.get("FAKE_GPU")))
"""


def many_writes(folder, seed, start):
    """What the end of each parallel run does with the shared files, repeated. All runs have the same process number, as in containers."""
    os.getpid = lambda: 2
    sys.stdout = open(os.devnull, "w")
    start.wait()
    for _ in range(60):
        run_tflat.write(os.path.join(folder, f"predictions_seed{seed}.parquet"), np.full(1000, seed / 10))
        run_tflat.write_json(os.path.join(folder, "predictions_training.json"), {"seed": seed, "text": "x" * 20000})
        run_tflat.write_manifest(folder, "predictions", {"networks_per_seed": 1, "training_events_per_seed": 1})


class Tests(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.tmp = t.name
        with open(os.path.join(self.tmp, "tensorflow.py"), "w") as f:
            f.write(STAND_IN)

    def run_program(self, *args, **env):
        base = {k: v for k, v in os.environ.items() if k != "FAKE_GPU"}
        return subprocess.run([sys.executable, *args], capture_output=True, text=True, env={**base, "PYTHONPATH": self.tmp, **env})

    def test_gpu_list(self):
        program = os.path.join(HERE, "reference", "gpu.py")
        r = self.run_program(program)
        self.assertEqual(r.returncode, 1)
        self.assertIn("Cannot dlopen some GPU libraries (stand-in)", r.stderr)
        self.assertIn("no GPU found", r.stderr)
        self.assertEqual(self.run_program(program, "--allow-cpu").returncode, 0)
        r = self.run_program(program, FAKE_GPU="1")
        self.assertEqual((r.returncode, r.stdout), (0, "TensorFlow sees 1 GPU(s) /physical_device:GPU:0\n"))

    def test_no_gpu_stops_before_anything_else(self):
        for extra in ([], ["--smoke"]):
            work = os.path.join(self.tmp, "work")
            r = self.run_program(os.path.join(HERE, "reference", "run_tflat.py"), "--data", self.tmp, "--work", work,
                                 "--out", os.path.join(self.tmp, "out"), *extra)
            self.assertEqual(r.returncode, 1, r.stderr)
            self.assertIn("no GPU found", r.stderr)
            self.assertFalse(os.path.exists(work))

    def test_library_path(self):
        for name in ("cusolver", "cublas"):
            os.makedirs(os.path.join(self.tmp, "nvidia", name, "lib"))
        cublas, cusolver = (os.path.join(self.tmp, "nvidia", n, "lib") for n in ("cublas", "cusolver"))
        with mock.patch.object(gpu.sysconfig, "get_paths", return_value={"platlib": self.tmp}):
            with mock.patch.dict(os.environ, {"LD_LIBRARY_PATH": f"/mine:{cusolver}"}):
                self.assertEqual(gpu.environment()["LD_LIBRARY_PATH"], f"/mine:{cusolver}:{cublas}")
        with mock.patch.object(gpu.sysconfig, "get_paths", return_value={"platlib": "/nowhere"}), mock.patch.dict(os.environ):
            os.environ.pop("LD_LIBRARY_PATH", None)
            self.assertNotIn("LD_LIBRARY_PATH", gpu.environment())

    def test_parallel_seeds(self):
        ctx = multiprocessing.get_context("spawn")
        start = ctx.Event()
        folder = os.path.join(self.tmp, "out")
        os.makedirs(folder)
        runs = [ctx.Process(target=many_writes, args=(folder, k, start)) for k in range(1, 7)]
        for p in runs:
            p.start()
        start.set()
        for p in runs:
            p.join()
        self.assertEqual([p.exitcode for p in runs], [0] * 6)
        self.assertEqual(sorted(os.listdir(folder)),
                         ["manifest.json", *(f"predictions_seed{k}.parquet" for k in range(1, 7)), "predictions_training.json"])
        for name in ("manifest.json", "predictions_training.json"):
            with open(os.path.join(folder, name)) as f:
                json.load(f)


if __name__ == "__main__":
    unittest.main()
