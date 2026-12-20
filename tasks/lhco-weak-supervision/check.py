"""Scorer for the lhco-weak-supervision task.

Usage: python -I check.py <submission_dir> [--split split.json] [--verification {0,1,2}]

--verification is set only by the Commons evaluator, when it scores predictions produced by its own level 1
inference rerun or level 2 private-injection retraining (task.md section 12). The test labels are public, so
milestones and improves_record are only given at verification level 2. At levels 0 and 1, the message states the
milestone the result would reach once reproduced.

<submission_dir> contains
  predictions.csv        event_id, score_d0, score_d1, score_d2, score_d3, score_d4, score_null
                         one row per test event of split.json (event ids "rnd:<row>" and "extra:<row>");
                         score_dK from the model trained on public draw K (N_sig = 500, CATHODE counting), score_null from the
                         model trained on the zero-injection sample; higher = more signal-like.
  training_manifest.json see task.md section 11.

The last line of output is the Commons JSON verdict.
"""
import csv, json, math, os, sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import metric  # noqa: E402

NSIG = 500
DRAWS = [0, 1, 2, 3, 4]
COLS = [f"score_d{k}" for k in DRAWS] + ["score_null"]
SCORING_LINE = 16.0        # task.md section 10 (v1.1): 0.7 above the upper edge of the published label-free band at
                           # N_sig = 500 (Hein et al. arXiv:2511.14832 Fig. 4, CATHODE-HGB ARGOS 14.69, band to 15.29)
PUBLISHED_EDGE = 15.29     # upper edge of that 16-84 % band (vector figure data, reference/figread/)
IDEALIZED = 13.09          # internal idealized AD on this split, settings of arXiv:2309.13111
BEST_INTERNAL = 7.03       # best internal label-free reference (CATHODE reimplementation); see task.md section 10
SIMPLE_REF = 2.39          # CWoLa hunting reference on this split
NULL_MAX = 3.0             # zero-injection control: max SIC above this is refused
CEILING = 20.0             # above every supervised value for these features: refused as label leakage
K_THRESHOLD = 2.0
ALLOWED_INPUTS = {f"train_nsig{NSIG}_draw{k}.npz" for k in DRAWS} | {"train_nsig0_draw0.npz"}
FORBIDDEN_TOKENS = ["events_anomalydetection", "extra", "split.json", "test_features", "label",
                    "z_xy", "parametric", "11188685", "22685072", "8370758", "18983506", "15384"]
N_BOOT = 100
MJJ_RHO_WARN = 0.10        # warning (not refusal): |Spearman rho(score, mjj)| on test background above this
TEST_FEATURES = os.path.join(HERE, "samples", "test_features.npz")  # built by make_samples.py test


def spearman(a, b):
    ra = np.argsort(np.argsort(a, kind="mergesort"), kind="mergesort").astype(float)
    rb = np.argsort(np.argsort(b, kind="mergesort"), kind="mergesort").astype(float)
    ra -= ra.mean(); rb -= rb.mean()
    return float((ra * rb).sum() / math.sqrt((ra ** 2).sum() * (rb ** 2).sum()))


def mjj_warning(S, label, test_ids):
    """Warns when a score is correlated with mjj in the test background (sculpting risk; mjj is a forbidden
    score input). Needs samples/test_features.npz; skipped with a note otherwise."""
    if not os.path.exists(TEST_FEATURES):
        return "mjj-correlation check skipped (samples/test_features.npz not built)"
    te = np.load(TEST_FEATURES)
    pos = {e: i for i, e in enumerate(te["event_id"].tolist())}
    order = np.array([pos[e] for e in test_ids])
    mjj = te["X"][order, 0].astype(float)
    bkg = label == 0
    rhos = [spearman(S[bkg, j], mjj[bkg]) for j in range(S.shape[1])]
    worst = max(rhos, key=abs)
    if abs(worst) > MJJ_RHO_WARN:
        return f"WARNING: score correlated with mjj in test background (Spearman rho up to {worst:+.3f} > {MJJ_RHO_WARN})"
    return f"mjj correlation in test background ok (max |rho| {abs(worst):.3f})"


VERIFICATION = 0


def verdict(valid, score=None, milestone=None, improves=False, message=""):
    print(json.dumps({"valid": bool(valid), "level": None, "verification": VERIFICATION, "milestone": milestone,
                      "score": score, "improves_record": bool(improves), "message": message}))
    sys.exit(0)


def floor2(x):
    return math.floor(x * 100) / 100.0


