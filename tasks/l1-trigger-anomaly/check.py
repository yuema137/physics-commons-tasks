"""Scorer for the l1-trigger-anomaly task. Run with `python -I check.py <submission_dir> [--bootstrap N]`.

A submission is a directory with
  model.onnx        the anomaly score: input "x" float32[N, 57] (raw (pT, eta, phi) of the 19 object slots, in
                    the reader's order), one output float32[N] or [N, 1], higher = more anomalous
  submission.json   {"name", "training_manifest": {"training_sets": [...], "model_selection_sets": [...]},
                     "seeds": [...], ...}; optional training_keys.txt (one event key per line)

The checker, not the submitter, runs the model on the test events, so test labels never pass through the
submitter's hands at scoring time. Whitelisted ONNX ops only, no control flow or custom domains. Track "open"
(primary, default) caps stored numbers at 50M as a resource limit; track "budget10k" (secondary, --track budget10k)
at 10,000. The score is the four per-signal TPRs at FPR = 1e-5 (percent), each compared with its own printed
scoring line and with untrained scores; a record is a gain > 2 sigma over both on at least one signal other than
h+ -> tau nu and no loss > 2 sigma against the line on any, granted only at verification level 2. The last line of output is the Commons JSON verdict.
"""
import argparse
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "reference"))
sys.path.insert(0, HERE)

SIGNALS = ["Ato4l", "leptoquark", "hToTauTau", "hChToTauNu"]
FPR = 1e-5
# Tracks (task.md sections 4, 10). "open" is the primary task: no size budget beyond a resource cap.
# "budget10k" is the optional secondary track: <= 10,000 stored numbers.
# Scoring lines: best printed (table) TPR at FPR = 1e-5, in percent, per signal, as of 2026-12-18, among papers whose
# background sample is version 2 of the record (the version scored here); see task.md section 10.
#   A->4l, LQ, h+: arXiv:2611.30896 Table 4 (symbolic student, nominal training); h0: arXiv:2608.19912 Table 1.
# Both models fit in 10,000 stored numbers, so the two tracks share the lines.
LINES_V2 = {"Ato4l": 5.691, "leptoquark": 0.073, "hToTauTau": 0.10, "hChToTauNu": 0.063}
# Printed spread over training seeds (RMS about the nominal value). None is printed for h0 (0 = not known).
LINE_SIGMA = {"Ato4l": 1.431, "leptoquark": 0.012, "hToTauTau": 0.0, "hChToTauNu": 0.006}
# Best of 153 untrained formulas on this split, (TPR, bootstrap sigma); reference/untrained_scores.py. Several beat the
# printed lines, so a gain must also exceed these.
UNTRAINED = {"Ato4l": (4.1005, 0.5957), "leptoquark": (0.0784, 0.0118), "hToTauTau": (0.1973, 0.0163),
             "hChToTauNu": (0.4001, 0.0602)}
TRACKS = {
    "open": {"max_numbers": 50_000_000,
             "lines": LINES_V2},
    "budget10k": {"max_numbers": 10_000,
                  "lines": LINES_V2},
}
SIGMA_K = 2.0  # significance multiple for gains and losses
# h+ -> tau nu cannot carry a record on its own: on our split the untrained scalar pT sum (0.124 +- 0.017 %) already
# exceeds the printed h+ line, so a gain there alone is not evidence of a better anomaly detector.
NOT_ALONE = {"hChToTauNu"}
ALLOWED_OPS = {
    "Gemm", "MatMul", "Add", "Sub", "Mul", "Div", "Relu", "LeakyRelu", "Sigmoid", "Tanh", "Elu", "Selu",
    "Softplus", "Abs", "Neg", "Exp", "Log", "Sqrt", "Pow", "Reciprocal", "Clip", "Min", "Max", "Sum", "Mean",
    "ReduceSum", "ReduceMean", "ReduceMax", "ReduceMin", "ReduceSumSquare", "ReduceL2", "Reshape", "Flatten",
    "Squeeze", "Unsqueeze", "Concat", "Slice", "Gather", "Transpose", "Identity", "Constant", "Cast",
    "BatchNormalization", "Cos", "Sin", "Where", "Greater", "Less", "Equal", "Not", "And", "Or", "Floor",
    "Round", "Sign", "Shape", "Expand", "Split", "Erf", "HardSigmoid", "Softmax", "LogSoftmax", "Conv",
    "QuantizeLinear", "DequantizeLinear",
}
FORBIDDEN_SETS = {"test_background"} | {"test_" + s for s in SIGNALS}


