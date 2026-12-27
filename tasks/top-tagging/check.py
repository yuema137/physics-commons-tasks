"""Scorer for the task `top-tagging` (Top Quark Tagging Reference Dataset, official test set).

Usage:  python -I check.py SUBMISSION_DIR [--data DATA_DIR] [--boot 1000]

SUBMISSION_DIR must contain
  predictions.csv  header `event_id,score`, one row per test jet, event_id = test-NNNNNN (row number in test.h5),
                   score = real number, higher = more top-like
  manifest.json    {"training": [...], "selection": [...], "external_data": [...], "seeds": [...]}
                   training / selection list unit ranges such as "train:0-1211000" or "val:0-403000" (end exclusive)

Primary metric (published protocol of arXiv:1902.09914 and later papers): background rejection R30 = 1/eps_B at
signal efficiency eps_S = 0.3 (higher is better) on the full official test set (all 404,000 jets).
Secondary (never scored): R50, AUC, R50 with QCD reweighted to the top |eta| distribution, and R30 / R50 on the
397,704 jets that are not bit-identical to a train or val jet (split.json, duplicate_rows).
The last line of output is the Commons JSON verdict.
Dependencies: numpy, h5py, tables (to read the label column of the pinned test.h5).
"""
import argparse
import csv
import hashlib
import json
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_DATA = os.path.normpath(os.path.join(HERE, "..", "..", "toptag", "data"))

N_TEST = 404000
EPS_S = 0.3
# Scoring line (task.md section 10): best public R30 on this test set as of 2026-12-18.
LINE_R30 = 3486.0         # OmniLearned-L, arXiv:2510.24066v2, Table 2 (mean of 5 trainings)
LINE_SIGMA = 157.0        # std over 5 trainings quoted with the line
STRONG_R30 = 5000.0       # strong target (task.md section 9)
# Record rule (task.md section 9): fixed and inclusive, R30 >= 5000. It equals the strong target, so full points and
# the record coincide. It does not depend on the submission's own bootstrap error.
RECORD_R30 = STRONG_R30
NEAR_LINE_R30 = LINE_R30 - LINE_SIGMA  # 3329: within one printed training spread of the line
# Secondary reference values (information only)
BEST_R50 = 693.0          # L-GATr-slim-f.t. 48M, arXiv:2608.02735v1, Table 4
BEST_AUC = 0.9880         # OmniLearned-M/L, arXiv:2510.24066v2, Table 2
# Refusal thresholds (task.md section 8)
MIN_BKG_PASS = 20         # fewer background jets above the eps_S = 0.5 cut means R50 > ~10,000: label or truth copy
MIN_BKG_PASS_30 = 10      # R30 > ~20,000 (public best 3486, i.e. ~57 background jets pass)
MAX_AUC = 0.999
MAX_TIE_SIGNAL_FRAC = 0.005
MAX_BLOCK_ICC = 0.004     # intra-block score correlation over aligned 10-row blocks; per-jet taggers give < 0.0015
BOOT_SEED = 20261218


VERIFICATION = 0  # set from --verification in main()


def decide(r30):
    """(is_record, milestone) for an R30 value, before the verification gate."""
    if r30 >= RECORD_R30:
        return True, "above-scoring-line"
    if r30 >= NEAR_LINE_R30:
        return False, "consistent-with-public-best"
    return False, None


def verdict(valid, score=None, improves=False, milestone=None, message=""):
    print(json.dumps({"valid": bool(valid), "level": None, "verification": VERIFICATION, "milestone": milestone,
                      "score": score, "improves_record": bool(improves), "message": message}))
    sys.exit(0)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 22), b""):
            h.update(b)
    return h.hexdigest()


def load_labels(data_dir):
    path = os.path.join(data_dir, "test.h5")
    man = json.load(open(os.path.join(HERE, "data_manifest.json")))
    want = {f["name"]: f for f in man["files"]}["test.h5"]["sha256"]
    got = sha256(path)
    if got != want:
        raise RuntimeError(f"test.h5 sha256 {got} does not match data_manifest.json {want}")
    import h5py
    import tables
    with h5py.File(path, "r") as f:
        raw = f["table/table"].attrs["values_block_1_kind"]
    names = re.findall(r"S'([^']*)'", raw.decode() if isinstance(raw, bytes) else str(raw))
    with tables.open_file(path, "r") as f:
        v1 = f.root.table.table.read(field="values_block_1")
    y = v1[:, names.index("is_signal_new")].astype(np.int8)
    assert len(y) == N_TEST
    # jet |eta| from the constituent sum (for the eta-reweighted secondary metric)
    abseta = np.empty(N_TEST)
    with tables.open_file(path, "r") as f:
        t = f.root.table.table
        for a in range(0, N_TEST, 50000):
            v0 = t.read(a, min(N_TEST, a + 50000), field="values_block_0")[:, :800].reshape(-1, 200, 4).astype(np.float64)
            J = v0.sum(1)
            abseta[a:a + len(J)] = np.abs(np.arcsinh(J[:, 3] / np.hypot(J[:, 1], J[:, 2])))
    return y, abseta


