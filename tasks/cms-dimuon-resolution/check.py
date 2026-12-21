"""Scorer for the task cms-dimuon-resolution.

Usage:
    python -I check.py <submission_dir> [--skim work/skim.npz] [--split split.json] [--n-boot 100] [--no-boot]
                       [--reproduced <dir>]

Milestones and records are given only at verification level 2: the evaluator retrains the submitted code on the
declared training runs, writes the resulting corrections.json into <dir>, and passes --reproduced <dir>. The
reproduced table must give the same S within REPRO_TOL_K x the paired bootstrap uncertainty (and within
REPRO_TOL_ABS). Without --reproduced the verdict has verification 0, and improves_record and milestone are always
false/null; a would-be improvement is reported in the message as a candidate only.

A submission directory contains
    corrections.json         correction tables in the format of task.md section 4 (applied by this checker)
    training_manifest.json   {"train_runs": [...], "selection_runs": [...], ...}

The last line of the output is the Commons JSON verdict.
"""
import argparse
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dimuon as D  # noqa: E402

SKIM_DIGEST = "591913983a1ed383ff539d5635bd6dbdba77d4c7fda327d6d304fa3b9e77f8e3"
CATEGORIES = [(0.0, 0.9), (0.9, 1.6), (1.6, 2.4)]          # max |eta| of the two muons
CAT_WEIGHTS = None                                           # fixed below from the test set
ETA_DIFF_EDGES = [-2.4, -1.6, -0.8, 0.0, 0.8, 1.6, 2.4]
# scale guards (task.md section 6)
# Tolerances frozen from TRAIN and VALIDATION runs only (v1.1 of 2026-12-19; re-derived for v1.2 on 2026-12-21
# with the fixed-tail scoring fit: TOL_ZCAT 0.08 -> 0.07, MAX_CHI2_PER_NDF 3.0 -> 2.9) (reference/derive_tolerances.py,
# output in reference/derive_tolerances_output.txt and reference/tolerances.json). References: Rochester on
# train and validation, the published beam-spot correction on train and validation, the pilot on validation.
# Scale guards: max |shift| + 3 x the statistical error expected at the test size, rounded up.
TOL_JPSI = 8e-4          # relative, J/psi vs PDG (prompt-enriched fixed set)
TOL_UPS = 11e-4          # relative, Upsilon(1S) vs PDG (prompt-enriched fixed set)
TOL_ZCAT = 0.07          # GeV, Z category peak vs M_Z_TARGET
TOL_ZDIFF = 0.17         # GeV, Z peak in bins of mu+ eta and mu- eta vs M_Z_TARGET
# Retention (one-sided): pairs of the fixed Z set with corrected mass in [75, 105] GeV may not fall below the
# Rochester count by more than this fraction (2 x max reference change + 3 sigma).
TOL_RETENTION = 6e-4
# Fit quality: chi2/ndf of each category fit (ndf + 2 x largest reference excess scaled to test size + 3 sqrt(2 ndf)).
MAX_CHI2_PER_NDF = 2.9
# Correction size over all test muons (2 x the largest reference value): quantiles of |delta(q/pt)| / |q/pt|
# and of |delta(q/pt)| / (relPtErr |q/pt|).
MAX_R_Q99 = 0.124
MAX_Z_Q90 = 1.4
MAX_Z_Q99 = 8.4
# Unit response (v1.2): mean over the muons of the fixed Z set of the local slope d ln pt'/d ln pt (dimuon.
# response_slope), minus 1; over all muons and in bins of the reconstructed pt. Limits: 2 x the largest reference
# value + 3 sigma at test size (reference/derive_tolerances.py), from train and validation runs only.
RESPONSE_PT_EDGES = [0.0, 35.0, 42.0, 50.0, 65.0, 1e9]
MAX_RESPONSE_DEV = 0.0005
MAX_RESPONSE_DEV_BIN = 0.0015
# Fixed pair sets (v1.1): selected on the Rochester-corrected mass, independent of the submission.
SET_DOC = os.path.join(HERE, "reference", "rochester_2016bUL.json")
JPSI_SET = (2.8, 3.4)
UPS_SET = (8.7, 10.3)
PROMPT_DXYBS = 0.01      # cm; both muons |dxybs| below this for the J/psi and Upsilon guards
# scoring line and threshold (task.md sections 9, 10)
SCORING_LINE_DOC = os.path.join(HERE, "reference", "pilot_table.json")
# best public result: published CMS H->mumu beam-spot correction (2016 GeoFit) after Rochester UL2016
PUBLIC_BEST_DOC = os.path.join(HERE, "reference", "geofit_2016_rochester.json")
THRESH_K = 3.0           # improvement must exceed THRESH_K x paired bootstrap sigma
THRESH_REL = 0.005       # and at least 0.5 % of the scoring-line value
BOOT_SEED = 20261218
GRADE = "B"              # evidence grade of a data task with physics-defined truth (datasets.md)


