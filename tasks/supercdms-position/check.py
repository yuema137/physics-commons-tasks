"""Scorer for supercdms-position.

Usage: python -I check.py predictions.csv training_manifest.txt [--verification N]

predictions.csv : header "event_id,y_pred"; one row per event in split.json["test"] (HOS, 1515 events);
                  y_pred = predicted source position along the scan line, in mm.
training_manifest.txt : one event_id per line, every event used for training, preprocessing, feature selection,
                  model selection or hyperparameter tuning. Required. Any HOS event in it refuses the submission.
declaration.json : required, in the same folder as training_manifest.txt. Declares which data each step used:
                  {"preprocessing_fit_on": "MLS", "feature_selection_on": "MLS", "model_selection_on": "MLS",
                   "hyperparameter_tuning_on": "MLS", "uses_hos_features": false, "uses_hos_position_values": false,
                   "uses_hos_labels": false}. Any other value refuses the submission; the level-2 audit checks it.
--verification N : verification level already passed (set by the evaluator, never by the submitter), default 0.
                  HOS labels are public, so milestones and improves_record are given only at N = 2.

Score: RMSE in mm over all HOS events (pooled), rounded up to 3 decimals. Lower is better.
The last line printed is the Commons JSON verdict.
"""
import csv, hashlib, json, math, os, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from metric import bootstrap, per_position, rmse  # noqa: E402

VERIFICATION = 0
DECLARATION = {"preprocessing_fit_on": "MLS", "feature_selection_on": "MLS", "model_selection_on": "MLS",
               "hyperparameter_tuning_on": "MLS", "uses_hos_features": False, "uses_hos_position_values": False,
               "uses_hos_labels": False}


def verdict(valid, score=None, improves=False, message="", milestone=None):
    print(json.dumps({"valid": valid, "level": None, "verification": VERIFICATION, "milestone": milestone,
                      "score": score, "improves_record": improves, "message": message}))
    sys.exit(0)


def read_predictions(path, wanted):
    if not os.path.isfile(path):
        return None, "prediction file missing"
    try:
        with open(path, newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))
    except Exception as e:
        return None, f"prediction file unreadable: {type(e).__name__}"
    if not rows or [c.strip() for c in rows[0]] != ["event_id", "y_pred"]:
        return None, "header must be exactly 'event_id,y_pred'"
    pred = {}
    for i, r in enumerate(rows[1:], start=2):
        if len(r) != 2:
            return None, f"line {i}: expected 2 columns"
        try:
            eid, v = int(r[0]), float(r[1])
        except ValueError:
            return None, f"line {i}: event_id or y_pred is not a number"
        if not math.isfinite(v):
            return None, f"line {i}: y_pred is NaN or infinite"
        if eid in pred:
            return None, f"duplicated event_id {eid}"
        if eid not in wanted:
            return None, f"event_id {eid} is not in the test set"
        pred[eid] = v
    if len(pred) != len(wanted):
        return None, f"{len(wanted) - len(pred)} test event(s) missing"
    return pred, None