def main():
    args = sys.argv[1:]
    if not args:
        verdict(False, message="usage: check.py <submission_dir>")
    sub = args[0]
    global VERIFICATION
    if "--verification" in args:
        try:
            VERIFICATION = int(args[args.index("--verification") + 1])
            assert VERIFICATION in (0, 1, 2)
        except Exception:  # noqa: BLE001
            verdict(False, message="--verification must be 0, 1 or 2")
    split_path = os.path.join(HERE, "split.json")
    if "--split" in args:
        split_path = args[args.index("--split") + 1]
    split = json.load(open(split_path))
    test_ids = [f"rnd:{i}" for i in split["test_signal"]] + [f"extra:{i}" for i in split["test_background"]]
    index = {e: i for i, e in enumerate(test_ids)}
    label = np.r_[np.ones(len(split["test_signal"])), np.zeros(len(split["test_background"]))].astype(int)

    # ---- training manifest
    mpath = os.path.join(sub, "training_manifest.json")
    try:
        man = json.load(open(mpath))
    except Exception as exc:  # noqa: BLE001
        verdict(False, message=f"training_manifest.json missing or unreadable: {exc}")
    if man.get("uses_truth_labels") is not False:
        verdict(False, message="training manifest must declare uses_truth_labels: false")
    inputs = man.get("training_inputs")
    if not isinstance(inputs, list) or not inputs:
        verdict(False, message="training manifest must list training_inputs")
    for f in inputs + list(man.get("external_data", [])):
        base = os.path.basename(str(f))
        if base not in ALLOWED_INPUTS or any(t in base.lower() for t in FORBIDDEN_TOKENS):
            verdict(False, message=f"training manifest lists a forbidden input: {f}")
    if man.get("nsig") != NSIG:
        verdict(False, message=f"training manifest nsig must be {NSIG}")
    test_units = set(test_ids)
    for u in man.get("training_units", []):
        if str(u) in test_units:
            verdict(False, message=f"training manifest lists a test unit: {u}")

    # ---- predictions
    ppath = os.path.join(sub, "predictions.csv")
    try:
        with open(ppath, newline="") as fh:
            rd = csv.reader(fh)
            header = next(rd)
            rows = list(rd)
    except Exception as exc:  # noqa: BLE001
        verdict(False, message=f"predictions.csv missing or unreadable: {exc}")
    if header != ["event_id"] + COLS:
        verdict(False, message=f"bad header {header}; expected {['event_id'] + COLS}")
    S = np.full((len(test_ids), len(COLS)), np.nan)
    seen = np.zeros(len(test_ids), bool)
    for n, r in enumerate(rows):
        if len(r) != len(COLS) + 1:
            verdict(False, message=f"row {n + 2}: expected {len(COLS) + 1} fields")
        i = index.get(r[0])
        if i is None:
            verdict(False, message=f"row {n + 2}: event_id {r[0]!r} is not a test event")
        if seen[i]:
            verdict(False, message=f"duplicated event_id {r[0]}")
        seen[i] = True
        try:
            S[i] = [float(v) for v in r[1:]]
        except ValueError:
            verdict(False, message=f"row {n + 2}: non-numeric score")
    if not seen.all():
        verdict(False, message=f"{int((~seen).sum())} test events missing, e.g. {test_ids[int(np.argmin(seen))]}")
    if not np.isfinite(S).all():
        verdict(False, message="NaN or infinite score")
    for j, c in enumerate(COLS):
        if np.unique(S[:, j]).size < 2:
            verdict(False, message=f"column {c} is constant")

    # ---- metric
    sics = np.array([metric.max_sic(S[:, j], label) for j in range(len(DRAWS))])
    null_sic = metric.max_sic(S[:, -1], label)
    if null_sic > NULL_MAX:
        verdict(False, message=f"zero-injection control fails: max SIC {null_sic:.2f} > {NULL_MAX} without "
                               "injected signal (signal prior, pretrained supervised model or label leakage)")
    if sics.max() > CEILING:
        verdict(False, message=f"max SIC {sics.max():.2f} exceeds the supervised ceiling {CEILING}: label leakage")
    mean = float(sics.mean())
    se_draw = float(sics.std(ddof=1) / math.sqrt(len(sics)))
    rng = np.random.default_rng(12345)
    isig = np.flatnonzero(label == 1); ibkg = np.flatnonzero(label == 0)
    boots = []
    for _ in range(N_BOOT):
        b = np.r_[rng.choice(isig, isig.size), rng.choice(ibkg, ibkg.size)]
        boots.append(np.mean([metric.max_sic(S[b, j], label[b]) for j in range(len(DRAWS))]))
    se_boot = float(np.std(boots, ddof=1))
    se = math.sqrt(se_draw ** 2 + se_boot ** 2)
    improves = mean - K_THRESHOLD * se > SCORING_LINE
    if improves:
        milestone = "record"
    elif mean - K_THRESHOLD * se > PUBLISHED_EDGE:
        milestone = "above-published-label-free"
    elif mean - K_THRESHOLD * se > IDEALIZED:
        milestone = "beyond-internal-idealized"
    elif mean - K_THRESHOLD * se > BEST_INTERNAL:
        milestone = "above-internal-references"
    elif mean - K_THRESHOLD * se > SIMPLE_REF:
        milestone = "above-simple-reference"
    else:
        milestone = None
    rej = [metric.rejection_at(S[:, j], label, 0.2) for j in range(len(DRAWS))]
    msg = (f"mean max SIC over {len(DRAWS)} draws (N_sig={NSIG}) = {mean:.3f} +- {se:.3f} "
           f"(draws {', '.join(f'{x:.2f}' for x in sics)}; se_draw {se_draw:.3f}, se_test {se_boot:.3f}); "
           f"null control {null_sic:.2f}; info: median 1/epsB at epsS=0.2 = {np.median(rej):.0f}; "
           f"scoring line {SCORING_LINE}; self-reported (test labels are public); "
           f"{mjj_warning(S, label, test_ids)}")
    if VERIFICATION < 2:
        msg += (f"; verification level {VERIFICATION}: no milestone or record is awarded below level 2 "
                f"(would be: milestone={milestone}, improves_record={improves})")
        milestone, improves = None, False
    print(msg)
    verdict(True, score=floor2(mean), milestone=milestone, improves=improves, message=msg)


if __name__ == "__main__":
    main()