VERIFICATION = 0
REPRO_TOL_K = 1.0
REPRO_TOL_ABS = 0.002    # GeV


def verdict(valid, score=None, milestone=None, improves=False, message=""):
    print(json.dumps({"valid": bool(valid), "level": GRADE if valid else None, "verification": VERIFICATION,
                      "milestone": milestone, "score": score, "improves_record": bool(improves),
                      "message": message}))
    sys.exit(0)


def categories(d):
    emax = np.maximum(np.abs(d["mu1_eta"]), np.abs(d["mu2_eta"]))
    return [(emax >= lo) & (emax < hi) for lo, hi in CATEGORIES]


def score_of(m, cats, weights, w=None):
    sig, fits = [], []
    for c, tails in zip(cats, D.Z_TAILS):
        f = D.fit_z(m[c], weights=None if w is None else w[c], tails=tails)
        sig.append(f.values["sigma"])
        fits.append(f)
    return float(np.dot(weights, sig)), sig, fits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("submission")
    ap.add_argument("--skim", default=os.path.join(HERE, "work", "skim.npz"))
    ap.add_argument("--split", default=os.path.join(HERE, "split.json"))
    ap.add_argument("--n-boot", type=int, default=100)
    ap.add_argument("--no-boot", action="store_true", help="skip the bootstrap (no improvement claim possible)")
    ap.add_argument("--reproduced", default=None,
                    help="directory with the corrections.json produced by the evaluator's level-2 retraining")
    args = ap.parse_args()

    # ---- task data
    try:
        d = D.load_skim(args.skim)
        split = D.load_json(args.split)
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"task data unavailable: {e}")
    if D.skim_digest(d) != SKIM_DIGEST:
        verdict(False, message="skim content does not match the pinned digest; rebuild with skim.py from the files in data_manifest.json")
    test_runs = set(split["test"]["runs"])
    dt = D.subset(d, np.isin(d["run"], sorted(test_runs)))
    print(f"test set: {len(test_runs)} runs, {len(dt['run'])} muon pairs")

    # ---- submission files
    sub = args.submission
    cpath = os.path.join(sub, "corrections.json")
    mpath = os.path.join(sub, "training_manifest.json")
    if not os.path.isfile(cpath):
        verdict(False, message="corrections.json missing")
    try:
        doc = D.load_json(cpath)
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"corrections.json unreadable: {e}")
    try:
        D.validate_table_doc(doc)
    except ValueError as e:
        verdict(False, message=f"corrections.json invalid: {e}")
    if not os.path.isfile(mpath):
        verdict(False, message="training_manifest.json missing")
    try:
        man = D.load_json(mpath)
        used = set(int(r) for r in man["train_runs"]) | set(int(r) for r in man.get("selection_runs", []))
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"training_manifest.json unreadable or lacks 'train_runs': {e}")
    leak = sorted(used & test_runs)
    if leak:
        verdict(False, message=f"training manifest lists test runs {leak[:5]}{'...' if len(leak) > 5 else ''}")

    # ---- apply
    try:
        m, p1, p2 = D.corrected_mass(dt, doc)
    except ValueError as e:
        verdict(False, message=f"corrections cannot be applied: {e}")
    if not np.all(np.isfinite(m)):
        verdict(False, message="corrected masses contain NaN or infinite values")

    # ---- fixed pair sets (independent of the submission)
    m_set, _, _ = D.corrected_mass(dt, D.load_json(SET_DOC))
    zset = (m_set > D.Z_SET_WINDOW[0]) & (m_set < D.Z_SET_WINDOW[1])
    prompt = np.maximum(np.abs(dt["mu1_dxybs"]), np.abs(dt["mu2_dxybs"])) < PROMPT_DXYBS
    jset = prompt & (m_set > JPSI_SET[0]) & (m_set < JPSI_SET[1])
    uset = prompt & (m_set > UPS_SET[0]) & (m_set < UPS_SET[1])
    cats = [c & zset for c in categories(dt)]
    weights = np.array([np.sum(c) for c in cats], dtype=float)
    weights /= weights.sum()
    print(f"fixed sets (Rochester-corrected mass): Z {int(zset.sum())}, J/psi {int(jset.sum())}, Upsilon {int(uset.sum())} pairs")

    # ---- scale guards
    fj = D.fit_onia(m[jset], 2.9, 3.3, 3.097, 0.035)
    fu = D.fit_onia(m[uset], 9.0, 9.9, 9.46, 0.085)
    S, sig, zf = score_of(m, cats, weights)
    if not (fj.valid and fu.valid and all(f.valid for f in zf)):
        verdict(False, message="a peak fit did not converge; the corrected spectrum is not a usable resonance spectrum")
    problems = []
    # ---- retention, fit quality and correction size guards (v1.1)
    inwin = lambda x: int(((x[zset] > D.Z_HIST[0]) & (x[zset] < D.Z_HIST[1])).sum())  # noqa: E731
    n_sub, n_ref = inwin(m), inwin(m_set)
    ret = n_sub / n_ref - 1
    print(f"retention: {n_sub} of the fixed Z set in [75, 105] GeV vs {n_ref} with Rochester ({ret:+.5f})")
    if ret < -TOL_RETENTION:
        problems.append(f"Z candidates in the fit window dropped by {-ret:.5f} relative to the reference (tolerance {TOL_RETENTION})")
    for (lo, hi), f in zip(CATEGORIES, zf):
        if f.chi2 > MAX_CHI2_PER_NDF * f.ndf:
            problems.append(f"Z fit in max|eta| [{lo},{hi}) has chi2/ndf = {f.chi2:.0f}/{f.ndf} > {MAX_CHI2_PER_NDF}")
    r1, z1 = D.correction_size(doc, dt, 1)
    r2, z2 = D.correction_size(doc, dt, 2)
    rr, zz = np.concatenate([r1, r2]), np.concatenate([z1, z2])
    rq99, zq90, zq99 = float(np.quantile(rr, 0.99)), float(np.quantile(zz, 0.90)), float(np.quantile(zz, 0.99))
    print(f"correction size: q99 |dk|/|k| = {rq99:.4f} (max {MAX_R_Q99}), q90/q99 |dk|/(relPtErr |k|) = {zq90:.3f}/{zq99:.3f} (max {MAX_Z_Q90}/{MAX_Z_Q99})")
    if rq99 > MAX_R_Q99 or zq90 > MAX_Z_Q90 or zq99 > MAX_Z_Q99:
        problems.append(f"per-muon corrections too large: q99 |dk|/|k| = {rq99:.4f} (max {MAX_R_Q99}), "
                        f"q90/q99 in relPtErr units = {zq90:.2f}/{zq99:.2f} (max {MAX_Z_Q90}/{MAX_Z_Q99})")
    # ---- unit-response guard (v1.2): mean local slope d ln pt'/d ln pt over the muons of the fixed Z set
    sl, pts = zip(*(D.response_slope(doc, dt, i) for i in (1, 2)))
    sl, pts = np.concatenate([x[zset] for x in sl]), np.concatenate([x[zset] for x in pts])
    dev_all = float(np.mean(sl) - 1)
    dev_bins = []
    for lo, hi in zip(RESPONSE_PT_EDGES[:-1], RESPONSE_PT_EDGES[1:]):
        sel = (pts >= lo) & (pts < hi)
        dev_bins.append(float(np.mean(sl[sel]) - 1) if sel.any() else 0.0)
    print(f"response: mean d ln pt'/d ln pt - 1 = {dev_all:+.5f} (max {MAX_RESPONSE_DEV}); in pt bins "
          f"{RESPONSE_PT_EDGES[:-1]} GeV: " + " ".join(f"{x:+.5f}" for x in dev_bins) + f" (max {MAX_RESPONSE_DEV_BIN})")
    if abs(dev_all) > MAX_RESPONSE_DEV or max(abs(x) for x in dev_bins) > MAX_RESPONSE_DEV_BIN:
        worst = int(np.argmax(np.abs(dev_bins)))
        problems.append(f"correction does not keep unit momentum response: mean d ln pt'/d ln pt - 1 = {dev_all:+.4f} "
                        f"(max {MAX_RESPONSE_DEV}), and {dev_bins[worst]:+.4f} for pt in "
                        f"[{RESPONSE_PT_EDGES[worst]:g}, {RESPONSE_PT_EDGES[worst + 1]:g}) GeV (max {MAX_RESPONSE_DEV_BIN})")
    rj = fj.values["M"] / D.M_JPSI_PDG - 1
    ru = fu.values["M"] / D.M_UPS1_PDG - 1
    print(f"prompt-enriched fixed sets (|dxybs| < {PROMPT_DXYBS} cm) J/psi peak {fj.values['M']:.5f} GeV ({rj * 1e4:+.1f}e-4 vs PDG), Upsilon(1S) {fu.values['M']:.4f} GeV ({ru * 1e4:+.1f}e-4)")
    if abs(rj) > TOL_JPSI:
        problems.append(f"J/psi peak off by {rj * 1e4:+.1f}e-4 (tolerance {TOL_JPSI * 1e4:.0f}e-4)")
    if abs(ru) > TOL_UPS:
        problems.append(f"Upsilon(1S) peak off by {ru * 1e4:+.1f}e-4 (tolerance {TOL_UPS * 1e4:.0f}e-4)")
    for (lo, hi), f in zip(CATEGORIES, zf):
        dm = f.values["M"] - D.M_Z_TARGET
        print(f"Z, max|eta| in [{lo}, {hi}): M = {f.values['M']:.3f}, sigma = {f.values['sigma']:.4f} +- {f.errors['sigma']:.4f} GeV, chi2/ndf = {f.chi2:.0f}/{f.ndf}")
        if abs(dm) > TOL_ZCAT:
            problems.append(f"Z peak in max|eta| [{lo},{hi}) off by {dm:+.3f} GeV (tolerance {TOL_ZCAT})")
    qplus1 = dt["mu1_charge"] > 0
    eta_p = np.where(qplus1, dt["mu1_eta"], dt["mu2_eta"])
    eta_m = np.where(qplus1, dt["mu2_eta"], dt["mu1_eta"])
    diffs = []
    for lab, e in (("mu+", eta_p), ("mu-", eta_m)):
        for i in range(len(ETA_DIFF_EDGES) - 1):
            c = zset & (e >= ETA_DIFF_EDGES[i]) & (e < ETA_DIFF_EDGES[i + 1])
            f = D.fit_z(m[c])
            dm = f.values["M"] - D.M_Z_TARGET
            diffs.append(dm)
            if abs(dm) > TOL_ZDIFF or not f.valid:
                problems.append(f"Z peak for {lab} eta in [{ETA_DIFF_EDGES[i]},{ETA_DIFF_EDGES[i + 1]}) off by {dm:+.3f} GeV (tolerance {TOL_ZDIFF})")
    print("Z peak shifts in bins of mu+ / mu- eta (GeV):", " ".join(f"{x:+.3f}" for x in diffs))
    print(f"score S = sum_k w_k sigma_k = {S:.4f} GeV (weights {np.round(weights, 4).tolist()}, sigma {np.round(sig, 4).tolist()})")
    if problems:
        verdict(False, score=None, message="guard failed: " + "; ".join(problems))

    # ---- scoring line, public best and bootstrap
    line_doc = D.load_json(SCORING_LINE_DOC)
    m_line, _, _ = D.corrected_mass(dt, line_doc)
    S_line, _, _ = score_of(m_line, cats, weights)
    pub_doc = D.load_json(PUBLIC_BEST_DOC)
    m_pub, _, _ = D.corrected_mass(dt, pub_doc)
    S_pub, _, _ = score_of(m_pub, cats, weights)
    print(f"scoring line (internal pilot) S = {S_line:.4f} GeV; best public (Rochester UL2016 + published 2016 beam-spot correction) S = {S_pub:.4f} GeV")
    if args.no_boot:
        verdict(True, score=round(S, 4), milestone=None, improves=False,
                message=f"S = {S:.4f} GeV (no bootstrap run, no improvement claim); line {S_line:.4f}")
    key = dt["run"].astype(np.int64) * 100000 + dt["lumi"].astype(np.int64)
    uniq, inv = np.unique(key, return_inverse=True)
    H_sub = [D.z_hist_by_unit(m[c], inv[c], len(uniq)) for c in cats]
    H_line = [D.z_hist_by_unit(m_line[c], inv[c], len(uniq)) for c in cats]
    rng = np.random.default_rng(BOOT_SEED)
    bs, bd = [], []

    def boot_score(H, w):
        return float(np.dot(weights, [D.fit_z(None, counts=w @ h, tails=t).values["sigma"]
                                      for h, t in zip(H, D.Z_TAILS)]))
    for _ in range(args.n_boot):
        w = rng.poisson(1.0, len(uniq)).astype(float)
        s_sub = boot_score(H_sub, w)
        s_line = boot_score(H_line, w)
        bs.append(s_sub)
        bd.append(s_line - s_sub)
    err = float(np.std(bs, ddof=1))
    derr = float(np.std(bd, ddof=1))
    delta = S_line - S
    passes = delta > THRESH_K * derr and delta >= THRESH_REL * S_line
    beats_pub = (S_pub - S) >= THRESH_REL * S_pub
    msg = (f"S = {S:.4f} +- {err:.4f} GeV (stat, bootstrap over lumisections); scoring line {S_line:.4f}; "
           f"line - S = {delta:+.4f} +- {derr:.4f} GeV (paired); threshold max({THRESH_K:g} sigma, {THRESH_REL * 100:g}% of line)")
    if args.reproduced is None:
        if passes or beats_pub:
            msg += ("; CANDIDATE " + ("record" if passes else "beats-public-best")
                    + ": milestones and records need verification level 2 (--reproduced)")
        verdict(True, score=round(S, 4), milestone=None, improves=False, message=msg)
    # ---- level 2: the evaluator's retrained table must reproduce S
    global VERIFICATION
    try:
        rdoc = D.load_json(os.path.join(args.reproduced, "corrections.json"))
        D.validate_table_doc(rdoc)
        m_rep, _, _ = D.corrected_mass(dt, rdoc)
        S_rep, _, _ = score_of(m_rep, cats, weights)
    except Exception as e:  # noqa: BLE001
        verdict(True, score=round(S, 4), message=msg + f"; level-2 reproduction unusable: {e}")
    tol = max(REPRO_TOL_K * derr, REPRO_TOL_ABS)
    if abs(S_rep - S) > tol:
        verdict(True, score=round(S, 4), message=msg + f"; level-2 reproduction FAILED: retrained S = {S_rep:.4f}, "
                f"differs by {S_rep - S:+.4f} > {tol:.4f} GeV")
    VERIFICATION = 2
    milestone = "beats-scoring-line" if passes else ("beats-public-best" if beats_pub else None)
    verdict(True, score=round(S, 4), milestone=milestone, improves=passes,
            message=msg + f"; level-2 reproduction OK (retrained S = {S_rep:.4f})")


if __name__ == "__main__":
    main()
