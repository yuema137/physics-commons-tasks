"""Internal pilot (about 1 h of effort). Three tables, all fitted on TRAIN runs only:

  table 1  public Rochester UL2016 data scale (reference/rochester_2016bUL.json), unchanged;
  table 2  re-derivation of the published CMS beam-spot pT correction (CMS, JHEP 01 (2021) 148,
           arXiv:2009.04363, Section 5) with coefficients fitted on train runs: q/pt -> q/pt + sum_f c_f(bin) * x_f, with x_f in LINEAR
           (default: dxybs, the transverse impact parameter w.r.t. the beam spot) and bins in
           (eta, charge, pt). A helix fit without vertex constraint has correlated errors on curvature
           and d0; since prompt muons come from the luminous region, the measured d0 carries
           information on the curvature error. Coefficients from linearised least squares on Z events:
           log m' ~= log m - 1/2 sum_i q_i pt_i dk_i, target log M0, iterated;
  table 3  global (a0, b0) chosen so that the declared fits of J/psi, Upsilon(1S) and Z on TRAIN
           match the scale targets of task.md section 6 (J/psi and Upsilon on prompt-enriched pairs).

Usage: python -I reference/pilot.py work/skim.npz split.json out.json [linear features, comma separated]
"""
import json
import os
import sys
import time

import numpy as np
from scipy.optimize import least_squares

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dimuon as D  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ETA = list(np.round(np.linspace(-2.4, 2.4, 25), 3))
CHG = [-2.0, 0.0, 2.0]
PT = [0.0, 30.0, 45.0, 1e4]


def bins_of(f, pt):
    ie = np.clip(np.searchsorted(ETA, f["eta"], side="right") - 1, 0, len(ETA) - 2)
    ic = np.clip(np.searchsorted(CHG, f["charge"], side="right") - 1, 0, 1)
    ip = np.clip(np.searchsorted(PT, pt, side="right") - 1, 0, len(PT) - 2)
    return (ie * 2 + ic) * (len(PT) - 1) + ip


def lin_table(coefs, linear):
    return {"features": [{"name": "eta", "edges": ETA}, {"name": "charge", "edges": CHG},
                         {"name": "pt", "edges": PT}],
            "a": [1.0] * len(coefs[linear[0]]), "b": [0.0] * len(coefs[linear[0]]),
            "linear": {k: list(map(float, v)) for k, v in coefs.items()}}


def global_table(a0, b0):
    return {"features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [float(a0)], "b": [float(b0)]}


def doc_of(tables):
    return {"format": D.TABLE_FORMAT, "tables": tables}


def fit_linear(d, roch, linear, n_iter=3):
    nb = (len(ETA) - 1) * 2 * (len(PT) - 1)
    coefs = {k: np.zeros(nb) for k in linear}
    f1, f2 = D.muon_features(d, 1), D.muon_features(d, 2)
    for it in range(n_iter):
        doc = doc_of([roch, lin_table(coefs, linear)])
        m, p1, p2 = D.corrected_mass(d, doc)
        M0 = np.median(m[(m > 81) & (m < 101)])
        w = (m > M0 - 4) & (m < M0 + 4)
        # pt used for the bins: after Rochester only (as in apply_tables for table 2)
        r1 = D.apply_tables(doc_of([roch]), f1)
        r2 = D.apply_tables(doc_of([roch]), f2)
        A = np.zeros((int(w.sum()), nb * len(linear)))
        rows = np.arange(int(w.sum()))
        for f, p, rp in ((f1, p1, r1), (f2, p2, r2)):
            ib = bins_of({k: v[w] for k, v in f.items()}, rp[w])
            for j, name in enumerate(linear):
                np.add.at(A, (rows, j * nb + ib), -0.5 * f["charge"][w] * p[w] * f[name][w])
        r = np.log(M0) - np.log(m[w])
        x = np.linalg.solve(A.T @ A + 1e-3 * np.eye(A.shape[1]), A.T @ r)
        for j, name in enumerate(linear):
            coefs[name] += x[j * nb:(j + 1) * nb]
        print(f"  iter {it}: M0={M0:.3f} n={w.sum()} max|step|={np.abs(x).max():.3e}", flush=True)
    return coefs


def peaks(d, doc):
    m, _, _ = D.corrected_mass(d, doc)
    prompt = np.maximum(np.abs(d["mu1_dxybs"]), np.abs(d["mu2_dxybs"])) < 0.01   # as in check.py
    j = D.fit_onia(m[prompt], 2.9, 3.3, 3.097, 0.035).values["M"]
    u = D.fit_onia(m[prompt], 9.0, 9.9, 9.46, 0.085).values["M"]
    z = D.fit_z_window(m).values["M"]
    return np.array([j, u, z])


def main():
    skim, split, out = sys.argv[1:4]
    linear = sys.argv[4].split(",") if len(sys.argv) > 4 else ["dxybs"]
    t0 = time.time()
    d = D.load_skim(skim)
    sp = json.load(open(split))
    dt = D.subset(d, np.isin(d["run"], sp["train"]["runs"]))
    roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))["tables"][0]
    print(f"table 2 on {len(dt['run'])} train pairs, linear features {linear}")
    coefs = fit_linear(dt, roch, linear)
    lt = lin_table(coefs, linear)
    targets = np.array([D.M_JPSI_PDG, D.M_UPS1_PDG, D.M_Z_TARGET])

    def resid(p):
        return (peaks(dt, doc_of([roch, lt, global_table(1 + p[0], p[1])])) / targets - 1) * 1e4
    sol = least_squares(resid, [0.0, 0.0], x_scale=[1e-3, 1e-5], diff_step=[1e-3, 1e-2])
    print("table 3: a0-1 = %.2e, b0 = %.2e, train residuals (1e-4) =" % tuple(sol.x), np.round(sol.fun, 2))
    doc = doc_of([roch, lt, global_table(1 + sol.x[0], sol.x[1])])
    doc["description"] = ("internal pilot: Rochester UL2016 + re-derived published CMS beam-spot correction (JHEP 01 (2021) 148), linear in "
                          f"{linear} per (eta, charge, pt) + global scale; fitted on train runs only")
    json.dump(doc, open(out, "w"))
    print(f"wrote {out}; wall time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