VERIFICATION = 0  # set from --verification; only the evaluator passes 2, after retraining (task.md section 12)


def verdict(valid, score=None, milestone=None, improves=False, message=""):
    print(json.dumps({"valid": bool(valid), "level": None, "verification": VERIFICATION, "milestone": milestone,
                      "score": score, "improves_record": bool(improves), "message": message}))
    sys.exit(0)


def load_cache():
    c = os.path.join(HERE, "cache")
    if not os.path.exists(os.path.join(c, "test_background.npy")):
        verdict(False, message="data cache missing: run `python -I prepare_cache.py` first")
    test = {"background": np.load(os.path.join(c, "test_background.npy"), mmap_mode="r")}
    for s in SIGNALS:
        test[s] = np.load(os.path.join(c, f"test_{s}.npy"), mmap_mode="r")
    return test


def inspect_model(path):
    import onnx
    try:
        m = onnx.load(path)
        onnx.checker.check_model(m)
    except Exception as e:  # noqa: BLE001
        return None, f"model.onnx unreadable or invalid: {type(e).__name__}: {str(e)[:200]}"
    if len(m.graph.input) - len({i.name for i in m.graph.initializer} & {i.name for i in m.graph.input}) != 1:
        return None, "model must have exactly one data input"
    if len(m.graph.output) != 1:
        return None, "model must have exactly one output"
    for f in m.functions:
        return None, "model-local functions are not allowed"
    n = 0
    for init in m.graph.initializer:
        n += int(np.prod(init.dims)) if len(init.dims) else 1
    for node in m.graph.node:
        if node.domain not in ("", "ai.onnx"):
            return None, f"custom op domain not allowed: {node.domain}"
        if node.op_type not in ALLOWED_OPS:
            return None, f"op not allowed: {node.op_type}"
        if node.op_type == "Constant":
            for a in node.attribute:
                if a.t is not None and len(a.t.dims):
                    n += int(np.prod(a.t.dims))
                elif a.t is not None:
                    n += 1
    return {"params": n, "model": m}, None


def run_model(path, arrays, batch=262_144):
    import onnxruntime as ort
    so = ort.SessionOptions()
    so.intra_op_num_threads = 4
    sess = ort.InferenceSession(path, so, providers=["CPUExecutionProvider"])
    name = sess.get_inputs()[0].name
    out = {}
    for k, x in arrays.items():
        parts = []
        for i in range(0, len(x), batch):
            xb = np.ascontiguousarray(x[i:i + batch], dtype=np.float32)
            y = sess.run(None, {name: xb})[0]
            y = np.asarray(y, dtype=np.float64)
            if y.ndim == 2 and y.shape[1] == 1:
                y = y[:, 0]
            if y.shape != (len(xb),):
                raise ValueError(f"output shape {y.shape} does not match {len(xb)} events")
            parts.append(y)
        out[k] = np.concatenate(parts)
    return out


def tpr_at_fpr(bkg_sorted_desc, sig_sorted_asc, fpr=FPR):
    """Threshold = (k+1)-th largest background score, k = floor(fpr * N_b); signal passes if score > threshold."""
    k = int(math.floor(fpr * len(bkg_sorted_desc)))
    thr = bkg_sorted_desc[k]
    n_pass = len(sig_sorted_asc) - np.searchsorted(sig_sorted_asc, thr, side="right")
    return n_pass / len(sig_sorted_asc), thr, k


def auc(bkg, sig):
    from scipy.stats import rankdata
    r = rankdata(np.concatenate([sig, bkg]))
    ns, nb = len(sig), len(bkg)
    return (r[:ns].sum() - ns * (ns + 1) / 2) / (ns * nb)


