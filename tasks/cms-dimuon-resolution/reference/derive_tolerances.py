"""Derive the scale-guard tolerances of check.py from TRAIN and VALIDATION runs only.

For each guard quantity q (J/psi and Upsilon(1S) relative peak shift on prompt-enriched pairs; Z peak shift from
M_Z_TARGET per |eta| category; Z peak shift in the 12 mu+/mu- eta bins) we evaluate the reference corrections
  - Rochester UL2016 on train and on validation,
  - the internal pilot on validation (it was fitted on train),
and set
  tol(q-family) = max over references, parts, members of the family of |shift|
                  + 3 x max over the same of sigma_stat(shift) scaled to the test size,
where sigma_stat at test size = fit error on the part x sqrt(n_part / n_test), n = number of pairs.
The result is rounded up (J/psi, Upsilon to 1e-4 relative; Z to 0.01 GeV) and frozen in check.py.

Usage: python -I reference/derive_tolerances.py work/skim.npz split.json
"""
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import dimuon as D  # noqa: E402

CATS = [(0.0, 0.9), (0.9, 1.6), (1.6, 2.4)]
ETA_EDGES = [-2.4, -1.6, -0.8, 0.0, 0.8, 1.6, 2.4]


def shifts(d, doc):
    m, _, _ = D.corrected_mass(d, doc)
    prompt = np.maximum(np.abs(d["mu1_dxybs"]), np.abs(d["mu2_dxybs"])) < 0.01
    fj = D.fit_onia(m[prompt], 2.9, 3.3, 3.097, 0.035)
    fu = D.fit_onia(m[prompt], 9.0, 9.9, 9.46, 0.085)
    out = {"jpsi": [(fj.values["M"] / D.M_JPSI_PDG - 1, fj.errors["M"] / D.M_JPSI_PDG)],
           "ups": [(fu.values["M"] / D.M_UPS1_PDG - 1, fu.errors["M"] / D.M_UPS1_PDG)],
           "zcat": [], "zdiff": []}
    emax = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"]))
    for lo, hi in CATS:
        f = D.fit_z(m[(emax >= lo) & (emax < hi)])
        out["zcat"].append((f.values["M"] - D.M_Z_TARGET, f.errors["M"]))
    q1 = d["mu1_charge"] > 0
    for e in (np.where(q1, d["mu1_eta"], d["mu2_eta"]), np.where(q1, d["mu2_eta"], d["mu1_eta"])):
        for i in range(6):
            f = D.fit_z(m[(e >= ETA_EDGES[i]) & (e < ETA_EDGES[i + 1])])
            out["zdiff"].append((f.values["M"] - D.M_Z_TARGET, f.errors["M"]))
    return out


def main():
    d = D.load_skim(sys.argv[1])
    sp = json.load(open(sys.argv[2]))
    n_test = sp["test"]["n_pairs"]
    roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))
    pilot = json.load(open(os.path.join(HERE, "pilot_table.json")))
    combos = [("rochester", "train", roch), ("rochester", "validation", roch), ("pilot", "validation", pilot)]
    worst = {k: [0.0, 0.0] for k in ("jpsi", "ups", "zcat", "zdiff")}
    for name, part, doc in combos:
        dp = D.subset(d, np.isin(d["run"], sp[part]["runs"]))
        scale = math.sqrt(len(dp["run"]) / n_test)
        s = shifts(dp, doc)
        for k, v in s.items():
            worst[k][0] = max(worst[k][0], max(abs(x) for x, _ in v))
            worst[k][1] = max(worst[k][1], max(e for _, e in v) * scale)
            print(f"{name:9s} {part:10s} {k:5s} shifts " + " ".join(f"{x:+.5f}" for x, _ in v)
                  + f" | max sigma at test size {max(e for _, e in v) * scale:.5f}", flush=True)
    res = {}
    for k, (mx, se) in worst.items():
        raw = mx + 3 * se
        step = 1e-4 if k in ("jpsi", "ups") else 0.01
        res[k] = math.ceil(raw / step - 1e-9) * step
        print(f"{k}: max|shift| = {mx:.5f}, 3 x sigma_test = {3 * se:.5f}, tolerance = {res[k]:.4g}")
    json.dump(res, open(os.path.join(HERE, "tolerances.json"), "w"), indent=1)
    print("frozen tolerances:", res)


if __name__ == "__main__":
    main()
