"""Compare scoring.py and data_io.py with vectors.json.   python conformance/run.py

Another implementation can read vectors.json in the same way. Integers, decisions and hashes must be equal; the reported
binary64 values may differ by 1e-12 * (1 + |value|) (SCORING.md section 10).
"""
import contextlib
import io
import json
import os
import sys
import tempfile

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import check as checker  # noqa: E402
import data_io as io_  # noqa: E402
import scoring as S  # noqa: E402
from download import column_arrays  # noqa: E402

FIELDS = ["particle_id"] + ["charge", "vx", "vy", "vz", "px", "py", "pz"] + ["vertex_primary", "primary"]
bad, done = [], {}


def check(group, note, ok):
    done[group] = done.get(group, 0) + 1
    if not ok:
        bad.append(f"{group}: {note}")


def close(x, vec):
    if vec is None or x is None:
        return x is None and vec is None
    y = float.fromhex(vec["hex"])
    return abs(x - y) <= 1e-12 * (1 + abs(y))


def truth_of(hit_pid, particles):
    cols = [[float.fromhex(p[c]) if isinstance(p[c], str) else p[c] for p in particles] for c in FIELDS]
    return S.load_truth_arrays(np.array(hit_pid, dtype=np.uint64), np.array(cols[0], dtype=np.uint64), *cols[1:])


def row_arrays(rows):
    hit, trk, rank = zip(*rows)
    return (np.array(hit, dtype=np.int64), np.array(trk, dtype=np.int64), np.array([r or 0 for r in rank], dtype=np.int64),
            np.array([r is None for r in rank]))


def add_constant(counts, name, values):
    for c, v in zip(counts, values):
        c[:, S.INDEX[name]] = v


def write_file(path, rows):
    cols = {}
    for name, v in zip(io_.PRED_SCHEMA.names, list(zip(*rows)) or [[]] * 4):
        large = any(x is not None and x >= 2 ** 63 for x in v)
        cols[name] = pa.array([x % 2 ** 64 if large and x is not None else x for x in v], pa.uint64() if large else pa.int64())
    pq.write_table(pa.table(cols), path)


def file_ok(path, need):
    try:
        f = io_.PredictionFile(path)
        f.check_events(need)
        for label, n in need.items():
            S.check_prediction(n, *f.get(label))
        return True
    except S.Refusal:
        return False


def value_arrays(arrays):
    """Through Arrow and column_arrays, as for the sample hash."""
    out = []
    for t, a in arrays:
        nested = t.startswith("list of ")
        base = {"bool": pa.bool_(), "float32": pa.float32()}.get(t[8:] if nested else t) or getattr(pa, t[8:] if nested else t)()
        out += column_arrays(pa.table({"c": pa.array([a], pa.list_(pa.list_(base) if nested else base))}), "c")
    return out


