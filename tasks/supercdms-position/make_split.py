"""Write split.json: the published FAIR-UMN protocol. train = MLS (10 source positions, 5636 events; the 4:1
train/validation division inside MLS is left to the participant, as in the paper), test = HOS (3 positions, 1515)."""
import hashlib, json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "reference"))
from common import CSV, HOS_POS, load
d = load()
hos = d.pos.isin(HOS_POS)
out = {"protocol": "FAIR-UMN MLS/HOS (FAIR document 2021-10-03 Sec. 3.1; arXiv:2404.10971v1 Sec. 3.3, Table 1)",
       "unit": "source position (mm)",
       "event_id": "0-based data-line index of CDMS_Dataset.csv (Zenodo 10525884 v1, archive.zip)",
       "data_sha256": hashlib.sha256(open(CSV, "rb").read()).hexdigest(),
       "train_units": sorted(d.pos[~hos].unique().tolist()), "test_units": sorted(d.pos[hos].unique().tolist()),
       "train": d.event_id[~hos].tolist(), "test": d.event_id[hos].tolist()}
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "split.json"), "w"))
print(len(out["train"]), len(out["test"]))
