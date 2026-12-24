"""Write the four JSON files of a run on the released checkpoints, with true values. Called by run_references.sh.

  python reference/describe_reference.py --method knn --inputs inputs-val8 --out work/sub-knn

The checkpoints are declared as public weights, so check.py credits Accuracy L1 at most.
"""
import argparse
import datetime
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data_io as io_  # noqa: E402

ZENODO = "doi:10.5281/zenodo.25206338 "
KNN = [ZENODO + "checkpoint.maskformer.pl_eg_pu200_dynknn_ft63k84k", ZENODO + "checkpoint.hitfilter.pu200_edgeaware_newgraphs.step023000"]
GNN = [ZENODO + "checkpoint.acorn.9n4w1opj.step2424000"]
WEIGHTS = {"knn": KNN, "gnn": GNN, "merged": KNN + GNN}


def gpu():
    try:
        r = subprocess.run(["nvidia-smi", "--query-gpu=name", "--format=csv,noheader"], capture_output=True, text=True, timeout=20)
        return r.stdout.strip().splitlines()[0]
    except (OSError, subprocess.SubprocessError, IndexError):
        return "no NVIDIA GPU found"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--method", choices=sorted(WEIGHTS), required=True)
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    used = WEIGHTS[a.method]
    on_test = io_.read_json(os.path.join(a.inputs, "event_map.json"))["split"] == "test"
    files = {
        "submission.json": {"track": "accuracy", "trained": False, "public_weights": used, "public_module_map": True,
                            "runs": [{"seed": 0, "predictions": "run0.parquet"}], "test_evaluations": int(on_test)},
        "training_manifest.json": {"samples": []},
        "statement.json": {
            "what_was_tried": "Reference run of the released checkpoints of arXiv:2612.25133 with their published settings; nothing was trained or tuned."
                              + (" The two track lists are merged as in task.md section 10." if a.method == "merged" else ""),
            "artefact_checks": "None by this script. The checkpoints were probably trained on most of the validation events (task.md section 5).",
            "no_forbidden_shortcut_was_used": True, "signed_by": os.environ.get("SIGNED_BY") or "EXAMPLE NAME, replace it",
            "date": datetime.date.today().isoformat()},
        "compute.json": {"models_trained": 0, "models_used": len(used), "hardware": gpu(), "gpu_hours_final": 0, "gpu_hours_development": 0}}
    for name, obj in files.items():
        io_.write_json(os.path.join(a.out, name), obj)


if __name__ == "__main__":
    main()
