"""Derive the fixed Crystal Ball tail parameters of the v1.2 scoring fit (dimuon.Z_TAILS).

For each max|eta| category, fit the fixed Z pair set of the TRAIN runs, with the public Rochester correction, with
free tails (alpha, n). The fitted values, rounded to 4 decimals, are frozen in dimuon.Z_TAILS and used for every
submission. Validation and test runs are not read.

Usage: python -I reference/derive_tails.py work/skim.npz split.json
"""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import dimuon as D  # noqa: E402

CATS = [(0.0, 0.9), (0.9, 1.6), (1.6, 2.4)]
d = D.load_skim(sys.argv[1])
sp = json.load(open(sys.argv[2]))
tr = D.subset(d, np.isin(d["run"], sp["train"]["runs"]))
roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))
m, _, _ = D.corrected_mass(tr, roch)
z = (m > D.Z_SET_WINDOW[0]) & (m < D.Z_SET_WINDOW[1])
emax = np.maximum(np.abs(tr["mu1_eta"]), np.abs(tr["mu2_eta"]))
tails = []
for lo, hi in CATS:
    f = D.fit_z(m[z & (emax >= lo) & (emax < hi)])
    g = D.fit_z(m[z & (emax >= lo) & (emax < hi)], tails=(round(f.values["alpha"], 4), round(f.values["n"], 4)))
    print(f"max|eta| [{lo}, {hi}): {int((z & (emax >= lo) & (emax < hi)).sum())} pairs; free fit alpha = "
          f"{f.values['alpha']:.4f}, n = {f.values['n']:.4f} (lower bound 1.01), sigma = {f.values['sigma']:.4f}, "
          f"chi2/ndf = {f.chi2:.0f}/{f.ndf}; with the rounded tails fixed: sigma = {g.values['sigma']:.4f}, "
          f"chi2/ndf = {g.chi2:.0f}/{g.ndf}")
    tails.append((round(f.values["alpha"], 4), round(f.values["n"], 4)))
print("Z_TAILS =", tuple(tails))
print("frozen in dimuon.py:", D.Z_TAILS, "match" if tuple(tails) == tuple(D.Z_TAILS) else "MISMATCH")
