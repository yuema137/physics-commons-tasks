"""List the GPUs that TensorFlow can use.  Exit code 0 if there is at least one, 1 if there is none.

  python reference/gpu.py                 on the machine for the training
  python reference/gpu.py --allow-cpu     exit code 0 also without a GPU
"""
import argparse
import glob
import os
import subprocess
import sys
import sysconfig

HELP = """no GPU found. Install tensorflow[and-cuda]==2.21.0 on Linux and look at the lines above:
- "Cannot dlopen some GPU libraries": a CUDA library was not found; this program already searches those installed by pip
- no such line: the driver or the container does not give access to the card; `nvidia-smi` must list it
To go on without a GPU on purpose, add --allow-cpu."""


def environment():
    """This environment, with the CUDA libraries installed by pip in LD_LIBRARY_PATH. TensorFlow 2.21.0 does not find all of them
    by itself (libcusolver.so.11 in our image) and then silently uses the CPU. For new processes only: it is read at their start."""
    old = [p for p in os.environ.get("LD_LIBRARY_PATH", "").split(":") if p]
    pip = sorted(glob.glob(os.path.join(sysconfig.get_paths()["platlib"], "nvidia", "*", "lib")))
    new = old + [p for p in pip if p not in old]
    return {**os.environ, "LD_LIBRARY_PATH": ":".join(new)} if new else dict(os.environ)


def find():
    """Names of the GPUs, and the messages of TensorFlow. In a separate process, so that this one holds no GPU memory."""
    code = "import tensorflow as tf\nfor d in tf.config.list_physical_devices('GPU'): print('GPU-FOUND', d.name)"
    r = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=environment())
    if r.returncode:
        sys.exit(f"{r.stderr[-3000:]}\nTensorFlow does not start (exit code {r.returncode})")
    return [line.split(" ", 1)[1] for line in r.stdout.splitlines() if line.startswith("GPU-FOUND ")], r.stderr


def require(allow_cpu):
    """Print the GPUs. Without one, stop unless allow_cpu is set."""
    names, messages = find()
    print(f"TensorFlow sees {len(names)} GPU(s) {' '.join(names)}".rstrip(), flush=True)
    if not names:
        if not allow_cpu:
            sys.exit(f"{messages[-3000:]}\n{HELP}")
        print("WARNING: no GPU, running on the CPU because of --allow-cpu", flush=True)
    return names


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--allow-cpu", action="store_true")
    require(ap.parse_args().allow_cpu)
