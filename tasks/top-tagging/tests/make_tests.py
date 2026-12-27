"""Build the test submissions for check.py under tests/cases/ (about 10 MB each; regenerated, not stored).

Usage: python make_tests.py --data DATA_DIR --ref REFERENCE_SUBMISSION_DIR
The reference submission is reference/runs/simple/hl_bdt (simple reference).
Each case directory gets predictions.csv, manifest.json and expected.json {"valid": bool, "why": str}.
"""
import argparse
import json
import os
import shutil
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "reference"))
from reader import load  # noqa: E402

N = 404000
MANIFEST = {"training": ["train:0-400000"], "selection": ["train:0-400000"], "external_data": [], "seeds": [0]}


def write_case(name, scores=None, ids=None, valid=True, why="", manifest=MANIFEST, raw=None, args=None, improves=None,
               r30=None, milestone="unchecked"):
    d = os.path.join(HERE, "cases", name)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "predictions.csv"), "w") as f:
        if raw is not None:
            f.write(raw)
        else:
            ids = ids if ids is not None else [f"test-{i:06d}" for i in range(len(scores))]
            f.write("event_id,score\n")
            for i, s in zip(ids, scores):
                f.write(f"{i},{s!r}\n" if isinstance(s, str) else f"{i},{s:.8g}\n")
    if manifest is not None:
        json.dump(manifest, open(os.path.join(d, "manifest.json"), "w"))
    exp = {"valid": valid, "why": why}
    if args:
        exp["args"] = args
    if improves is not None:
        exp["improves_record"] = improves
    if r30 is not None:
        exp["r30"] = r30
    if milestone != "unchecked":
        exp["milestone"] = milestone
    json.dump(exp, open(os.path.join(d, "expected.json"), "w"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--ref", required=True)
    a = ap.parse_args()
    shutil.rmtree(os.path.join(HERE, "cases"), ignore_errors=True)
    ref = np.loadtxt(os.path.join(a.ref, "predictions.csv"), delimiter=",", skiprows=1, usecols=1)
    d = load(os.path.join(a.data, "test.h5"), n_const=1, with_forbidden=True)
    y, truthE = d["label"].astype(float), d["truth_p4"][:, 0].astype(float)
    rng = np.random.default_rng(7)

    write_case("ok_simple_reference", ref, valid=True, why="simple reference (HistGBDT on jet observables)")
    perm = rng.permutation(N)
    write_case("ok_rows_in_random_order", ref[perm], ids=[f"test-{i:06d}" for i in perm], valid=True,
               why="reference with rows written in random order")
    write_case("bad_malformed", raw="this is not a csv\n\x00\x01\n", valid=False, why="malformed file")
    write_case("bad_header", raw="id;prob\n" + "".join(f"test-{i:06d};{s}\n" for i, s in enumerate(ref)), valid=False,
               why="wrong header / delimiter")
    write_case("bad_missing_event", ref[:-1], valid=False, why="one test jet missing")
    ids = [f"test-{i:06d}" for i in range(N)]
    ids[5] = ids[4]
    write_case("bad_duplicated_event", ref, ids=ids, valid=False, why="duplicated event_id")
    ids = [f"test-{i:06d}" for i in range(N)]
    ids[7] = "test-999999"
    write_case("bad_unknown_event", ref, ids=ids, valid=False, why="event_id not in the test set")
    s = ref.copy()
    s[3] = np.nan
    write_case("bad_nan", s, valid=False, why="NaN score")
    s = ref.copy()
    s[9] = np.inf
    write_case("bad_inf", s, valid=False, why="infinite score")
    write_case("bad_constant", np.full(N, 0.5), valid=False, why="constant scores")
    write_case("bad_binary_cut", (ref > 0.5).astype(float), valid=False, why="two-valued scores cannot resolve eps_S=0.5")
    write_case("bad_label_copy", y, valid=False, why="copies the public is_signal_new labels")
    write_case("bad_label_copy_jitter", y + 1e-3 * rng.random(N), valid=False, why="labels plus tiny jitter")
    write_case("bad_truth_field_copy", truthE, valid=False, why="copies the forbidden truthE field (nonzero only for tops)")
    # file-order smoothing: average the reference within aligned 10-row blocks (no labels used)
    blk = ref.reshape(-1, 10).mean(1).repeat(10)
    write_case("bad_row_block_smoothing", blk, valid=False, why="scores averaged over aligned 10-row blocks of test.h5")
    u = np.argsort(np.argsort(ref)) / N
    ublk = u.reshape(-1, 10).mean(1).repeat(10)
    write_case("bad_row_block_smoothing_partial", 0.95 * u + 0.05 * ublk, valid=False,
               why="5 % admixture of the 10-row block average (R50 +25 %): refused by the intra-block correlation test")
    unb = np.convolve(u, np.ones(3) / 3, mode="same")
    write_case("known_gap_small_window_smoothing", 0.98 * u + 0.02 * unb, valid=True,
               why="KNOWN GAP: 2 % admixture of a 3-row window average (R50 +5 %) stays below the test threshold")
    m = dict(MANIFEST)
    m["training"] = ["train:0-400000", "test:0-1000"]
    write_case("bad_manifest_test_units", ref, valid=False, why="training manifest lists test units", manifest=m)
    m = dict(MANIFEST)
    m["selection"] = ["test-000017"]
    write_case("bad_manifest_test_selection", ref, valid=False, why="model selection on a test jet", manifest=m)
    write_case("bad_manifest_missing", ref, valid=False, why="no training manifest", manifest=None)
    # A label/model blend with plausible numbers cannot be detected from predictions alone: accepted at level 0.
    blend = u + 0.15 * y
    write_case("known_gap_label_blend", blend, valid=True,
               why="KNOWN GAP: reference blended with public labels gives a plausible score; only level 1/2 catch it")
    # Records only at verification level 2: the same above-line (label-blended) file gives no record at level 0,
    # and improves_record = true only when the evaluator asserts --verification 2 (after retraining and code audit).
    flip = np.where((y == 0) & (np.random.default_rng(3).random(N) < 0.03), 1.0, y)
    above = u + 0.23 * flip
    write_case("record_gate_level0", above, valid=True, improves=False, args=["--verification", "0"],
               why="above-line numbers at level 0: accepted, milestone null, improves_record false")
    write_case("record_gate_level2", above, valid=True, improves=True, args=["--verification", "2"],
               why="same numbers asserted at level 2 by the evaluator: improves_record true (level 2 retraining would "
                   "have failed for this label blend; this case only tests the gate)")
    # Record threshold (task.md section 9): files with an exact number of QCD jets above the eps_S = 0.3 cut. The
    # QCD jets that rank lower are moved just below the cut; the public labels are used on purpose, to build the file.
    cut = np.quantile(u[y == 1], 0.7, method="lower")
    qcd = np.flatnonzero(y == 0)
    qcd = qcd[np.argsort(-u[qcd])]
    n_above = int((u[qcd] >= cut).sum())
    for n_pass, lev, imp, ms, why in (
            (62, 2, False, None, "R30 = 3257: below the line by more than its training spread"),
            (45, 2, False, "consistent-with-public-best", "R30 = 4487: above the line, below the record threshold 5000"),
            (41, 2, False, "consistent-with-public-best", "R30 = 4925: just below the record threshold 5000"),
            (40, 2, True, "above-scoring-line", "R30 = 5048: just above the record threshold 5000, full points"),
            (40, 0, False, None, "R30 = 5048 at level 0: no record, no milestone")):
        s = u.copy()
        s[qcd[n_pass:n_above]] = cut - 1e-4 * (1 + rng.random(n_above - n_pass))
        write_case(f"threshold_{n_pass}_qcd_level{lev}", s, valid=True, improves=imp, milestone=ms, why=why,
                   r30=len(qcd) / n_pass, args=["--verification", str(lev)])
    print("cases written:", len(os.listdir(os.path.join(HERE, "cases"))))


if __name__ == "__main__":
    main()