def eta_weights(y, abseta, nbins=20):
    """Background weights that give QCD jets the |eta| distribution of top jets (signal weights 1)."""
    edges = np.linspace(0, 2.0, nbins + 1)
    b = np.clip(np.digitize(abseta, edges) - 1, 0, nbins - 1)
    hs = np.bincount(b[y == 1], minlength=nbins) / (y == 1).sum()
    hb = np.bincount(b[y == 0], minlength=nbins) / (y == 0).sum()
    w = np.where(y == 1, 1.0, (hs / np.maximum(hb, 1e-12))[b])
    return w


def read_predictions(path):
    if not os.path.isfile(path):
        verdict(False, message="predictions.csv missing")
    try:
        with open(path, newline="") as f:
            r = csv.reader(f)
            header = next(r)
            if [h.strip() for h in header] != ["event_id", "score"]:
                verdict(False, message=f"bad header {header!r}; expected event_id,score")
            ids, vals = [], []
            for k, row in enumerate(r):
                if len(row) != 2:
                    verdict(False, message=f"line {k + 2}: expected 2 columns, got {len(row)}")
                ids.append(row[0].strip())
                vals.append(row[1].strip())
    except (UnicodeDecodeError, csv.Error, StopIteration) as e:
        verdict(False, message=f"predictions.csv unreadable: {e}")
    try:
        s = np.array([float(v) for v in vals], dtype=np.float64)
    except ValueError as e:
        verdict(False, message=f"non-numeric score: {e}")
    return ids, s


def check_ids(ids):
    pat = re.compile(r"^test-(\d{6})$")
    rows = np.full(len(ids), -1, dtype=np.int64)
    for k, i in enumerate(ids):
        m = pat.match(i)
        if not m or int(m.group(1)) >= N_TEST:
            verdict(False, message=f"event_id {i!r} is not in the test set")
        rows[k] = int(m.group(1))
    counts = np.bincount(rows, minlength=N_TEST)
    if (counts > 1).any():
        verdict(False, message=f"duplicated event_id test-{int(np.flatnonzero(counts > 1)[0]):06d}")
    if (counts == 0).any():
        verdict(False, message=f"{int((counts == 0).sum())} test jets missing, e.g. test-{int(np.flatnonzero(counts == 0)[0]):06d}")
    return rows


RANGE = re.compile(r"^(train|val|test):(\d+)-(\d+)$")
ID = re.compile(r"^(train|val|test)-(\d+)$")


def check_manifest(path):
    if not os.path.isfile(path):
        verdict(False, message="manifest.json missing (training manifest is required)")
    try:
        m = json.load(open(path))
    except (json.JSONDecodeError, UnicodeDecodeError) as e:
        verdict(False, message=f"manifest.json unreadable: {e}")
    for key in ("training", "selection", "external_data", "seeds"):
        if key not in m or not isinstance(m[key], list):
            verdict(False, message=f"manifest.json: list field '{key}' missing")
    for key in ("training", "selection"):
        for u in m[key]:
            if not isinstance(u, str) or not (RANGE.match(u) or ID.match(u)):
                verdict(False, message=f"manifest.json: unit {u!r} in '{key}' is not 'split:start-end' or 'split-N'")
            if u.startswith("test"):
                verdict(False, message=f"manifest.json lists test unit {u!r} in '{key}': training or selection on test jets")
    for e in m["external_data"]:
        if isinstance(e, str) and re.search(r"2603256|toptag.*test|test\.h5", e, re.I):
            verdict(False, message=f"manifest.json: external data {e!r} refers to the test file of this record")
    return m


def roc_points(s_sorted_desc_groups_end, ysig, ybkg):
    tp = np.concatenate([[0.0], np.cumsum(ysig)[s_sorted_desc_groups_end]])
    fp = np.concatenate([[0.0], np.cumsum(ybkg)[s_sorted_desc_groups_end]])
    return tp / tp[-1], fp / fp[-1]


def rejection(tpr, fpr, eps):
    f = np.interp(eps, tpr, fpr)
    return math.inf if f <= 0 else 1.0 / f


