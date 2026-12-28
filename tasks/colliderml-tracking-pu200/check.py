"""Score a submission. The rules are in SCORING.md; the last output line is the JSON verdict.

  python check.py SUBMISSION --inputs INPUTS --data DATA [--out metrics.json] [--jobs 3] [--record record.json]

INPUTS is the directory made by make_inputs.py (split "test"; with split "sample" or "validation" the run is only a
pipeline test and gives no score). DATA holds the downloaded files. Exit code 0: valid, 1: refused, 2: the checker
could not run (for example a wrong path); this says nothing about the submission.
"""
import argparse
import json
import multiprocessing
import os
import sys

import numpy as np

import data_io as io_
import scoring as S
import split_check
from scoring import Refusal

NAMED_CARD = "NVIDIA H100 NVL"
DOCUMENTS = ("submission.json", "statement.json", "compute.json", "training_manifest.json")
DEV_NOTE = "paper's 128 selection events removed"


class CannotRun(Exception):
    """A problem of the call or of the local data, not of the submission."""


# --- the submission's small files ----------------------------------------------------------------------------------
def read_texts(sub):
    """{file name: its text, or None if the file is missing}"""
    out = {}
    for name in (*DOCUMENTS, "timing.json"):
        path = os.path.join(sub, name)
        try:
            with open(path, encoding="utf-8") as f:
                out[name] = f.read() if os.path.isfile(path) else None
        except (FileNotFoundError, NotADirectoryError):
            out[name] = None
        except (OSError, UnicodeDecodeError) as e:
            raise Refusal(f"{name} is malformed: {e}")
    return out


def _no_constant(x):
    raise ValueError(f"{x} is not JSON")


