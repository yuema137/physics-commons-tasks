"""Write split.json from the tar indices of the JetClass record (reference/tar_index_*.json)."""
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)


def members(pattern):
    out = []
    for f in sorted(glob.glob(os.path.join(HERE, pattern))):
        tar = "JetClass_Pythia_" + os.path.basename(f)[len("tar_index_"):-5] + ".tar"
        for m in json.load(open(f)):
            if m["type"] == "0":
                name = m["name"] if "/" in m["name"] else "train_100M/" + m["name"]  # train tars have no folder
                out.append((tar, name, m["bytes"]))
    return out


test = [(t, n, b) for t, n, b in members("tar_index_test_20M.json") if re.search(r"/(TTBar|ZJetsToNuNu)_\d+\.root$", n)]
pool = [(t, n, b) for t, n, b in members("tar_index_train_100M_part*.json") + members("tar_index_val_5M.json")
        if re.search(r"/ZJetsToNuNu_\d+\.root$", n)]
split = {
    "unit": "file (one ROOT file of the JetClass record, or one class file of the JetNet record)",
    "labelled_train": {
        "record": "zenodo:6975118 (JetNet, version 2)",
        "units": ["g.hdf5", "q.hdf5", "t.hdf5"],
        "jets": {"g.hdf5": 177252, "q.hdf5": 170679, "t.hdf5": 177945},
        "note": "labels: t = 1 (top), g and q = 0 (QCD). Participants may split these jets into train/validation freely.",
    },
    "unlabelled_pretrain_pool": {
        "record": "zenodo:6619768 (JetClass, version 1.0.0)",
        "units": sorted(n for _, n, _ in pool),
        "jets_per_unit": 100000,
        "note": "QCD (Z->nunu + jets) files of the official train and validation splits, used WITHOUT labels. "
                "Any subset may be used for self-supervised pretraining or unsupervised domain adaptation.",
    },
    "test": {
        "record": "zenodo:6619768 (JetClass, version 1.0.0), member test_20M/ of JetClass_Pythia_test_20M.tar",
        "units": sorted(os.path.basename(n).replace(".root", "") for _, n, _ in test),
        "jets": 100000 * len(test),
        "note": "TTBar_* = hadronic top (label_Tbqq), ZJetsToNuNu_* = QCD (label_QCD); class balanced.",
    },
}
json.dump(split, open(os.path.join(TASK, "split.json"), "w"), indent=1)
print(len(split["unlabelled_pretrain_pool"]["units"]), len(split["test"]["units"]))