def auc_from_ranks(y, s):
    order = np.argsort(s, kind="mergesort")
    ss = s[order]
    ranks = np.empty(len(s))
    # average ranks for ties
    starts = np.flatnonzero(np.r_[True, ss[1:] != ss[:-1]])
    ends = np.r_[starts[1:], len(ss)]
    avg = (starts + ends + 1) / 2.0
    ranks[order] = np.repeat(avg, ends - starts)
    n1 = int(y.sum())
    n0 = len(y) - n1
    return (math.fsum(ranks[y == 1]) - n1 * (n1 + 1) / 2) / (n1 * n0)


def block_icc(y, s, k=10):
    """Intra-block correlation of scores over aligned 10-row blocks of test.h5.

    test.h5 stores jets in runs of same-class jets; 99.99 % of aligned 10-row blocks are pure. Scores are converted to
    centred ranks within each class, and the mean pairwise product inside pure blocks is divided by the variance.
    Independent per-jet scores give ~0 (honest taggers measured 0.0004-0.0013, random scores |ICC| < 0.0008);
    any use of neighbouring rows (block or window averaging) raises it (task.md section 13).
    """
    r = np.empty(len(s))
    for c in (0, 1):
        m = y == c
        rk = np.argsort(np.argsort(s[m], kind="mergesort"), kind="mergesort") / (m.sum() - 1)
        r[m] = rk - rk.mean()
    n = len(s) // k * k
    R = r[:n].reshape(-1, k)
    Y = y[:n].reshape(-1, k)
    R = R[Y.min(1) == Y.max(1)]
    pair = ((R.sum(1) ** 2 - (R ** 2).sum(1)) / (k * (k - 1))).mean()
    return float(pair / (R ** 2).mean())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("submission")
    ap.add_argument("--data", default=os.environ.get("TOPTAG_DATA", DEFAULT_DATA))
    ap.add_argument("--boot", type=int, default=1000)
    ap.add_argument("--verification", type=int, choices=(0, 1, 2), default=0,
                    help="verification level already passed (task.md section 12). Test labels are public and test jets "
                         "are identifiable by content, so milestone and improves_record are given only at level 2 "
                         "(retrained from code, seeds and manifest, inference code audited). Only the evaluator sets 2.")
    a = ap.parse_args()
    global VERIFICATION
    VERIFICATION = a.verification

    ids, s = read_predictions(os.path.join(a.submission, "predictions.csv"))
    if len(ids) == 0:
        verdict(False, message="predictions.csv has no rows")
    if not np.all(np.isfinite(s)):
        verdict(False, message="NaN or infinite score")
    rows = check_ids(ids)
    manifest = check_manifest(os.path.join(a.submission, "manifest.json"))
    try:
        y_all, abseta_all = load_labels(a.data)
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"evaluator data problem (not the submission's fault): {e}")
    score_all = np.empty(N_TEST)
    score_all[rows] = s
    if np.unique(score_all).size < 2:
        verdict(False, message="constant scores")
    # deduplicated subset (secondary): test rows not bit-identical to any train/val jet (split.json)
    keep = np.ones(N_TEST, dtype=bool)
    keep[np.asarray(json.load(open(os.path.join(HERE, "split.json")))["sets"]["test"]["duplicate_rows"], dtype=np.int64)] = False

    # primary: all 404,000 test jets, as in the published protocol
    score, y, abseta = score_all, y_all, abseta_all
    order = np.argsort(-score, kind="mergesort")
    ss = score[order]
    ends = np.flatnonzero(np.r_[ss[1:] != ss[:-1], True])
    ysig = (y[order] == 1).astype(float)
    ybkg = 1.0 - ysig
    tpr, fpr = roc_points(ends, ysig, ybkg)
    # resolution at the working points: the tie group that crosses eps_S must be small
    for eps in (0.3, 0.5):
        k = int(np.searchsorted(tpr, eps))
        if k < len(tpr) and tpr[k] - tpr[k - 1] > MAX_TIE_SIGNAL_FRAC:
            verdict(False, message=f"scores too coarse: one tied value holds {100 * (tpr[k] - tpr[k - 1]):.2f}% of signal at eps_S={eps}")
    n_bkg = int(ybkg.sum())
    r30 = rejection(tpr, fpr, 0.3)
    r50 = rejection(tpr, fpr, 0.5)
    auc = auc_from_ranks(y, score)
    w_eta = eta_weights(y, abseta)[order]
    t_w, f_w = roc_points(ends, ysig * w_eta, ybkg * w_eta)
    r50_etaw = rejection(t_w, f_w, 0.5)
    bkg_pass = n_bkg / r50 if math.isfinite(r50) else 0.0
    bkg_pass30 = n_bkg / r30 if math.isfinite(r30) else 0.0
    if bkg_pass < MIN_BKG_PASS or bkg_pass30 < MIN_BKG_PASS_30 or auc > MAX_AUC:
        verdict(False, message=f"implausible separation (AUC {auc:.5f}; {bkg_pass:.1f} / {bkg_pass30:.1f} background jets pass "
                               "at eps_S=0.5 / 0.3): "
                               "consistent with copying the public labels or the truth-top fields, which are forbidden")
    icc = block_icc(y_all, score_all)  # needs the file order, so all rows
    if icc > MAX_BLOCK_ICC:
        verdict(False, message=f"scores are not per-jet: intra-block correlation {icc:.4f} > {MAX_BLOCK_ICC} "
                               "(scores appear to use neighbouring rows of test.h5, whose order carries the labels)")

    # deduplicated subset, secondary
    sd, yd = score_all[keep], y_all[keep]
    od = np.argsort(-sd, kind="mergesort")
    sds = sd[od]
    ed = np.flatnonzero(np.r_[sds[1:] != sds[:-1], True])
    td, fd = roc_points(ed, (yd[od] == 1).astype(float), (yd[od] == 0).astype(float))
    r30_dedup, r50_dedup = rejection(td, fd, 0.3), rejection(td, fd, 0.5)

    # Poisson bootstrap over test jets (test-sample noise)
    rng = np.random.default_rng(BOOT_SEED)
    boot50, boot30 = [], []
    for _ in range(a.boot):
        w = rng.poisson(1.0, N_TEST).astype(float)[order]
        t, f = roc_points(ends, ysig * w, ybkg * w)
        boot50.append(rejection(t, f, 0.5))
        boot30.append(rejection(t, f, 0.3))
    boot50 = np.array(boot50)
    boot30 = np.array(boot30)
    sig50 = float(np.std(boot50[np.isfinite(boot50)], ddof=1)) if a.boot > 1 else float("nan")
    sig30 = float(np.std(boot30[np.isfinite(boot30)], ddof=1)) if a.boot > 1 else float("nan")

    improves, milestone = decide(r30)
    points = float(np.clip(100.0 * (r30 - LINE_R30) / (STRONG_R30 - LINE_R30), 0, 100))
    r30_rep = math.floor(r30)  # conservative rounding (down)
    would = milestone
    if VERIFICATION < 2:  # public labels, test jets identifiable by content: no milestone or record below level 2
        milestone, improves = None, False
    print(f"R30 = {r30:.1f} +- {sig30:.1f} (primary; all {N_TEST} test jets; bootstrap over test jets, {a.boot} resamples; "
          f"{bkg_pass30:.0f} QCD jets pass the cut)")
    print(f"R50 = {r50:.1f} +- {sig50:.1f}   AUC = {auc:.5f}   (secondary; public best R50 {BEST_R50:.0f}, AUC {BEST_AUC})")
    print(f"R50 with QCD reweighted to the top |eta| distribution = {r50_etaw:.1f} (secondary; R50/R50_etaw = {r50 / r50_etaw:.3f})")
    print(f"deduplicated set ({int(keep.sum())} jets not identical to a train/val jet): R30 = {r30_dedup:.1f}, R50 = {r50_dedup:.1f} (secondary)")
    print(f"intra-block score correlation (file-order test) = {icc:.5f} (refused above {MAX_BLOCK_ICC})")
    print(f"scoring line R30 = {LINE_R30:.0f} +- {LINE_SIGMA:.0f}; a record needs R30 >= {RECORD_R30:.0f}")
    print(f"external data declared: {manifest['external_data']}")
    label = {0: "self-reported", 1: "inference-verified", 2: "reproduced"}[VERIFICATION]
    msg = (f"R30={r30_rep} +- {sig30:.0f} (stat); R50={r50:.1f} +- {sig50:.1f}, AUC={auc:.5f}, R50_etaw={r50_etaw:.1f}, "
           f"dedup R30={r30_dedup:.0f}; line R30 {LINE_R30:.0f}, record from {RECORD_R30:.0f}; {label} on a test set with public labels")
    if VERIFICATION < 2 and would:
        msg += f"; would be '{would}' but milestones and records require verification level 2"
    verdict(True, score=round(points, 2), improves=improves, milestone=milestone, message=msg)


if __name__ == "__main__":
    main()