def _unique_keys(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("a key occurs twice in one object")
    return dict(pairs)


def load_json(texts, name, what):
    """Strict JSON. An integer is written with digits only: 3.0 and 1e3 become floats, and the type checks refuse them."""
    if texts.get(name) is None:
        raise Refusal(f"{name} is missing ({what})")
    try:
        obj = json.loads(texts[name], parse_constant=_no_constant, object_pairs_hook=_unique_keys)
    except (ValueError, RecursionError) as e:
        raise Refusal(f"{name} is malformed: {e}")
    if not isinstance(obj, dict):
        raise Refusal(f"{name} is malformed: not a JSON object")
    return obj


def example_text(text):
    """True if a text of example/templates is anywhere in the file, also inside a longer text."""
    return "EXAMPLE TEXT" in text or "EXAMPLE NAME" in text


def is_count(x):
    return type(x) is int and x >= 0


def is_number(x):
    return type(x) in (int, float) and 0 <= x <= sys.float_info.max


def check_documents(texts, split, forbidden, scored):
    """Rules 8 to 15 of SCORING.md section 2, except equal runs. Returns submission, compute report and timing (or None)."""
    s = load_json(texts, "submission.json", "description of the submission")
    if s.get("track") not in ("accuracy", "speed"):
        raise Refusal("submission.json: track must be accuracy or speed")
    if type(s.get("trained")) is not bool:
        raise Refusal("submission.json: trained must be true or false")
    if not isinstance(s.get("public_weights"), list):
        raise Refusal("submission.json: public_weights must be a list (empty if none)")
    if type(s.get("public_module_map")) is not bool:
        raise Refusal("submission.json: public_module_map must be true or false")
    runs = s.get("runs")
    if not isinstance(runs, list) or not runs or not all(
            isinstance(r, dict) and isinstance(r.get("predictions"), str) for r in runs):
        raise Refusal("submission.json: runs must be a list of {seed, predictions}")
    if s["trained"]:
        if len(runs) < 3:
            raise Refusal("fewer than 3 runs for a method that was trained or fine-tuned for the submission")
        seeds = [r.get("seed") for r in runs]
        if not all(type(x) is int for x in seeds) or len(set(seeds)) != len(seeds):
            raise Refusal("submission.json: every run needs its own integer seed")
    if not is_count(s.get("test_evaluations")):
        raise Refusal("submission.json: the number of test evaluations is missing")
    st = load_json(texts, "statement.json", "signed statement")
    for k in ("what_was_tried", "artefact_checks", "signed_by", "date"):
        if not isinstance(st.get(k), str) or not st[k].strip():
            raise Refusal(f"statement.json: {k} is missing")
    if st.get("no_forbidden_shortcut_was_used") is not True:
        raise Refusal("statement.json: no_forbidden_shortcut_was_used is not true")
    c = load_json(texts, "compute.json", "compute report")
    for k in ("models_trained", "models_used"):
        if not is_count(c.get(k)):
            raise Refusal(f"compute.json: {k} is missing")
    for k in ("gpu_hours_final", "gpu_hours_development"):
        if not is_number(c.get(k)):
            raise Refusal(f"compute.json: {k} is missing")
    if not isinstance(c.get("hardware"), str) or not c["hardware"].strip():
        raise Refusal("compute.json: hardware is missing")
    man = load_json(texts, "training_manifest.json", "training manifest")
    split_check.check_manifest(man, split, forbidden)
    if s["trained"] and not any(x["events"] for x in man["samples"]):
        raise Refusal("training manifest: the method was trained, but no event is listed")
    for name in DOCUMENTS:
        if example_text(texts[name]):
            if scored:
                raise Refusal(f"{name} still holds the example text of the template")
            print(f"note: {name} still holds the example text; a scored submission would be refused")
    return s, c, check_timing(texts, s, not scored)


def check_timing(texts, s, sample_mode):
    if s["track"] != "speed":
        return None
    t = load_json(texts, "timing.json", "timing of the Speed track")
    p = t.get("pass_ns")
    if not isinstance(p, list) or len(p) != 10 or not all(type(x) is int and x > 0 for x in p):
        raise Refusal("timing.json: pass_ns must hold 10 positive integers")
    if not is_count(t.get("events")) or t["events"] < 1 or (t["events"] != 1000 and not sample_mode):
        raise Refusal("timing.json: events must be 1000")
    if type(t.get("run")) is not int or not 0 <= t["run"] < len(s["runs"]):
        raise Refusal("timing.json: run must be the index of the timed run")
    for k in ("card", "predictions"):
        if not isinstance(t.get(k), str):
            raise Refusal(f"timing.json: {k} is missing")
    return t


def check_equal_runs(s, pairs):
    """Rule 10 for runs with the same scored tracks, given as pairs of run numbers. Returns the sentence for the verdict."""
    if not pairs:
        return ""
    names = ", ".join(f"{j} and {k}" for j, k in pairs)
    why = s.get("equal_runs_explained")
    if not s["trained"]:
        return f"; EQUAL RUNS: {names} have the same scored tracks (method not trained)"
    if not isinstance(why, str) or not why.strip():
        raise Refusal(f"runs {names} of a trained method have the same scored tracks in every event, and submission.json "
                      "has no text equal_runs_explained")
    return f"; EQUAL RUNS: {names} have the same scored tracks (see equal_runs_explained)"


# --- scoring, file by file -------------------------------------------------------------------------------------------
def score_file(job):
    """All events of one data file, for every prediction file. Returns ([label], counts, sums) or a refusal."""
    data, shard, entries, seed, paths, subsets = job
    try:
        preds = [io_.PredictionFile(p) for p in paths]
        want = {x["event_id"]: x for x in entries}
        hits = io_.iter_events(io_.local_file(data, "tracker_hits", shard), ["particle_id"], want)
        parts = io_.iter_events(io_.local_file(data, "particles", shard), io_.PARTICLE_COLUMNS, want)
        out = []
        for (e, h), (e2, p) in zip(hits, parts):
            assert e == e2, "tables are not in the same event order"
            pid = io_.to_np(h["particle_id"])
            if len(pid) != want[e]["n_hits"]:
                raise RuntimeError(f"event {e}: data and inputs have different numbers of hits")
            try:
                truth = S.load_truth_arrays(pid[io_.hit_order(seed, e, len(pid))],
                                            *(io_.to_np(p[c]) for c in io_.PARTICLE_COLUMNS))
            except S.BrokenEvent as why:
                raise RuntimeError(f"event {e}: {why}")
            row = []
            for f, only in zip(preds, subsets):
                label = want[e]["label"]
                if only is not None and label not in only:
                    row.append(None)
                    continue
                try:
                    row.append(S.score_event(truth, *f.get(label), with_key=True))
                except Refusal as why:
                    raise Refusal(f"{os.path.basename(f.path)}, event {label}: {why}")
            out.append((want[e]["label"], row))
        if len(out) != len(want):
            raise RuntimeError(f"file {shard}: only {len(out)} of {len(want)} events found")
        return out
    except Refusal as why:
        return str(why)


def score_all(data, emap, paths, subsets, jobs):
    labels = {x["label"] for x in emap["events"]}
    for p, only in zip(paths, subsets):
        io_.PredictionFile(p).check_events(labels if only is None else only)
    by = {}
    for x in emap["events"]:
        by.setdefault(x["event_id"] // io_.PER_FILE, []).append(x)
    tasks = [(data, s, v, emap["seed"], paths, subsets) for s, v in sorted(by.items())]
    rows = {}
    if jobs > 1 and len(tasks) > 1:
        with multiprocessing.get_context("spawn").Pool(jobs) as pool:
            results = pool.imap(score_file, tasks)
            for r in results:
                if isinstance(r, str):
                    raise Refusal(r)
                rows.update(r)
    else:
        for t in tasks:
            r = score_file(t)
            if isinstance(r, str):
                raise Refusal(r)
            rows.update(r)
    order = sorted(rows)
    counts = [np.array([rows[x][k][0] for x in order if rows[x][k] is not None]) for k in range(len(paths))]
    sums = [np.array([rows[x][k][1] for x in order if rows[x][k] is not None]) for k in range(len(paths))]
    keys = [[rows[x][k][2] for x in order if rows[x][k] is not None] for k in range(len(paths))]
    return order, counts, sums, keys


# --- verdict ---------------------------------------------------------------------------------------------------------
def verdict(valid, message, score=None, improves=False):
    print(json.dumps({"valid": valid, "level": None, "verification": 0, "milestone": None, "score": score,
                      "improves_record": improves, "message": message}, ensure_ascii=False))


def check_out(path):
    """Before the long part: can metrics.json be written? Uses the temporary name of write_json and leaves nothing behind."""
    try:
        if os.path.isdir(path):
            raise IsADirectoryError("it is a directory")
        with open(f"{path}.tmp", "w", encoding="utf-8"):
            pass
        os.remove(f"{path}.tmp")
    except OSError as e:
        raise CannotRun(f"--out {path} cannot be written ({e.strerror or e}); give a file in a writable directory")


def run(a):
    split = io_.read_json(os.path.join(io_.HERE, "split.json"))
    split_check.check_lists(split)
    try:
        emap = io_.read_json(os.path.join(a.inputs, "event_map.json"))
        emap["split"], emap["seed"], emap["events"][0]
    except (OSError, ValueError, KeyError, IndexError):
        raise CannotRun(f"--inputs {a.inputs}: no usable event_map.json; give a directory made by make_inputs.py")
    for t in ("tracker_hits", "particles"):
        lost = [k for k in sorted({x["event_id"] // io_.PER_FILE for x in emap["events"]})
                if not os.path.isfile(io_.local_file(a.data, t, k))]
        if lost:
            raise CannotRun(f"--data {a.data}: {len(lost)} {t} files are missing, for example {io_.shard_path(t, lost[0])}; "
                            "give the directory made by download.py")
    if a.out:
        check_out(a.out)
    test = set(split["test"]["event_ids"]) - set(split["test"]["excluded_from_results"])
    full = {x["event_id"] for x in emap["events"]} == test
    if emap["split"] == "test" and not full:
        print("note: the inputs do not cover the whole test list")
    try:
        forbidden = split_check.load_forbidden()
    except Refusal as why:                                        # a fault of this copy of the package, not of the submission
        raise CannotRun(str(why))
    s, compute, timing = check_documents(read_texts(a.submission), split, forbidden, full)
    paths = [os.path.join(a.submission, r["predictions"]) for r in s["runs"]]
    subsets = [None] * len(paths)
    if timing:
        by_id = {x["event_id"]: x["label"] for x in emap["events"]}
        order = sorted(test) if emap["split"] == "test" else sorted(by_id)
        timed = {by_id[e] for e in order[:1000] if e in by_id}
        paths.append(os.path.join(a.submission, timing["predictions"]))
        subsets.append(timed)
    labels, counts, sums, keys = score_all(a.data, emap, paths, subsets, a.jobs)
    n_runs = len(s["runs"])
    equal = [(j, k) for k in range(n_runs) for j in range(k) if keys[j] == keys[k]]
    same = check_equal_runs(s, equal)
    runs = counts[:n_runs]
    metrics = {m: S.Metric(m, runs) for m in S.METRICS}
    out = {"scoring_version": S.SCORING_VERSION, "track": s["track"], "events": len(labels), "runs": n_runs,
           "metrics": {m: q.report() for m, q in metrics.items()}, "compute": compute,
           "test_evaluations": s["test_evaluations"], "public_weights": s["public_weights"],
           "public_module_map": s["public_module_map"], "trained": s["trained"], "equal_runs": equal,
           "equal_runs_explained": s.get("equal_runs_explained"), "mean_purity_completeness": {}}
    for i, name in enumerate(S.SUM_NAMES):
        den = [int(c[:, S.INDEX["L_" + name[-1]]].sum()) for c in runs]
        out["mean_purity_completeness"][name] = [S.math.fsum(q[:, i].tolist()) / d if d else None
                                                 for q, d in zip(sums, den)]
    dev = set(io_.read_json(os.path.join(io_.HERE, "paper_selection_events.json")))
    ev = {x["label"]: x["event_id"] for x in emap["events"]}
    mask = np.array([ev[x] not in dev for x in labels])
    if full:
        out[DEV_NOTE] = {m: S.Metric(m, [c[mask] for c in runs]).report() for m in S.METRICS}
    thr, card_ok, disagree = None, True, []
    if timing:
        thr = S.Throughput(timing["pass_ns"], timing["events"])
        out["throughput"], out["timing"] = thr.report(), timing
        card_ok = timing["card"] == NAMED_CARD
        pick = np.array([x in subsets[-1] for x in labels])
        for m in S.AGREE_METRICS:
            p, q = S.Metric(m, [runs[timing["run"]][pick]]), S.Metric(m, [counts[-1]])
            if not S.agrees(p, q):
                disagree.append(m)
        if disagree:
            raise Refusal(f"the track lists of the timing run differ from the submitted predictions in {disagree}")
    level, failed = S.decide(s["track"], metrics, thr, bool(s["public_weights"]))
    out["achieved_level"], out["failed_conditions"] = level, failed
    if a.out:
        io_.write_json(a.out, out)
    show = ["eff_T_90", "eff_high_pT_90", "eff_T_50", "fake_rate", "fakes_per_event", "duplicate_rate_T",
            "duplicates_per_event_T", "duplicate_rate_high_pT"]
    for m in show:
        r = out["metrics"][m]
        fmt = lambda v: "null" if v is None else f"{v:.4f}"
        print(f"{m:24s} {fmt(r['value']):>9s} {r['unit']:1s} 95% bounds [{fmt(r.get('lower95'))}, {fmt(r.get('upper95'))}]")
    if thr:
        print(f"throughput R {out['throughput']['R']:.4f} events/s, lower bound {out['throughput']['lower95']:.4f}, "
              f"card {timing['card']}")
    if not full:
        verdict(True, f"pipeline test, no score; track={s['track']}; {len(labels)} events of split {emap['split']}{same}")
        return
    if not card_ok:
        verdict(True, f"track=speed; achieved=none; timed on {timing['card']}: levels are set on {NAMED_CARD} only{same}")
        return
    if s["track"] == "accuracy":
        score = metrics["eff_T_90"].bound(-1)
    else:
        score = out["throughput"]["lower95"]
    rec = io_.read_json(a.record) if a.record else None
    verdict(True, f"track={s['track']}; achieved={level or 'none'}; full metric vector in {a.out or 'metrics.json'}{same}",
            score, S.improves_record(s["track"], level, metrics["eff_T_90"], thr, (rec or {}).get(s["track"])))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("submission")
    ap.add_argument("--inputs", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default="metrics.json")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--record", help='{"accuracy": {"mean": "93.4", "level": "L2"}, "speed": {"R": "12", "level": "L2"}}')
    a = ap.parse_args()
    try:
        run(a)
    except Refusal as why:
        verdict(False, f"refused: {why}")
        sys.exit(1)
    except (CannotRun, RuntimeError) as why:
        print(f"check.py could not run: {why}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