def evaluate(scores, n_boot=300, seed=12345, with_auc=True):
    b_desc = np.sort(scores["background"])[::-1]
    sig_asc = {s: np.sort(scores[s]) for s in SIGNALS}
    res = {"per_signal": {}, "n_test_background": len(b_desc)}
    tprs = []
    for s in SIGNALS:
        t, thr, k = tpr_at_fpr(b_desc, sig_asc[s])
        t4, _, _ = tpr_at_fpr(b_desc, sig_asc[s], 1e-4)
        d = {"tpr_at_1e-5_percent": 100 * t, "tpr_at_1e-4_percent": 100 * t4, "n_signal": len(sig_asc[s])}
        if with_auc:
            d["auc"] = auc(scores["background"], scores[s])
        res["per_signal"][s] = d
        tprs.append(t)
    res["threshold"] = float(b_desc[k])
    res["k_background_above"] = k
    res["gm_tpr_percent"] = 100 * float(np.exp(np.mean(np.log(np.maximum(tprs, 1e-12)))))
    # Poisson bootstrap over background events (only the top of the ranking matters for the threshold)
    # and binomial resampling of each signal's pass count.
    rng = np.random.default_rng(seed)
    top = b_desc[:20_000]
    gms, per = [], {s: [] for s in SIGNALS}
    for _ in range(n_boot):
        n_b = rng.poisson(len(b_desc))
        kb = int(math.floor(FPR * n_b))
        c = np.cumsum(rng.poisson(1.0, len(top)))
        j = int(np.searchsorted(c, kb, side="right"))
        thr = top[min(j, len(top) - 1)]
        ts = []
        for s in SIGNALS:
            n = len(sig_asc[s])
            p = (n - np.searchsorted(sig_asc[s], thr, side="right")) / n
            t = rng.binomial(n, p) / n
            per[s].append(t)
            ts.append(t)
        gms.append(100 * float(np.exp(np.mean(np.log(np.maximum(ts, 1e-12))))))
    res["gm_tpr_sigma_percent"] = float(np.std(gms))
    for s in SIGNALS:
        res["per_signal"][s]["tpr_at_1e-5_sigma_percent"] = 100 * float(np.std(per[s]))
    return res


def record_decision(tpr, sig, lines):
    """Record rule (task.md section 9): significant gain on a signal other than h+ alone, no significant loss.

    A gain must exceed the printed line and the best untrained score, each by 2 sigma (submission and reference errors
    combined). The loss test uses the submission's error only, which is the stricter choice.
    """
    gain = [q for q in SIGNALS
            if tpr[q] - lines[q] > SIGMA_K * math.hypot(sig[q], LINE_SIGMA[q])
            and tpr[q] - UNTRAINED[q][0] > SIGMA_K * math.hypot(sig[q], UNTRAINED[q][1])]
    loss = [q for q in SIGNALS if lines[q] - tpr[q] > SIGMA_K * sig[q]]
    # the at-line milestone also asks for the untrained level; h+ alone does not count here either
    at_line = [q for q in SIGNALS if tpr[q] >= max(lines[q], UNTRAINED[q][0])]
    if not set(at_line) - NOT_ALONE:
        at_line = []
    improves = bool(set(gain) - NOT_ALONE) and not loss
    return gain, loss, at_line, improves


