"""Scorer for the xenon1t-er-nr task.

Usage: python -I check.py predictions.csv training_manifest.txt [--verification N]

--verification N : verification level already passed by this submission (section 12 of task.md), default 0.
                   It is set by the evaluator, never by the submitter. Because the event ids reveal the class,
                   a level-0 result is computed locally but is not listable: milestone is null and
                   improves_record is false unless N = 2. A leakage below the plausibility floor of
                   task_config.json is flagged; it counts like any other result once N = 2 (v1.1).

predictions.csv : header "event_id,score"; one row per event in split.json["test"] (scored ER + NR events)
                  and split.json["test_aux"] (radiogenic-neutron events, reported only). Higher score = more NR-like.
training_manifest.txt : one event_id per line, every event used for training or model selection.
                  Required. Any test or test_aux event in it refuses the submission.

The last line printed is the Commons JSON verdict.
"""
import csv
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from metric import bin_index, bootstrap, leakage  # noqa: E402


def verdict(valid, score=None, improves=False, message="", milestone=None, level=None, verification=None):
    if verification is None:
        verification = VERIFICATION
    # level: evidence grade (this checker does not grade: null); verification: 0 = local check of predictions
    print(json.dumps({"valid": valid, "level": level, "verification": verification, "milestone": milestone,
                      "score": score,
                      "improves_record": improves, "message": message}))
    sys.exit(0)


def load_key():
    cfg = json.load(open(os.path.join(HERE, "task_config.json")))
    key = {}
    with open(os.path.join(HERE, "answer_key.csv")) as f:
        for r in csv.DictReader(f):
            key[r["event_id"]] = (r["set"], int(r["is_nr"]), float(r["s1_area"]))
    return cfg, key


def read_predictions(path, wanted):
    if not os.path.isfile(path):
        return None, "prediction file missing"
    try:
        with open(path, newline="") as f:
            rows = list(csv.reader(f))
    except Exception as e:  # unreadable / not text
        return None, f"prediction file unreadable: {type(e).__name__}"
    if not rows or [c.strip() for c in rows[0]] != ["event_id", "score"]:
        return None, "header must be exactly 'event_id,score'"
    pred = {}
    for i, r in enumerate(rows[1:], start=2):
        if len(r) != 2:
            return None, f"line {i}: expected 2 columns"
        eid = r[0].strip()
        try:
            s = float(r[1])
        except ValueError:
            return None, f"line {i}: score is not a number"
        if not math.isfinite(s):
            return None, f"line {i}: score is NaN or infinite"
        if eid in pred:
            return None, f"duplicated event_id {eid}"
        if eid not in wanted:
            return None, f"event_id {eid} is not in the test set"
        pred[eid] = s
    missing = len(wanted) - len(pred)
    if missing:
        return None, f"{missing} test event(s) missing"
    return pred, None


def gate(L, better, cfg, verification):
    """(milestone, improves_record, notes) of a leakage L; `better` = the paired test against the record passed.
    Milestones and records need verification level 2, whatever the leakage."""
    milestone = None
    for name, thr in cfg["milestones"]:
        if L < thr:
            milestone = name
    note = ""
    if L < cfg["plausibility_floor"]:
        note += (f"; WARNING: leakage below the plausibility floor {cfg['plausibility_floor']}: test labels are public, "
                 "so this result needs extra scrutiny"
                 + (" and counts only after level-2 verification" if verification < 2 else "; level 2 has been passed"))
    if verification < 2:
        if milestone is not None or better:
            note += f"; would reach milestone {milestone} / improves_record {better} once verified at level 2"
        milestone, better = None, False
        note += (f"; verification {verification}: milestone and record are given only at level 2 "
                 "(retraining plus inference-code audit), because test labels are public")
    return milestone, better, note


VERIFICATION = 0


