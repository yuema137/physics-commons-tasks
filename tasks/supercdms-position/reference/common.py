"""Reader for the pinned Zenodo file and the published MLS / HOS split (FAIR-UMN document v2021-10-03, Sec. 3.1;
arXiv:2404.10971v1, Sec. 3.3). event_id = 0-based data-line index in CDMS_Dataset.csv."""
import json, os
import numpy as np
import pandas as pd

TASK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(TASK, "data", "zenodo", "extracted", "CDMS_Dataset.csv")
FEATURES = ["PBstart", "PCstart", "PDstart", "PFstart", "PArise", "PBrise", "PCrise", "PDrise", "PFrise",
            "PAfall", "PBfall", "PCfall", "PDfall", "PFfall", "PAwidth", "PBwidth", "PCwidth", "PDwidth", "PFwidth"]
HOS_POS = (-12.502, -29.5, -41.9)


def load():
    d = pd.read_csv(CSV)
    d.insert(0, "event_id", np.arange(len(d)))
    d["pos"] = d["y"].round(3)
    return d


def split_sets(d):
    s = json.load(open(os.path.join(TASK, "split.json")))
    tr = d[d.event_id.isin(s["train"])].reset_index(drop=True)
    te = d[d.event_id.isin(s["test"])].reset_index(drop=True)
    return tr, te


def X(df):
    return df[FEATURES].to_numpy(float) * 1e6  # seconds -> microseconds


def write_predictions(path, ids, pred):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write("event_id,y_pred\n")
        for i, p in zip(ids, pred):
            f.write(f"{int(i)},{float(p):.6f}\n")


def write_manifest(path, ids):
    with open(path, "w") as f:
        f.write("".join(f"{int(i)}\n" for i in ids))
