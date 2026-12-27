# Hits to tracks in one program, for the two public methods

The public code of arXiv:2612.25133 has separate tools for graph building, filtering, networks and track building, but no program that joins them.
`joined.py` calls the same models and builders in one process. It reads the input files of this task: shuffled hits, no truth, no time.

It is a reference, not a submission. The weights are public: they must be declared, and on the Accuracy track they count for L1 only.

## Install and run

Linux x86-64, NVIDIA GPU, CUDA 12, gcc 13, CVMFS, `uv`. Run from the package directory.

```bash
export CUDACXX=$CUDA_HOME/bin/nvcc CXX=g++-13 CC=gcc-13 TORCH_CUDA_ARCH_LIST=8.0      # 8.0 for A100, 9.0 for H100
bash reference/run_references.sh prepare                     # public code, checkpoints, PyMMG; needs the internet
bash reference/joined/env.sh                                 # a second environment, for both methods; needs the internet
python reference/joined/make_config.py work knn artifacts-knn sensor_phi  # or: work gnn artifacts-gnn
cp -R example/templates my-speed-test                        # then set "track": "speed" in my-speed-test/submission.json
bash reference/joined/run.sh example/time_it.py --module joined --artifacts artifacts-knn --inputs inputs-test \
    --warmup inputs-val --submission my-speed-test --batch 1 --card "NVIDIA H100 NVL"
```

For predictions without timing: `bash reference/joined/run.sh example/run_finder.py --help`.

**Security.** PyTorch checkpoints can run code when they are loaded. `models.py` of the public code checks their published SHA-256. To run the
program inside a sandbox, set `SANDBOX` to a command that is put in front of Python, for example a bubblewrap script.

## What was checked

On one NVIDIA A100 with 80 GB, on 1,000 test events and 450 validation events:

- The graph edges equal those of the separate public tools in 3 of 3 events checked.
- With the hits in file order (a check only, that order is forbidden), ε(T, 0.9) agrees with the separate tools within 0.013 points for GraphMF-kNN and 0.005 for the GNN.
- With shuffled hits GraphMF-kNN loses 0.54 points. About half of this comes from ties in its neighbour search, which are resolved by position; the rest is unexplained. Sorting the hits by sensor and azimuth, computed from the inputs,
  brings back 0.20 points. The other orders in `joined.py` gave about the same on validation events. `task.md` section 10 has the numbers.
- Speed: 4.37 (GNN) and 1.78 (GraphMF-kNN) events per second at batch size 1. The speed depends on the card. This is an example and carries no level.

Not checked: another GPU model; other batch sizes; the install script `env.sh` in this form (we used the same packages, installed by a script for our cluster).