def main():
    v = json.load(open(os.path.join(HERE, "vectors.json"), encoding="utf-8"))
    for mine, key in ((S.SINH2_ETA, "sinh2_eta"), (S.PT2_EDGES, "pt2_edges"), (S.RHO2_EDGES, "rho2_edges")):
        for x, y in zip(mine, v["constants"][key]):
            check("constants", key, x == float.fromhex(y["hex"]) == float(y["dec"]))
    check("constants", "t95", {str(k): x for k, x in S.T95.items()} == {k: S.Fraction(x) for k, x in v["constants"]["t95"].items()}
          and S.Z95 == S.Fraction(v["constants"]["q_single_run"]))
    mine = set()
    for track, table in (("accuracy", S.ACCURACY), ("speed", S.SPEED)):
        for lev, lines in table.items():
            on = "mean" if track == "accuracy" and lev == "L2" else "bound"
            mine |= {(track, lev, m, side, on, lim) for m, side, lim in lines}
            if track == "accuracy" and lev != "L1":
                mine |= {(track, lev, f"eff_eta{k}_90", ">=", "mean", lim) for k, lim in enumerate(S.ETA_LIMITS)}
            if track == "speed":
                mine.add((track, lev, "R", ">=", "bound", S.SPEED_R[lev]))
    keys = ("track", "level", "metric", "side", "on", "limit")
    for c in v["limits"]:
        check("limits", str(c), tuple(c[k] for k in keys) in mine)
    check("limits", "no other line", len(mine) == len(v["limits"]))
    for c in v["selection"]:
        t = truth_of([1] * c["n_p"], [dict(c["particle"], particle_id=1)])
        got = {k: int(t["sel"][k][0]) for k in "PTHD"}
        got.update(pt=int(t["pt_bin"][0]), eta=int(t["eta_bin"][0]), rho=int(t["rho_bin"][0]))
        check("selection", c["note"], got == c["expect"])
    for c in v["rows"]:
        try:
            S.check_prediction(c["n_hits"], *row_arrays(c["rows"]))
            ok = True
        except S.Refusal:
            ok = False
        check("rows", c["note"], ok == c["valid"])
    with tempfile.TemporaryDirectory() as tmp:
        for c in v["files"]:
            write_file(os.path.join(tmp, "f.parquet"), c["rows"])
            check("files", c["note"], file_ok(os.path.join(tmp, "f.parquet"), {int(k): n for k, n in c["n_hits"].items()}) == c["valid"])
    for c in v["events"]:
        if c["error"]:
            try:
                truth_of(c["hit_particle_id"], c["particles"])
                check("events", c["note"], False)
            except S.BrokenEvent:
                check("events", c["note"], True)
            continue
        t, r = truth_of(c["hit_particle_id"], c["particles"]), row_arrays(c["rows"])
        counts, sums = S.score_event(t, *r, cleanup=c["cleanup"])
        h, ti, rk, labels = S.check_prediction(len(c["hit_particle_id"]), *r)
        kept = sorted(labels[S.clean_up(h, ti, rk, len(c["hit_particle_id"]), c["cleanup"])].tolist())
        check("events", c["note"], {k: int(x) for k, x in zip(S.COUNT_NAMES, counts) if x} == c["counts"]
              and kept == c["kept_tracks"]
              and all(close(x, c["sums"].get(k, {"hex": "0x0p+0"})) for k, x in zip(S.SUM_NAMES, sums)))
    for c in v["metrics"]:
        name = "eff_T_90" if c["scale"] == 100 else "eff_P_90"
        _, num, den = S.METRICS[name]
        counts = [np.zeros((len(c["A"][0]), len(S.COUNT_NAMES)), dtype=np.int64) for _ in c["A"]]
        add_constant(counts, next(iter(num)), c["A"])
        add_constant(counts, next(iter(den)), c["B"])
        m = S.Metric(name, counts)
        if c["null"] or m.null:
            check("metrics", c["note"], c["null"] == m.null)
            for d in c["decisions"]:
                check("decisions", c["note"], m.meets(d["side"], d["limit"], d["on"] == "mean") == d["holds"])
            continue
        m.scale, m.unit = c["scale"], "%" if c["scale"] == 100 else ""
        r = m.report()
        check("metrics", c["note"], all(close(r[a], c[b]) for a, b in (
            ("value", "mean"), ("seed_sd", "s"), ("event_error", "b"), ("lower95", "lower"), ("upper95", "upper"))))
        for d in c["decisions"]:
            check("decisions", f"{c['note']} {d}", m.meets(d["side"], d["limit"], d["on"] == "mean") == d["holds"])
    lv = v["levels"]
    need = {m for m, *_ in sum(list(S.ACCURACY.values()) + list(S.SPEED.values()), [])} | {f"eff_eta{k}_90" for k in range(5)}
    for c in lv["cases"]:
        name = c["line"].split()[1]
        change = lv["change_per_step"].get(name) or {f"M90_eta{name[7]}": -1}
        runs = []
        for k in range(lv["runs"]):
            y = c["steps"] if k < 2 else max(0, c["steps"] - 1)
            a = np.zeros((lv["events"], len(S.COUNT_NAMES)), dtype=np.int64)
            for n, x in lv["bases"][c["base"]].items():
                a[:, S.INDEX[n]] = x
            share = y // lv["events"] + (np.arange(lv["events"]) < y % lv["events"])
            for n, x in change.items():
                a[:, S.INDEX[n]] += x * share
            runs.append(a)
        thr = S.Throughput(lv["speed_pass_ns"], 1000) if c["track"] == "speed" else None
        _, failed = S.decide(c["track"], {m: S.Metric(m, runs) for m in need}, thr)
        got = {k: not x for k, x in failed.items()}
        check("levels", f"{c['track']} {c['line']} {c['steps']}", got == c["levels"] and got[c["line"][:2]] == c["line_holds"])
    for c in v["verdicts"]:
        runs = []
        for r in c["counts"]:
            a = np.zeros((len(r), len(S.COUNT_NAMES)), dtype=np.int64)
            for i, e in enumerate(r):
                for n, x in e.items():
                    a[i, S.INDEX[n]] = x
            runs.append(a)
        m = {k: S.Metric(k, runs) for k in need}
        thr = S.Throughput(c["pass_ns"], 1000) if c["pass_ns"] else None
        level, _ = S.decide(c["track"], m, thr, c["public_weights"])
        check("verdicts", c["note"], level == c["level"]
              and S.improves_record(c["track"], level, m["eff_T_90"], thr, c["record"]) is c["improves_record"])
    for c in v["agreement"]:
        pair = []
        for x, y in (c["timed"], c["submitted"]):
            a = np.zeros((1, len(S.COUNT_NAMES)), dtype=np.int64)
            a[0, S.INDEX["M_T_90"]], a[0, S.INDEX["N_T"]] = x, y
            pair.append(S.Metric("eff_T_90", [a]))
        check("agreement", c["note"], S.agrees(*pair) is c["agree"])
    for c in v["quantiles"]:
        check("quantiles", str(c["values"][:5]), all(S.nearest_rank(c["values"], int(q)) == x for q, x in c["quantiles"].items()))
    for c in v["throughput"]:
        t = S.Throughput(c["pass_ns"], c["events"])
        r = t.report()
        check("throughput", c["note"], close(r["R"], c["R"]) and close(r["lower95"], c["lower"])
              and {k: t.meets(x) for k, x in S.SPEED_R.items()} == c["holds"])
    with open(os.path.join(os.path.dirname(HERE), "split.json"), encoding="utf-8") as f:
        split = json.load(f)
    for c in v["documents"]["cases"]:
        try:
            with contextlib.redirect_stdout(io.StringIO()):
                s, _, _ = checker.check_documents({**v["documents"]["base"], **c["change"]}, split, c["overlap_forbidden"], not c["pipeline_test"])
            valid = ("EQUAL RUNS" in checker.check_equal_runs(s, c["equal_runs"])) == bool(c["equal_runs"])
        except S.Refusal:
            valid = False
        check("documents", c["note"], valid is c["valid"])
    g = v["generator"]
    check("generator", "splitmix64", [str(x) for x in io_.splitmix64(0, 3)] == g["splitmix64_from_0"])
    for c in g["events"]:
        s = io_._seed64("hits", c["seed"], c["event_id"])
        check("generator", f"event {c['event_id']}", str(s) == c["hits_state"] and str(io_.event_label(c["seed"], c["event_id"])) == c["label"]
              and [str(x) for x in io_.splitmix64(s, 5)] == c["first_outputs"]
              and io_.hit_order(c["seed"], c["event_id"], 12).tolist() == c["order_of_12_hits"])
    for c in g["file_order"]:
        check("generator", "file order", io_.file_order(c["seed"], c["files"]) == c["order"])
    for c in g["value_hash"]:
        check("generator", "value hash", io_.value_hash(value_arrays(c["arrays"])) == c["sha256"])
    c = g["inputs_sha256"]
    check("generator", "inputs_sha256", io_.inputs_sha256((int(a), b) for a, b in c["label_hash"]) == c["sha256"])
    print("; ".join(f"{k} {n}" for k, n in done.items()))
    print(f"{sum(done.values()) - len(bad)} of {sum(done.values())} conformance checks passed")
    for b in bad[:20]:
        print("DIFFERENT", b)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