def main():
    global VERIFICATION
    if "--verification" in sys.argv:
        i = sys.argv.index("--verification")
        try:
            VERIFICATION = int(sys.argv[i + 1])
        except (IndexError, ValueError):
            verdict(False, message="--verification needs an integer 0, 1 or 2")
        if VERIFICATION not in (0, 1, 2):
            VERIFICATION = 0
            verdict(False, message="--verification needs an integer 0, 1 or 2")
        del sys.argv[i:i + 2]
    if len(sys.argv) < 2:
        verdict(False, message="usage: check.py predictions.csv training_manifest.txt [--verification N]")
    cfg = json.load(open(os.path.join(HERE, "task_config.json")))
    data = os.path.join(HERE, "data", "zenodo", "extracted", "CDMS_Dataset.csv")
    if not os.path.isfile(data) or hashlib.sha256(open(data, "rb").read()).hexdigest() != cfg["data_sha256"]:
        verdict(False, message="pinned data file missing or checksum mismatch (see data_manifest.json)")
    split = json.load(open(os.path.join(HERE, "split.json")))
    rows = list(csv.DictReader(open(data)))
    test = split["test"]
    wanted = set(test)
    pred, err = read_predictions(sys.argv[1], wanted)
    if err:
        verdict(False, message=err)
    if len(sys.argv) < 3 or not os.path.isfile(sys.argv[2]):
        verdict(False, message="training manifest missing")
    try:
        man = {int(ln) for ln in open(sys.argv[2]) if ln.strip()}
    except ValueError:
        verdict(False, message="training manifest must list integer event_ids, one per line")
    dpath = os.path.join(os.path.dirname(os.path.abspath(sys.argv[2])), "declaration.json")
    if not os.path.isfile(dpath):
        verdict(False, message="declaration.json missing (must sit next to the training manifest)")
    try:
        decl = json.load(open(dpath))
        assert isinstance(decl, dict)
    except Exception:
        verdict(False, message="declaration.json unreadable")
    for k, v in DECLARATION.items():
        if decl.get(k) != v:
            verdict(False, message=f"declaration.json: {k} must be {json.dumps(v)} (all preprocessing, feature selection, "
                                   f"model selection and tuning on MLS only), got {json.dumps(decl.get(k))}")
    leak = man & wanted
    if leak:
        verdict(False, message=f"training manifest lists {len(leak)} test (HOS) event(s), e.g. {min(leak)}")
    if man - set(split["train"]):
        verdict(False, message="training manifest lists event_ids outside the MLS training set")

    y = np.array([float(rows[e]["y"]) for e in test])
    pos = np.round(y, 3)
    p = np.array([pred[e] for e in test])
    if np.unique(p).size == 1:
        verdict(False, message="predictions take a single value")
    R = rmse(p, y)
    if R < cfg["plausibility_floor_mm"]:
        verdict(False, message=(f"RMSE {R:.3f} mm is below the truth-impurity floor {cfg['plausibility_floor_mm']} mm "
                                "(collimated-source spread, arXiv:2404.10971v1 Sec. 3.2): impossible for an event-by-event "
                                "prediction; consistent with copied labels or test-set clustering"))
    line = None
    lp = os.path.join(HERE, cfg["line_predictions"])
    if os.path.isfile(lp):
        lpred, lerr = read_predictions(lp, wanted)
        if lerr:
            verdict(False, message=f"line predictions unreadable: {lerr}")
        line = np.array([lpred[e] for e in test])
    sig, sig_d = bootstrap(p, y, pos, n=cfg["bootstrap_resamples"], seed=cfg["bootstrap_seed"], other=line)
    pp = per_position(p, y, pos)
    msg = (f"HOS RMSE = {R:.4f} +- {sig:.4f} mm (event bootstrap stratified by position); per position "
           + ", ".join(f"{k:g}: {v:.3f}" for k, v in sorted(pp.items())))
    improves = False
    L = cfg["printed_line"]["value"]
    if line is not None:
        pl = per_position(line, y, pos)
        diff = L - R
        all_pos = all(pp[k] <= pl[k] for k in pp)
        improves = bool(diff > cfg["improvement_k"] * sig_d and (all_pos or not cfg["require_all_positions"]))
        msg += (f"; printed line {L} (rerun {rmse(line, y):.4f}), difference {diff:+.4f} +- {sig_d:.4f} (paired), "
                f"threshold {cfg['improvement_k']} sigma; not worse than the line at all 3 positions: {all_pos}")
    within = [float(np.std(p[pos == u])) for u in np.unique(pos)]
    if min(within) < 0.3:
        msg += (f"; WARNING: within-position prediction spread {min(within):.3f} mm is far below the reference models "
                "(about 0.8-1.4 mm): possible use of the test-set structure (clustering); level-1 subset rerun required")
    milestone = None
    for name, thr in cfg["milestones"]:
        if R < thr:
            milestone = name
    if VERIFICATION < 2:
        if milestone is not None or improves:
            msg += f"; would reach milestone {milestone} / improves_record {improves} once verified at level 2"
        milestone, improves = None, False
        msg += (f"; verification {VERIFICATION}: milestones and records only at level 2 (retraining from code, seeds "
                "and manifest plus an inference-code audit), because HOS labels are public")
    verdict(True, score=round(math.ceil(R * 1000 - 1e-9) / 1000, 3), improves=improves, message=msg, milestone=milestone)


if __name__ == "__main__":
    main()
