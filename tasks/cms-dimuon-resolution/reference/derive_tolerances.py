"""Derive the scale-guard tolerances of check.py from TRAIN and VALIDATION runs only.

v1.1 (2026-12-19): all fits on pair sets fixed by the Rochester-corrected mass and the tail-aware Z fit
(dimuon.fit_z); adds the retention, fit-quality and correction-size guards; adds the published beam-spot
correction (geofit_2016_rochester.json) as a reference on train and validation.

For each guard quantity q (J/psi and Upsilon(1S) relative peak shift on prompt-enriched pairs; Z peak shift from
M_Z_TARGET per |eta| category; Z peak shift in the 12 mu+/mu- eta bins) we evaluate the reference corrections
  - Rochester UL2016 on train and on validation,
  - the internal pilot on validation (it was fitted on train),
and set
  tol(q-family) = max over references, parts, members of the family of |shift|
                  + 3 x max over the same of sigma_stat(shift) scaled to the test size,
where sigma_stat at test size = fit error on the part x sqrt(n_part / n_test), n = number of pairs.
The result is rounded up (J/psi, Upsilon to 1e-4 relative; Z to 0.01 GeV) and frozen in check.py.

v1.2 (2026-12-21): the category fits use the fixed tails of dimuon.Z_TAILS (the scoring fit), and the limits of
the unit-response guard are derived: 2 x the largest |mean slope - 1| of the references + 3 x its statistical
error at test size, rounded up to 5e-4, for all muons of the fixed Z set and in bins of the reconstructed pt.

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
RESP_EDGES = [0.0, 35.0, 42.0, 50.0, 65.0, 1e9]      # reconstructed pt, GeV (check.RESPONSE_PT_EDGES)


def fixed_sets(d, roch):
    """Pair sets fixed independently of the submission (v1.1): selected on the Rochester-corrected mass."""
    mr, _, _ = D.corrected_mass(d, roch)
    prompt = np.maximum(np.abs(d["mu1_dxybs"]), np.abs(d["mu2_dxybs"])) < 0.01
    return {"z": (mr > D.Z_SET_WINDOW[0]) & (mr < D.Z_SET_WINDOW[1]),
            "jpsi": prompt & (mr > 2.8) & (mr < 3.4), "ups": prompt & (mr > 8.7) & (mr < 10.3)}, mr


def shifts(d, doc, roch):
    sets, mr = fixed_sets(d, roch)
    m, _, _ = D.corrected_mass(d, doc)
    fj = D.fit_onia(m[sets["jpsi"]], 2.9, 3.3, 3.097, 0.035)
    fu = D.fit_onia(m[sets["ups"]], 9.0, 9.9, 9.46, 0.085)
    out = {"jpsi": [(fj.values["M"] / D.M_JPSI_PDG - 1, fj.errors["M"] / D.M_JPSI_PDG)],
           "ups": [(fu.values["M"] / D.M_UPS1_PDG - 1, fu.errors["M"] / D.M_UPS1_PDG)],
           "zcat": [], "zdiff": []}
    z = sets["z"]
    emax = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"]))
    chi2x = []
    for (lo, hi), tails in zip(CATS, D.Z_TAILS):
        f = D.fit_z(m[z & (emax >= lo) & (emax < hi)], tails=tails)   # v1.2 scoring fit: fixed tails
        out["zcat"].append((f.values["M"] - D.M_Z_TARGET, f.errors["M"]))
        chi2x.append(f.chi2 - f.ndf)
    q1 = d["mu1_charge"] > 0
    for e in (np.where(q1, d["mu1_eta"], d["mu2_eta"]), np.where(q1, d["mu2_eta"], d["mu1_eta"])):
        for i in range(6):
            f = D.fit_z(m[z & (e >= ETA_EDGES[i]) & (e < ETA_EDGES[i + 1])])
            out["zdiff"].append((f.values["M"] - D.M_Z_TARGET, f.errors["M"]))
    inwin = lambda x: int(((x[z] > D.Z_HIST[0]) & (x[z] < D.Z_HIST[1])).sum())  # noqa: E731
    n_ref = inwin(mr)
    extra = {"retention": inwin(m) / n_ref - 1, "n_ref": n_ref, "chi2_excess": chi2x}
    r1, z1 = D.correction_size(doc, d, 1)
    r2, z2 = D.correction_size(doc, d, 2)
    r, zz = np.concatenate([r1, r2]), np.concatenate([z1, z2])
    extra["r_q99"] = float(np.quantile(r, 0.99))
    extra["z_q90"] = float(np.quantile(zz, 0.90))
    extra["z_q99"] = float(np.quantile(zz, 0.99))
    # v1.2 unit-response guard: mean local slope d ln pt'/d ln pt - 1 over the muons of the fixed Z set
    sl, pts = zip(*(D.response_slope(doc, d, i) for i in (1, 2)))
    sl, pts = np.concatenate([x[z] for x in sl]), np.concatenate([x[z] for x in pts])
    extra["resp_all"] = (float(np.mean(sl) - 1), float(np.std(sl) / math.sqrt(len(sl))))
    extra["resp_bins"] = []
    for lo, hi in zip(RESP_EDGES[:-1], RESP_EDGES[1:]):
        sel = (pts >= lo) & (pts < hi)
        extra["resp_bins"].append((float(np.mean(sl[sel]) - 1), float(np.std(sl[sel]) / math.sqrt(sel.sum()))))
    return out, extra


def main():
    d = D.load_skim(sys.argv[1])
    sp = json.load(open(sys.argv[2]))
    n_test = sp["test"]["n_pairs"]
    roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))
    pilot = json.load(open(os.path.join(HERE, "pilot_table.json")))
    geofit = json.load(open(os.path.join(HERE, "geofit_2016_rochester.json")))
    combos = [("rochester", "train", roch), ("rochester", "validation", roch), ("pilot", "validation", pilot),
              ("published", "train", geofit), ("published", "validation", geofit)]
    worst = {k: [0.0, 0.0] for k in ("jpsi", "ups", "zcat", "zdiff")}
    ret, chi, rq, zq90, zq99 = [], [], [], [], []
    resp_all, resp_bin = [0.0, 0.0], [0.0, 0.0]
    for name, part, doc in combos:
        dp = D.subset(d, np.isin(d["run"], sp[part]["runs"]))
        frac = len(dp["run"]) / n_test
        scale = math.sqrt(frac)
        s, ex = shifts(dp, doc, roch)
        for k, v in s.items():
            worst[k][0] = max(worst[k][0], max(abs(x) for x, _ in v))
            worst[k][1] = max(worst[k][1], max(e for _, e in v) * scale)
            print(f"{name:9s} {part:10s} {k:5s} shifts " + " ".join(f"{x:+.5f}" for x, _ in v)
                  + f" | max sigma at test size {max(e for _, e in v) * scale:.5f}", flush=True)
        # retention: relative change of in-window count; binomial-like error of the migration at test size
        ret.append((abs(ex["retention"]), math.sqrt(max(abs(ex["retention"]), 1e-5) / ex["n_ref"]) / scale))
        chi.append(max(ex["chi2_excess"]) / frac)      # model-mismatch excess scales with N
        rq.append(ex["r_q99"])
        zq90.append(ex["z_q90"])
        zq99.append(ex["z_q99"])
        print(f"{name:9s} {part:10s} retention {ex['retention']:+.5f} (n_ref {ex['n_ref']}), chi2-ndf per category "
              f"{np.round(ex['chi2_excess'], 1).tolist()} (scaled to test: {max(ex['chi2_excess']) / frac:.1f}), "
              f"q99 |dk|/|k| = {ex['r_q99']:.4f}, q90/q99 |dk|/(relPtErr |k|) = {ex['z_q90']:.3f}/{ex['z_q99']:.3f}", flush=True)
        ra, rb = ex["resp_all"], ex["resp_bins"]
        resp_all = [max(resp_all[0], abs(ra[0])), max(resp_all[1], ra[1] * scale)]
        resp_bin = [max(resp_bin[0], max(abs(x) for x, _ in rb)), max(resp_bin[1], max(e for _, e in rb) * scale)]
        print(f"{name:9s} {part:10s} response: mean slope - 1 = {ra[0]:+.5f}; in pt bins "
              + " ".join(f"{x:+.5f}" for x, _ in rb) + f" | max sigma at test size {max(e for _, e in rb) * scale:.5f}",
              flush=True)
    res = {}
    for k, (mx, se) in worst.items():
        raw = mx + 3 * se
        step = 1e-4 if k in ("jpsi", "ups") else 0.01
        res[k] = math.ceil(raw / step - 1e-9) * step
        print(f"{k}: max|shift| = {mx:.5f}, 3 x sigma_test = {3 * se:.5f}, tolerance = {res[k]:.4g}")
    mx = max(r for r, _ in ret); se = max(e for _, e in ret)
    res["retention"] = math.ceil((2 * mx + 3 * se) / 1e-4) * 1e-4
    ndf = D.Z_HIST[2] + 2 - 4        # v1.2: alpha and n are fixed in the scoring fits
    res["chi2_per_ndf"] = math.ceil((ndf + 2 * max(chi) + 3 * math.sqrt(2 * ndf)) / ndf / 0.1) * 0.1
    res["r_q99"] = math.ceil(2 * max(rq) / 1e-3) * 1e-3
    res["z_q90"] = math.ceil(2 * max(zq90) / 0.1) * 0.1
    res["z_q99"] = math.ceil(2 * max(zq99) / 0.1) * 0.1
    print(f"retention: max |rel. change| {mx:.5f}, 3 sigma {3 * se:.5f} -> tolerance {res['retention']:.4f} (2 x max + 3 sigma)")
    print(f"chi2/ndf: largest excess scaled to test {max(chi):.1f} -> limit {res['chi2_per_ndf']:.1f} per ndf (ndf + 2 x excess + 3 sqrt(2 ndf))")
    print(f"correction size (2 x max of references): q99 |dk|/|k| {max(rq):.4f} -> {res['r_q99']:.3f}; "
          f"q90 in relPtErr units {max(zq90):.3f} -> {res['z_q90']:.1f}; q99 {max(zq99):.3f} -> {res['z_q99']:.1f}")
    res["response"] = math.ceil((2 * resp_all[0] + 3 * resp_all[1]) / 5e-4 - 1e-9) * 5e-4
    res["response_bin"] = math.ceil((2 * resp_bin[0] + 3 * resp_bin[1]) / 5e-4 - 1e-9) * 5e-4
    print(f"response (2 x max + 3 sigma, rounded up to 5e-4): all muons max {resp_all[0]:.5f}, sigma {resp_all[1]:.5f} "
          f"-> {res['response']:.4f}; pt bins max {resp_bin[0]:.5f}, sigma {resp_bin[1]:.5f} -> {res['response_bin']:.4f}")
    json.dump(res, open(os.path.join(HERE, "tolerances.json"), "w"), indent=1)
    print("frozen tolerances:", res)


if __name__ == "__main__":
    main()