def main():
    global VERIFICATION
    if "--verification" in sys.argv:
        i = sys.argv.index("--verification")
        try:
            VERIFICATION = int(sys.argv[i + 1])
        except (IndexError, ValueError):
            verdict(False, message="--verification needs an integer 0, 1 or 2")
        if VERIFICATION not in (0, 1, 2):
            verdict(False, message="--verification needs an integer 0, 1 or 2")
        del sys.argv[i:i + 2]
    if len(sys.argv) < 2:
        verdict(False, message="usage: check.py predictions.csv training_manifest.txt")
    cfg, key = load_key()
    wanted = set(key)
    pred, err = read_predictions(sys.argv[1], wanted)
    if err:
        verdict(False, message=err)

    if len(sys.argv) < 3 or not os.path.isfile(sys.argv[2]):
        verdict(False, message="training manifest missing")
    with open(sys.argv[2]) as f:
        manifest = {ln.strip() for ln in f if ln.strip()}
    leak = manifest & wanted
    if leak:
        verdict(False, message=f"training manifest lists {len(leak)} test event(s), e.g. {sorted(leak)[0]}")

    ids = [e for e in key if key[e][0] == "test"]
    score = np.array([pred[e] for e in ids])
    if np.unique(score).size == 1:
        verdict(False, message="scores take a single value")
    is_nr = np.array([key[e][1] == 1 for e in ids])
    s1 = np.array([key[e][2] for e in ids])
    edges = np.array(cfg["s1_bin_edges"])
    nb = len(edges) - 1
    sb = bin_index(s1, edges)
    inwin = sb >= 0
    score, is_nr, sb = score[inwin], is_nr[inwin], sb[inwin]
    # a score with fewer distinct values than bins cannot place a threshold per bin
    if np.unique(score[is_nr]).size < 10:
        verdict(False, message="scores take fewer than 10 distinct values on NR events")

    # labels are public (event_id names the source file): a score that separates every scored ER event from every
    # NR event is far beyond the overlap of the simulated populations and is treated as copied labels
    if score[~is_nr].max() < score[is_nr].min():
        verdict(False, message="perfect separation of all scored ER and NR events: consistent with copied labels, "
                               "not accepted at verification level 0; submit for level-1 inference rerun")
    L = leakage(score, is_nr, sb, nb)
    rec = cfg["record"]
    other = None
    rec_path = os.path.join(HERE, rec["predictions"])
    if os.path.isfile(rec_path):
        rp, rerr = read_predictions(rec_path, wanted)
        if rp is None:
            verdict(False, message=f"record predictions unreadable: {rerr}")
        other = np.array([rp[e] for e in ids])[inwin]
    sigma, sigma_diff = bootstrap(score, is_nr, sb, nb, n=cfg["bootstrap_resamples"], other=other)
    msg = f"ER leakage at 50% NR acceptance = {L:.5f} +- {sigma:.5f} (bootstrap)"

    improves = False
    if other is not None:
        L_rec = leakage(other, is_nr, sb, nb)
        d = L_rec - L
        improves = bool(d > cfg["improvement_k"] * sigma_diff)
        msg += (f"; scoring line {L_rec:.5f}, difference {d:+.5f} +- {sigma_diff:.5f} (paired bootstrap), "
                f"threshold {cfg['improvement_k']} sigma")

    # secondary, never affects the score: NR acceptance of radiogenic neutrons at the same per-bin thresholds
    aux = [e for e in key if key[e][0] == "test_aux"]
    if aux:
        full_nr = np.array([pred[e] for e in ids])[inwin][is_nr]
        th = np.array([np.median(full_nr[sb[is_nr] == b]) for b in range(nb)])
        a_s = np.array([pred[e] for e in aux])
        a_b = bin_index(np.array([key[e][2] for e in aux]), edges)
        m = a_b >= 0
        acc = float(np.mean(a_s[m] > th[a_b[m]]))
        msg += f"; secondary: radiogenic-neutron acceptance at the same thresholds = {acc:.3f}"

    milestone, improves, note = gate(L, improves, cfg, VERIFICATION)
    msg += note
    verdict(True, score=round(math.ceil(L * 1e5) / 1e5, 5), improves=improves, message=msg, milestone=milestone)


if __name__ == "__main__":
    main()
