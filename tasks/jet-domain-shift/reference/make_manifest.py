"""Write data_manifest.json: Zenodo records, versions, files, sizes, our SHA-256, and Zenodo MD5 where Zenodo gives one.

JetClass test files are members of JetClass_Pythia_test_20M.tar (Zenodo gives only the MD5 of the whole tar). They
are fetched by HTTP byte range at the recorded offsets; the SHA-256 per member is computed here and published so
that anyone can verify a member fetched by range or extracted from the full tar.
"""
import hashlib
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
TASK = os.path.dirname(HERE)


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def md5(p):
    h = hashlib.md5()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


jn_md5 = {"g.hdf5": "4f537329da897a22a59762c9fd8b74da", "q.hdf5": "0ede789774bb74d4795c5d19d7ef66c6",
          "t.hdf5": "6c9d0663b352c85f74fcd2553e6872bf"}
jn = []
for f in ("g.hdf5", "q.hdf5", "t.hdf5"):
    p = os.path.join(TASK, "data", "jetnet", f)
    m = md5(p)
    assert m == jn_md5[f], f
    jn.append({"name": f, "bytes": os.path.getsize(p), "md5_zenodo": jn_md5[f], "sha256": sha256(p),
               "url": f"https://zenodo.org/api/records/6975118/files/{f}/content"})

idx = {m["name"]: m for m in json.load(open(os.path.join(HERE, "tar_index_test_20M.json")))}
split = json.load(open(os.path.join(TASK, "split.json")))
jc = []
for stem in split["test"]["units"]:
    name = f"test_20M/{stem}.root"
    p = os.path.join(TASK, "data", "jetclass", "test_20M", stem + ".root")
    assert os.path.getsize(p) == idx[name]["bytes"], stem
    jc.append({"name": name, "tar": "JetClass_Pythia_test_20M.tar", "tar_data_offset": idx[name]["data_offset"],
               "bytes": idx[name]["bytes"], "sha256": sha256(p)})

man = {
    "records": [
        {"source": "zenodo:6975118", "doi": "10.5281/zenodo.6975118", "title": "JetNet", "version": "2",
         "published": "2022-08-08", "license": "CC-BY-4.0", "role": "labelled training data", "files": jn},
        {"source": "zenodo:6619768", "doi": "10.5281/zenodo.6619768",
         "title": "JetClass: A Large-Scale Dataset for Deep Learning in Jet Physics", "version": "1.0.0",
         "published": "2022-06-16", "license": "CC-BY-4.0", "role": "test set (and unlabelled QCD pool)",
         "tars": [{"name": "JetClass_Pythia_test_20M.tar", "bytes": 30370816000,
                   "md5_zenodo": "64e5156d26d101adeb43b8388207d767"},
                  {"name": "JetClass_Pythia_val_5M.tar", "bytes": 7593328640,
                   "md5_zenodo": "7235ccb577ed85023ea3ab4d5e6160cf"}],
         "train_tars_md5_zenodo": "see https://zenodo.org/api/records/6619768 (JetClass_Pythia_train_100M_part0..9.tar)",
         "files": jc},
    ],
    "fetch": "reference/fetch_members.sh (byte ranges of the tar, offsets in reference/tar_index_*.json)",
}
json.dump(man, open(os.path.join(TASK, "data_manifest.json"), "w"), indent=1)
print("ok", len(jn), len(jc))
