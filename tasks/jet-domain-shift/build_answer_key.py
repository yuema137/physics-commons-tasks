"""Build the answer key for check.py from the pinned JetClass test files (public labels).

Reads only label_Tbqq / label_QCD from test_20M/TTBar_1xx.root and ZJetsToNuNu_1xx.root, checks that every
TTBar jet is labelled Tbqq and every ZJetsToNuNu jet QCD, and writes answer_key.npz:
  files  : array of file stems (40)
  n      : jets per file
  label  : 1 = hadronic top, 0 = QCD, concatenated in file order then entry order
Event ids are "<file stem>:<entry>" with entry = 0..n-1 (ROOT entry number in that file).

Usage: python -I build_answer_key.py <dir with the 40 test ROOT files> <out answer_key.npz>
"""
import json
import os
import sys

import numpy as np
import uproot

HERE = os.path.dirname(os.path.abspath(__file__))
split = json.load(open(os.path.join(HERE, "split.json")))
src, out = sys.argv[1], sys.argv[2]
stems, ns, labels = [], [], []
for stem in split["test"]["units"]:
    t = uproot.open(os.path.join(src, stem + ".root"))["tree"]
    a = t.arrays(["label_Tbqq", "label_QCD"], library="np")
    lab = a["label_Tbqq"].astype(np.int8)
    want = 1 if stem.startswith("TTBar_") else 0
    assert (lab == want).all() and (a["label_QCD"] == 1 - want).all(), stem
    stems.append(stem)
    ns.append(len(lab))
    labels.append(lab)
    print(stem, len(lab), flush=True)
np.savez(out, files=np.array(stems), n=np.array(ns), label=np.concatenate(labels))
print("total", sum(ns))
