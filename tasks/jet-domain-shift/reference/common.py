import gzip
import json
import os

import numpy as np


def jetnet_split(n, seed=42, frac_train=0.8):
    """Participants may split JetNet freely; the references use this seeded 80/20 split."""
    perm = np.random.default_rng(seed).permutation(n)
    k = int(frac_train * n)
    return np.sort(perm[:k]), np.sort(perm[k:])


def write_predictions(outdir, event_ids, scores, info, unlabelled_jetclass_files=(),
                      threshold_calibration="none: fixed 0.5 on a model trained on JetNet with positive-class weight 2"):
    os.makedirs(outdir, exist_ok=True)
    with gzip.open(os.path.join(outdir, "predictions.csv.gz"), "wt") as f:
        f.write("event_id,score\n")
        for e, s in zip(event_ids, scores):
            f.write(f"{e},{float(s):.6g}\n")
    manifest = {
        "labelled_training_data": "JetNet Zenodo 6975118 v2, files g.hdf5 q.hdf5 t.hdf5",
        "jetnet_files": ["g.hdf5", "q.hdf5", "t.hdf5"],
        "jetclass_files_used_unlabelled": list(unlabelled_jetclass_files),
        "jetclass_labels_used": False,
        "model_selection_data": "JetNet validation split only",
        "threshold_calibration": threshold_calibration,
        "info": info,
    }
    json.dump(manifest, open(os.path.join(outdir, "training_manifest.json"), "w"), indent=1)