def check_manifest(sub_dir, meta):
    man = meta.get("training_manifest")
    if not isinstance(man, dict):
        return "submission.json has no training_manifest"
    for field in ("training_sets", "model_selection_sets"):
        sets = man.get(field)
        if not isinstance(sets, list) or not sets:
            return f"training_manifest.{field} must be a non-empty list"
        bad = [s for s in sets if s != "train_background"]
        if bad:
            return f"training_manifest.{field} lists sets other than train_background: {bad}"
    kf = os.path.join(sub_dir, "training_keys.txt")
    if os.path.exists(kf):
        from make_split import in_test
        keys = [line.strip() for line in open(kf) if line.strip()]
        if not keys:
            return "training_keys.txt is empty"
        t = in_test(keys)
        if t.any():
            return f"training_keys.txt contains {int(t.sum())} test-background unit(s), e.g. {keys[int(np.argmax(t))]}"
        import reader
        sig_keys = set()
        for s in SIGNALS:
            sig_keys |= set(reader.event_keys(np.load(os.path.join(HERE, "cache", f"test_{s}.npy"))).tolist())
        hit = [k for k in keys if k in sig_keys]
        if hit:
            return f"training_keys.txt contains {len(hit)} signal event(s), e.g. {hit[0]}"
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("submission")
    ap.add_argument("--bootstrap", type=int, default=300)
    ap.add_argument("--no-auc", action="store_true")
    ap.add_argument("--track", choices=sorted(TRACKS), default="open")
    ap.add_argument("--verification", type=int, choices=[0, 1, 2], default=0,
                    help="0 = local check (default); 1 = evaluator reran inference; 2 = evaluator retrained the model "
                         "from code, seeds and manifest on train_background only and audited the inference code")
    a = ap.parse_args()
    global VERIFICATION
    VERIFICATION = a.verification
    sub = a.submission
    mpath = os.path.join(sub, "model.onnx")
    jpath = os.path.join(sub, "submission.json")
    if not os.path.isfile(mpath):
        verdict(False, message="model.onnx missing")
    if not os.path.isfile(jpath):
        verdict(False, message="submission.json missing")
    try:
        meta = json.load(open(jpath))
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"submission.json unreadable: {e}")
    err = check_manifest(sub, meta)
    if err:
        verdict(False, message="training manifest refused: " + err)
    info, err = inspect_model(mpath)
    if err:
        verdict(False, message=err)
    track = TRACKS[a.track]
    if info["params"] > track["max_numbers"]:
        verdict(False, message=f"model stores {info['params']} numbers, limit of track {a.track} is "
                               f"{track['max_numbers']}")
    test = load_cache()
    try:
        scores = run_model(mpath, test)
    except Exception as e:  # noqa: BLE001
        verdict(False, message=f"model failed to run: {type(e).__name__}: {str(e)[:200]}")
    for k, v in scores.items():
        if not np.all(np.isfinite(v)):
            verdict(False, message=f"non-finite scores on {k}")
    allv = np.concatenate(list(scores.values()))
    if np.all(allv == allv[0]):
        verdict(False, message="constant scores")
    res = evaluate(scores, n_boot=a.bootstrap, with_auc=not a.no_auc)
    res["params"] = info["params"]
    print(json.dumps(res, indent=1))
    lines = track["lines"]
    tpr = {q: res["per_signal"][q]["tpr_at_1e-5_percent"] for q in SIGNALS}
    sig = {q: res["per_signal"][q]["tpr_at_1e-5_sigma_percent"] for q in SIGNALS}
    # conservative rounding: floor to 3 decimals (percent)
    score = {q: math.floor(tpr[q] * 1000) / 1000 for q in SIGNALS}
    gain, loss, at_line, improves = record_decision(tpr, sig, lines)
    simple = None
    ref = os.path.join(HERE, "reference", "results.json")
    if os.path.exists(ref):
        simple = json.load(open(ref)).get("simple_reference_tpr_percent")
    milestone = None
    if improves:
        milestone = "record"
    elif at_line:
        milestone = f"at_or_above_line_on_{len(at_line)}_signal(s)"
    elif simple and all(tpr[q] > simple[q] for q in SIGNALS):
        milestone = "above_simple_reference_on_all_signals"
    # Test labels are public and test events are identifiable by content, so a model trained on signal events
    # cannot be told apart from an honest one by its outputs. Milestones and records are therefore granted only at
    # verification level 2 (retraining in the evaluator with only train_background mounted, plus a code audit).
    gated = ""
    if VERIFICATION < 2:
        if milestone or improves:
            gated = (f" [would be milestone={milestone}, improves_record={improves} if reproduced at verification "
                     f"level 2; withheld at level {VERIFICATION}]")
        milestone, improves = None, False
    per = "; ".join(f"{q} {tpr[q]:.3f} +- {sig[q]:.3f} (line {lines[q]})" for q in SIGNALS)
    msg = (f"track {a.track}; TPR@FPR=1e-5 in %: {per}; significant gains {gain or 'none'}, losses {loss or 'none'}; "
           f"secondary GM {res['gm_tpr_percent']:.3f} +- {res['gm_tpr_sigma_percent']:.3f} %; "
           f"stored numbers {info['params']}{gated}")
    verdict(True, score=score, milestone=milestone, improves=improves, message=msg)


if __name__ == "__main__":
    main()
