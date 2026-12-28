"""Tests of the package on small invented events. No download, about a minute.   python tests/run_tests.py

1. the conformance vectors;  2. the split lists with planted errors;  3. the overlap search with planted overlaps;  4. a small invented data set (12 events) that goes
through make_inputs.py and check.py: a valid submission, every refusal of task.md section 8, and planted scoring errors;  5. verify_ckf.py on invented tracks.
"""
import collections
import contextlib
import copy
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile

import numpy as np
import pyarrow as pa
import pyarrow.compute  # noqa: F401
import pyarrow.parquet as pq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "conformance")]
import check  # noqa: E402
import data_io as io_  # noqa: E402
import download  # noqa: E402
import make_inputs  # noqa: E402
import oracle  # noqa: E402
import overlap_search as ov  # noqa: E402
import scoring as S  # noqa: E402
import split_check  # noqa: E402
import verify_ckf  # noqa: E402

results = []


def test(name, ok, info=""):
    results.append(bool(ok))
    if not ok:
        print("FAILED:", name, info)


def refuses(fn, *a):
    try:
        fn(*a)
    except S.Refusal as e:
        return str(e)
    return ""


REAL_SPLIT = io_.read_json(os.path.join(ROOT, "split.json"))
TEST = list(range(0, 6)) + list(range(100, 106))
MINI = {"test": {"event_ids": TEST + [7], "excluded_from_results": [7]}, "validation": [10, 11, 12]}
N_PART, N_EACH = 40, 12


def write_data(root):
    """Two data files with invented events: 40 particles with 12 hits each, plus 20 hits of a neutral particle."""
    truth = {}
    rng = np.random.default_rng(0)
    for shard in (0, 1):
        ids = [e for e in range(100 * shard, 100 * shard + 14)]
        hits, parts = [], []
        for e in ids:
            pid = rng.permutation(np.repeat(np.arange(1, N_PART + 1), N_EACH).tolist() + [99] * 20).astype(np.uint64)
            if e == 11:
                pid[3] = 12345                                    # a hit whose particle is not in the table
            n = len(pid)
            hits.append({"event_id": e, "particle_id": pid, "x": rng.random(n, np.float32), "y": rng.random(n, np.float32),
                         "z": rng.random(n, np.float32), "detector": np.ones(n, np.uint8), "volume_id": np.ones(n, np.uint8),
                         "layer_id": np.arange(n, dtype=np.uint16), "surface_id": np.arange(n, dtype=np.uint32)})
            m = N_PART + 1
            pt = np.array([1.5] * 30 + [20.0] * 10 + [5.0], np.float32)
            parts.append({"event_id": e, "particle_id": np.array(list(range(1, N_PART + 1)) + [99], np.uint64),
                          "charge": np.array([1.0] * N_PART + [0.0], np.float32), "vx": np.zeros(m, np.float32),
                          "vy": np.zeros(m, np.float32), "vz": np.zeros(m, np.float32), "px": pt, "py": np.zeros(m, np.float32),
                          "pz": pt * np.sinh([0.3 + 0.6 * (k % 5) for k in range(m)]).astype(np.float32), "vertex_primary": np.array([1 + k % 3 for k in range(m)], np.uint16),
                          "primary": np.ones(m, bool)})
            truth[e] = pid
        for table, rows in (("tracker_hits", hits), ("particles", parts)):
            path = os.path.join(root, io_.shard_path(table, shard))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            pq.write_table(pa.table({k: pa.array([r[k] for r in rows]) if k != "event_id" else pa.array([r[k] for r in rows], pa.uint32())
                                     for k in rows[0]}), path, row_group_size=5)
    return truth


def call(module, argv):
    out, old = io.StringIO(), sys.argv
    sys.argv = [module.__name__ + ".py"] + argv
    code = 0
    try:
        with contextlib.redirect_stdout(out):
            module.main()
    except SystemExit as e:
        code = e.code or 0
    finally:
        sys.argv = old
    return code, out.getvalue()


def perfect_tracks(truth, emap):
    """{label: (number of hits, [hits of each particle])} in input numbering."""
    out = {}
    for x in emap["events"]:
        pid = truth[x["event_id"]][io_.hit_order(emap["seed"], x["event_id"], x["n_hits"])]
        out[x["label"]] = (x["n_hits"], [np.flatnonzero(pid == i) for i in range(1, N_PART + 1)])
    return out


def write_pred(path, tracks):
    w = io_.PredictionWriter(path)
    for label, (n, t) in tracks.items():
        w.add(label, n, t)
    w.close()


def main():
    r = subprocess.run([sys.executable, os.path.join(ROOT, "conformance", "run.py")], capture_output=True, text=True)
    print(r.stdout.strip())
    test("conformance vectors", r.returncode == 0, r.stderr)

    # --- lists and manifests, with the real split
    split_check.check_lists(REAL_SPLIT)
    listed = split_check.load_forbidden()
    test("self-test with the published list", split_check.self_test(REAL_SPLIT, listed) == 87556)
    test("published list: sizes", {k: len(v) for k, v in listed.items()} == {"ttbar_pu200": 444, "ttbar_pu0": 0})
    test("published list: sorted, different, no validation or test event", listed["ttbar_pu200"] == sorted(set(listed["ttbar_pu200"]) - set(REAL_SPLIT["test"]["event_ids"]) - set(REAL_SPLIT["validation"])))
    for use in ("fit", "choose"):
        test(f"every published forbidden event is refused: {use}", all(refuses(split_check.check_manifest, {"samples": [{"sample": "ttbar_pu200", "use": use, "events": [e]}]}, REAL_SPLIT, listed)
                                                                       for e in listed["ttbar_pu200"]))
    test("ttbar_pu0 is open with the published list", not refuses(split_check.check_manifest, {"samples": [{"sample": "ttbar_pu0", "use": "fit", "events": [[0, 999999]]}]}, REAL_SPLIT, listed))
    keep, folder = split_check.FORBIDDEN_FILE, tempfile.mkdtemp(prefix="cml_list_")
    try:
        split_check.FORBIDDEN_FILE = os.path.join(folder, "overlap_forbidden.json")
        test("missing forbidden list: refused", refuses(split_check.load_forbidden))
        with open(split_check.FORBIDDEN_FILE, "w", encoding="utf-8") as f:
            json.dump({"ttbar_pu200": listed["ttbar_pu200"][1:], "ttbar_pu0": []}, f)
        test("changed forbidden list: refused", refuses(split_check.load_forbidden))
    finally:
        split_check.FORBIDDEN_FILE = keep
        shutil.rmtree(folder)
    for name, edit in (("test", lambda s: s["test"]["event_ids"].__setitem__(0, 1)), ("validation", lambda s: s["validation"].pop())):
        s = copy.deepcopy(REAL_SPLIT)
        edit(s)
        test(f"changed {name} list is found", refuses(split_check.check_lists, s))
    t0, v0 = REAL_SPLIT["test"]["event_ids"][0], REAL_SPLIT["validation"][0]
    good = next(e for e in range(100000) if e not in set(REAL_SPLIT["test"]["event_ids"]))
    man = lambda **k: {"samples": [dict({"sample": "ttbar_pu200", "use": "fit", "events": [good]}, **k)]}
    test("good manifest", not refuses(split_check.check_manifest, man(), REAL_SPLIT))
    test("choosing on validation events", not refuses(split_check.check_manifest, man(use="choose", events=[v0]), REAL_SPLIT))
    test("ttbar_pu0 with a forbidden list", not refuses(split_check.check_manifest, man(sample="ttbar_pu0"), REAL_SPLIT, {}))
    for name, m, f in (("test event", man(events=[t0]), None), ("test event in a range", man(events=[[t0, t0 + 1]]), None),
                       ("test event for choosing", man(use="choose", events=[t0]), None),
                       ("fit on validation", man(events=[v0]), None), ("other sample", man(sample="pileup_only_pu0"), None),
                       ("ttbar_pu0 without list", man(sample="ttbar_pu0"), None),
                       ("forbidden event", man(), {"ttbar_pu200": [good]}), ("unknown id", man(events=[100000]), None),
                       ("text id", man(events=["3"]), None), ("no use", man(use="other"), None), ("no samples", {}, None)):
        test(f"manifest refused: {name}", refuses(split_check.check_manifest, m, REAL_SPLIT, f))

    tmp = tempfile.mkdtemp(prefix="cml_overlap_")
    try:
        overlap(tmp)
        cut_downloads(tmp)
        ckf_count(tmp)
    finally:
        shutil.rmtree(tmp)

    # --- the whole path on invented data; the real lists are replaced by a small one
    real_read = io_.read_json
    io_.read_json = lambda p: copy.deepcopy(MINI) if os.path.basename(p) == "split.json" else real_read(p)
    split_check.check_lists = lambda s: None
    tmp = tempfile.mkdtemp(prefix="cml_tests_")
    try:
        whole_path(tmp)
    finally:
        shutil.rmtree(tmp)
    print(f"{sum(results)} of {len(results)} tests passed")
    sys.exit(0 if all(results) else 1)


def limit_tables():
    """The limits in SCORING.md, and those in task.md section 9, are those of scoring.py."""
    text = open(os.path.join(ROOT, "SCORING.md"), encoding="utf-8").read()
    found = {}
    for line in text[text.index("### Limits"):].splitlines():
        c = [x.strip(" `") for x in line.strip("|").split("|")]
        if len(c) == 7 and c[0] in ("accuracy", "speed"):
            for lev, x in zip(("L1", "L2", "L3", "L4"), c[3:]):
                if x != "none":
                    found[c[0], lev, c[1], {"at least": ">=", "at most": "<="}[c[2]]] = x
    want = {}
    for track, table in (("accuracy", S.ACCURACY), ("speed", S.SPEED)):
        for lev, lines in table.items():
            on = " mean" if (track, lev) == ("accuracy", "L2") else " bound"
            want.update({(track, lev, m, side): lim + on for m, side, lim in lines})
            if track == "speed":
                want[track, lev, "R", ">="] = S.SPEED_R[lev] + on
            elif lev != "L1":
                want.update({(track, lev, f"eff_eta{k}_90", ">="): lim + " mean" for k, lim in enumerate(S.ETA_LIMITS)})
    test("limits of SCORING.md", found == want and len(want) == 77, set(found.items()) ^ set(want.items()))
    text = open(os.path.join(ROOT, "task.md"), encoding="utf-8").read()
    acc, speed = text[text.index("### Accuracy track"):text.index("### Speed track")], text[text.index("### Speed track"):text.index("### Rules for both")]
    names = (("**ε(T, 0.9)**", "eff_T_90"), ("ε(T, 0.9) at", "eff_T_90"), ("ε_high", "eff_high_pT_90"), ("ε(T, 0.5)", "eff_T_50"), ("Fake rate", "fake_rate"),
             ("Fakes per event", "fakes_per_event"), ("Duplicates per event", "duplicates_per_event_T"), ("High-pT dup", "duplicate_rate_high_pT"),
             ("**R**", "R"), ("Duplicate rate", "duplicate_rate_T"), ("ε(T, 0.9) in each", "eta"))
    n = 0
    for track, part in (("accuracy", acc), ("speed", speed)):
        for line in part.splitlines():
            c = [x.strip().replace("**", "").replace(",", "") for x in line.replace("\\|", "/").strip("|").split("|")]
            name = [m for a, m in names if line.startswith("| " + a)]
            if len(c) != 5 or not name:
                continue
            last = None
            for lev, x in zip(("L1", "L2", "L3", "L4"), c[1:]):
                x = last if x == "same" else x
                last = x
                if x == "reported":
                    test(f"task.md {track} {lev} {name}", not any(k[:2] == (track, lev) and name[-1] in k[2] for k in want))
                    continue
                if name[-1] == "eta":
                    pairs = [(f"eff_eta{k}_90", y) for k, y in enumerate(x.split(" / "))]
                elif ";" in x:
                    pairs = list(zip(("duplicate_rate_T", "duplicates_per_event_T"), x.split("; ")))
                else:
                    pairs = [(name[-1], x.replace("(mean)", ""))]
                for m, y in pairs:
                    side = ">=" if m[:3] == "eff" or m == "R" else "<="
                    n += 1
                    test(f"task.md {track} {lev} {m} {y}", want.get((track, lev, m, side), " ").split()[0] == y.strip(), want.get((track, lev, m, side)))
    test("all 77 limits are in task.md", n == 77, n)


def overlap(tmp):
    """overlap_search.py on invented particle tables with planted shared collisions; no network."""
    rng = np.random.default_rng(7)
    layout = {"ttbar_pu200": (2, 10), "ttbar_pu0": (2, 20)}
    split = {"test": {"event_ids": [2, 12], "excluded_from_results": []}, "validation": [5, 13]}
    ref = {2, 5, 12, 13}
    fresh = lambda n: rng.uniform(1, 50, n).astype(np.float32)
    # {(data set, event): {vertex: energies of its primary particles}}
    data = {("ttbar_pu200", e): {v: fresh(int(rng.integers(5, 40))) for v in range(1, 9)} for e in range(20)}
    data.update({("ttbar_pu0", e): {1: fresh(30)} for e in range(40)})
    up = lambda x: np.nextafter(x, np.float32(np.inf))
    a, b = data["ttbar_pu200", 2], data["ttbar_pu200", 13]
    a[3], a[4], a[5], a[6], b[3] = fresh(20), fresh(5), fresh(4), np.r_[fresh(12), np.full(1, 9, np.float32)], fresh(20)
    ten = lambda x, k: np.r_[x[:k], up(x[k:])]                    # the first k energies stay, the others change in the last bit
    planted = {                                                   # event of ttbar_pu0: (energies, vertex, match or not)
        0: (a[3], 1, True, "exact copy"), 1: (rng.permutation(a[3]), 7, True, "other order and other vertex number"),
        2: (ten(a[3], 10), 1, True, "half of the energies equal"), 3: (ten(a[3], 9), 1, False, "one fewer than half"),
        4: (np.r_[a[4], fresh(60)], 1, True, "smaller collision of 5 inside a larger one"), 5: (np.r_[a[4][:4], fresh(60)], 1, False, "only 4 equal energies"),
        6: (a[5], 1, False, "a collision of 4 particles"), 7: (up(a[3]), 1, False, "every energy differs in the last bit"),
        8: (a[3][:10], 1, True, "half of the particles are missing"), 9: (np.r_[np.full(6, 9, np.float32), fresh(3)], 1, False, "one value repeated 6 times counts once"),
        21: (np.r_[b[3], fresh(20)], 1, True, "match with a validation event, second file"), 22: (np.r_[a[3][:7], b[3][:7]], 1, True, "half of 14 with each of two collisions"),
        23: (np.r_[a[3][:6], b[3][:6], fresh(4)], 1, False, "12 of 16 equal, but 6 with each collision")}
    for e, (x, v, _, _) in planted.items():
        data["ttbar_pu0", e] = {v: x}
    data["ttbar_pu200", 7][5] = b[3]                              # training event of ttbar_pu200
    data["ttbar_pu200", 5][2] = a[3]                              # validation and test event: reported, not a training event
    data["ttbar_pu200", 8][2] = data["ttbar_pu200", 9][4]         # two training events: of no interest
    data["ttbar_pu0", 30] = {1: data["ttbar_pu200", 9][3]}        # training with training: of no interest
    data["ttbar_pu0", 31] = {}
    secondaries = {("ttbar_pu0", 32): a[3]}                       # equal energies, but not primary

    def write(name, k, events, columns=ov.COLUMNS):
        rows = []
        for e in events:
            d = data[name, e]
            en, vt = [np.concatenate([np.zeros(0, t), *x]) for t, x in ((np.float32, d.values()), (np.uint16, [np.full(len(x), v, np.uint16) for v, x in d.items()]))]
            pr = np.ones(len(en), bool)
            extra = secondaries.get((name, e), fresh(5))
            en, vt, pr = np.r_[en, extra], np.r_[vt, np.ones(len(extra), np.uint16)], np.r_[pr, np.zeros(len(extra), bool)]
            o = rng.permutation(len(en))
            rows.append((e, vt[o].astype(np.uint16), pr[o], en[o].astype(np.float32)))
        path = os.path.join(tmp, "d", ov.data_path(name, k))
        os.makedirs(os.path.dirname(path), exist_ok=True)
        pq.write_table(pa.table({c: pa.array([r[i] for r in rows], None if i else pa.uint32()) for i, c in enumerate(ov.COLUMNS) if c in columns}), path)
        return path

    paths = {(s, k): write(s, k, range(k * per, k * per + per)) for s, (n, per) in layout.items() for k in range(n)}
    out = os.path.join(tmp, "out")
    listed = os.path.join(out, "overlap_forbidden.json")
    old = ov.LAYOUT, ov.EVENTS_PER_INDEX, ov.PAIRS_AT_ONCE, io_.read_json, io_.RangeFile

    def no_network(url):
        raise OSError("no network in the tests")
    ov.LAYOUT, ov.EVENTS_PER_INDEX, ov.PAIRS_AT_ONCE, io_.RangeFile = layout, 3, 50, no_network
    io_.read_json = lambda p: split if os.path.basename(p) == "split.json" else old[3](p)
    run = lambda *more, out=out: call(ov, ["--out", out, "--data", os.path.join(tmp, "d"), "--jobs", "1", *more])
    try:
        code, text = run("--pu200", "0-1", "--pu0", "0")
        test("overlap: a partial search writes no list", code == 3 and not os.path.exists(listed) and "PARTIAL" in text, text)
        code, text = run("--pu200", "0", "--pu0", "0-1", out=out + "-half")
        test("overlap: without all reference events no list", code == 3 and not os.path.exists(os.path.join(out + "-half", "overlap_forbidden.json")), text)
        os.rename(paths["ttbar_pu0", 1], paths["ttbar_pu0", 1] + ".away")
        code, text = run()
        test("overlap: a file that cannot be read: failure, no list", code not in (0, 3) and not os.path.exists(listed) and "FAILED" in text, text)
        os.rename(paths["ttbar_pu0", 1] + ".away", paths["ttbar_pu0", 1])
        with open(os.path.join(out, "reduced", "ttbar_pu0-00001.npz.1.tmp"), "wb") as f:
            f.write(b"cut")                                       # what an interruption leaves behind
        code, text = run()
        test("overlap: resumed, only the missing file is read", code == 0 and "3 files are done, 1 to read" in text and "COMPLETE" in text, text)
        got = old[3](listed)
        test("overlap: layout of the list", set(got) == set(layout) and all(v == sorted(set(v)) and all(type(x) is int for x in v) for v in got.values()), got)
        for e, (_, _, want, name) in planted.items():
            test(f"overlap: {name}", (e in got["ttbar_pu0"]) is want, got)
        test("overlap: nothing else is listed", got["ttbar_pu0"] == sorted(e for e, x in planted.items() if x[2]) and got["ttbar_pu200"] == [7], got)
        rep = old[3](os.path.join(out, "overlap_report.json"))
        test("overlap: validation and test event reported", rep["validation_or_test_pairs"] == [[2, 5]], rep["validation_or_test_pairs"])

        # the same search, literally: all pairs of collisions, exact multisets
        slow = {s: set() for s in layout}
        for (s, e), d in data.items():
            for r in ref - ({e} if s == "ttbar_pu200" else set()):
                for x in d.values():
                    for y in data["ttbar_pu200", r].values():
                        same = sum((collections.Counter(x.tolist()) & collections.Counter(y.tolist())).values())
                        if same >= 5 and 2 * same >= min(len(x), len(y)) and not (s == "ttbar_pu200" and e in ref):
                            slow[s].add(e)
        test("overlap: equal to a literal comparison of all pairs", {k: set(v) for k, v in got.items()} == slow, (got, slow))
        first = open(listed, "rb").read()
        code, text = run()
        test("overlap: a finished search is not repeated", code == 0 and "4 files are done, 0 to read" in text and "0 files to compare" in text and open(listed, "rb").read() == first, text)
        code, text = run("--jobs", "2", out=out + "-2")
        test("overlap: two processes give the same list", code == 0 and open(os.path.join(out + "-2", "overlap_forbidden.json"), "rb").read() == first, text)

        # damaged intermediate file, wrong ids
        with open(os.path.join(out + "-2", "reduced", "ttbar_pu0-00000.npz"), "r+b") as f:
            f.seek(400)
            f.write(bytes(200))
        for x in os.listdir(out + "-2"):
            if x.startswith("compared-"):
                shutil.rmtree(os.path.join(out + "-2", x))
        codes = [run(out=out + "-2")[0] for _ in range(2)]
        test("overlap: a damaged intermediate file is made again", codes[0] not in (0, 3) and codes[1] == 0 and open(os.path.join(out + "-2", "overlap_forbidden.json"), "rb").read() == first, codes)
        write("ttbar_pu0", 1, range(0, 20))
        code, text = run(out=out + "-3")
        test("overlap: event ids of another file", code not in (0, 3) and "do not belong to this file" in text, text)
        write("ttbar_pu0", 1, [*range(20, 39)])
        code, text = run(out=out + "-4")
        test("overlap: missing events are stated", code == 0 and "39 events (1 fewer than expected)" in text, text)
        forbidden = {"samples": [{"sample": "ttbar_pu0", "use": "fit", "events": [0]}]}
        test("overlap: split_check.py reads the list", refuses(split_check.check_manifest, forbidden, REAL_SPLIT, got) and not refuses(
            split_check.check_manifest, {"samples": [{"sample": "ttbar_pu0", "use": "fit", "events": [3]}]}, REAL_SPLIT, got))
    finally:
        ov.LAYOUT, ov.EVENTS_PER_INDEX, ov.PAIRS_AT_ONCE, io_.read_json, io_.RangeFile = old


def cut_downloads(tmp):
    """download.fetch when connections break: a file that grows is finished; without progress it gives up after 4 tries."""
    data, calls, waits = os.urandom(50_000), [], []
    old = io_.http_open, download.time.sleep

    def server(step, ranges=True, error=False):
        def answer(url, headers=None, tries=6):
            calls.append(url)
            a = int(headers["Range"][6:-1]) if ranges and headers else 0
            r = io.BytesIO(data[a:a + step])
            r.status = 206 if a else 200
            if error:
                body = r.read
                r.read = None
                part = io.BytesIO(body())

                def read(n):
                    x = part.read(n)
                    if not x:
                        raise ConnectionResetError("cut")
                    return x
                return contextlib.nullcontext(type("R", (), {"status": r.status, "read": staticmethod(read)})())
            return contextlib.nullcontext(r)
        return answer
    download.time.sleep = waits.append
    entry = {"path": "f", "size": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    try:
        for k, (name, kw, done, n) in enumerate((("whole", {"step": 50_000}, True, 1), ("cut 10 times, always longer", {"step": 5_000}, True, 10),
                                                 ("cut 10 times with an error", {"step": 5_000, "error": True}, True, 10),
                                                 ("no data", {"step": 0}, False, 4), ("damaged .part file, then cuts", {"step": 5_000}, True, 18), ("no ranges, always cut", {"step": 5_000, "ranges": False}, False, 4))):
            io_.http_open = server(**kw)
            calls.clear()
            waits.clear()
            dst = os.path.join(tmp, f"d{k}", "f")
            if name.startswith("damaged"):
                os.makedirs(os.path.dirname(dst))
                with open(dst + ".part", "wb") as f:
                    f.write(bytes(10_000))
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    download.fetch(entry, dst)
                ok = open(dst, "rb").read() == data
            except SystemExit:
                ok = False
            test(f"download: {name}", ok is done and len(calls) == n and len(waits) == n - 1, (ok, len(calls), waits))
    finally:
        io_.http_open, download.time.sleep = old


def ckf_count(tmp):
    """verify_ckf.py: ties in both hit orders, a file with one event, a file without events, files of version 1.1."""
    # particle 5: a primary with 7 hits; particle 9: a secondary with 8 hits; particle 3: a primary with 20 hits
    hit_pid = np.array([5] * 7 + [9] * 8 + [3] * 20, np.uint64)
    five, nine, three = list(range(7)), list(range(7, 15)), list(range(15, 35))
    f32 = lambda *v: np.array(v, np.float32)
    part = {"particle_id": np.array([9, 5, 3], np.uint64), "charge": f32(1, 1, 1), "vx": f32(0, 0, 0), "vy": f32(0, 0, 0), "vz": f32(0, 0, 0),
            "px": f32(2, 2, 2), "py": f32(0, 0, 0), "pz": f32(1, 1, 1), "vertex_primary": np.array([1, 1, 1], np.uint16),
            "primary": np.array([False, True, True])}
    truth = S.load_truth_arrays(hit_pid, *(part[c] for c in io_.PARTICLE_COLUMNS))
    tie = five[:4] + nine[:4]
    # name, tracks, (M_T, L_T, fakes) with the ACTS rule and with ours; worked out by hand
    cases = [("smaller id first", [tie], (1, 1, 0), (1, 1, 0)), ("smaller id last", [tie[::-1]], (0, 0, 0), (1, 1, 0)),
             ("mixed order, larger id first", [[7, 0, 1, 8, 2, 9, 3, 10]], (0, 0, 0), (1, 1, 0)),
             ("first particle too long", [three[:4] + five[:4]], (0, 0, 1), (0, 0, 1)), ("first particle short", [five[:4] + three[:4]], (1, 1, 0), (0, 0, 1)),
             ("tie and a second track of the particle", [tie[::-1], five], (1, 1, 0), (1, 2, 0)),
             ("no tie", [five[:4] + nine[:3]], (1, 1, 0), (1, 1, 0)), ("tied track below 7 hits", [five[:3] + nine[:3]], (0, 0, 0), (0, 0, 0))]
    for name, tracks, acts, ours in cases:
        got = [verify_ckf.loose_counts(truth, [np.array(t) for t in tracks], w) for w in (True, False)]
        test(f"ties: {name}", [tuple(g[k] for k in ("M_T_50", "L_T", "fakes")) for g in got] == [acts, ours], got)
        flat = pa.array(tracks, pa.list_(pa.uint32()))
        h, t, r, _ = verify_ckf.ckf_prediction(flat, np.arange(len(tracks)), len(hit_pid))
        raw = dict(zip(S.COUNT_NAMES, S.score_event(truth, h, t, r, cleanup=False)[0].tolist()))
        test(f"ties: {name}, scoring.py", tuple(raw[k] for k in ("M_T_50", "L_T", "fakes")) == ours, raw)

    # the program on files: file 0 has two scored events, file 1 has one, file 2 has none
    data, out = os.path.join(tmp, "ckf-data"), os.path.join(tmp, "ckf-out")
    os.makedirs(out)
    for shard, ids in ((0, [3, 4]), (1, [100])):
        ev = pa.array(ids, pa.uint32())
        for table, cols in (("tracker_hits", {"particle_id": [hit_pid] * len(ids)}), ("particles", {c: [part[c]] * len(ids) for c in part}),
                            ("tracks", {"hit_ids": pa.array([[tie[::-1], three]] * len(ids), pa.list_(pa.list_(pa.uint32()))),
                                        "track_id": pa.array([[0, 1]] * len(ids), pa.list_(pa.uint16()))})):
            path = os.path.join(data, io_.shard_path(table, shard))
            os.makedirs(os.path.dirname(path), exist_ok=True)
            pq.write_table(pa.table({"event_id": ev, **{k: v if isinstance(v, pa.Array) else pa.array(v) for k, v in cols.items()}}), path)
    published = dict(N_T=6, N_P=6, N_H=6, M_T_50=3, M_T_90=3, tracks=6, fakes=0, duplicates_T=0, M_P_50=3, M_P_90=3, M_P_100=3,
                     M_H_50=3, M_H_90=3, M_H_100=3, duplicates_H=0)
    real_read, real_published = io_.read_json, verify_ckf.PUBLISHED
    io_.read_json = lambda p: ({"test": {"event_ids": [3, 4, 100], "excluded_from_results": []}, "validation": []}
                               if os.path.basename(p) == "split.json" else real_read(p))
    run = lambda shards: call(verify_ckf, ["--data", data, "--shards", shards, "--out", out])
    try:
        old = os.path.join(out, "shard-00000.json")
        io_.write_json(old, {"3": {"raw": [0], "clean": [0], "sums": [0.0], "repeated_hits": 0}}, None)
        before = io_.sha256_file(old)
        verify_ckf.PUBLISHED = published
        code, text = run("1")
        test("CKF count: a file with one event", code == 0 and "no event error from one event" in text and "partial sample" in text, text)
        code, text = run("2")
        test("CKF count: a file without scored events", code == 0 and "no event to count" in text, text)
        code, text = run("0-2")
        test("CKF count: a file of version 1.1 is not used, with a message", "is from version 1.1" in text and io_.sha256_file(old) == before, text)
        test("CKF count: equal with the ACTS rule, our counts next to it", text.rstrip().endswith("RESULT: all published counts reproduced")
             and "with our rule, 12 of 15" in text and text.count(" EQUAL ") == 15, text)
        test("CKF count: stored results are used again", run("0-2")[1].splitlines()[3:] == text.splitlines()[4:])
        io_.write_json(os.path.join(out, "shard-00001.v2.json"), {"100": {}}, None)
        text = run("0-2")[1]
        test("CKF count: a stored file of another format is computed again", "another format" in text and text.rstrip().endswith("RESULT: all published counts reproduced"), text)
        verify_ckf.PUBLISHED = dict(published, M_T_50=6)          # what our own rule gives must not pass as reproduced
        text = run("0-2")[1]
        test("CKF count: a difference is reported", "published counts NOT reproduced" in text and text.count("DIFFERENT") == 1, text)
    finally:
        io_.read_json, verify_ckf.PUBLISHED = real_read, real_published


def whole_path(tmp):
    data, inputs, sub = (os.path.join(tmp, x) for x in ("data", "inputs", "sub"))
    truth = write_data(data)
    code, out = call(make_inputs, ["--data", data, "--split", "test", "--out", inputs])
    emap = io_.read_json(os.path.join(inputs, "event_map.json"))
    test("inputs: 12 scored events, excluded one absent", sorted(x["event_id"] for x in emap["events"]) == TEST, out)
    call(make_inputs, ["--data", data, "--split", "validation", "--out", inputs + "-val"])
    val = io_.read_json(os.path.join(inputs + "-val", "event_map.json"))
    test("inputs: all validation events written", sorted(x["event_id"] for x in val["events"]) == [10, 11, 12])
    call(make_inputs, ["--data", data, "--split", "test", "--out", inputs + "-2"])
    test("inputs: second run gives the same values", io_.read_json(os.path.join(inputs + "-2", "event_map.json")) == emap)
    ok = True
    for n in (x for x in sorted(os.listdir(inputs)) if x.startswith("part-")):
        t = pq.read_table(os.path.join(inputs, n))
        ok &= set(t.column_names) == {"event_id"} | set(io_.INPUT_COLUMNS)
        by = {x["label"]: x["event_id"] for x in emap["events"]}
        for i in range(t.num_rows):
            e = by[t["event_id"][i].as_py()]
            order = oracle.hit_order("public", e, len(truth[e]))
            ok &= t["layer_id"][i].as_py() == order              # layer_id holds the original row here
    test("inputs: allowed columns only, order as in the vectors' generator", ok)

    perfect = perfect_tracks(truth, emap)
    docs = {n: io_.read_json(os.path.join(ROOT, "example", "templates", n))
            for n in ("submission.json", "training_manifest.json", "statement.json", "compute.json")}
    templates = copy.deepcopy(docs)
    docs["statement.json"].update(what_was_tried="invented tracks", artefact_checks="none", signed_by="test")
    docs["compute.json"].update(hardware="test")
    trained = [{"sample": "ttbar_pu200", "use": "fit", "events": [30]}]
    first = min(perfect)

    def submit(tracks=perfect, edit=None, drop=None, table=None, n_runs=1, timing=None, extra=(), same_runs=False):
        shutil.rmtree(sub, ignore_errors=True)
        os.makedirs(sub)
        d = copy.deepcopy(docs)
        for k in range(n_runs):
            t = dict(tracks)
            if k and not same_runs:                              # run k lacks one track
                t[first] = (t[first][0], t[first][1][:k] + t[first][1][k + 1:])
            write_pred(os.path.join(sub, f"run{k}.parquet"), t)
        d["submission.json"]["runs"] = [{"seed": k, "predictions": f"run{k}.parquet"} for k in range(n_runs)]
        if timing is not None:
            d["submission.json"]["track"] = "speed"
            d["timing.json"] = dict({"card": check.NAMED_CARD, "run": 0, "events": 1000, "pass_ns": [10 ** 8 + k for k in range(10)],
                                     "predictions": "run0.parquet"}, **timing)
        if edit:
            edit(d)
        for n, x in d.items():
            with open(os.path.join(sub, n), "w") as f:
                f.write(x if isinstance(x, str) else json.dumps(x))
        if table:
            t = pq.read_table(os.path.join(sub, "run0.parquet"))
            pq.write_table(table(t), os.path.join(sub, "run0.parquet"))
        if drop:
            os.remove(os.path.join(sub, drop))
        code, out = call(check, [sub, "--inputs", inputs, "--data", data, "--out", os.path.join(tmp, "m.json"), *extra])
        try:
            return code, json.loads(out.strip().splitlines()[-1])
        except (ValueError, IndexError):
            return code, {"valid": None, "message": out}

    def metrics():
        return io_.read_json(os.path.join(tmp, "m.json"))["metrics"]

    # valid submissions with known answers
    code, v = submit()
    test("perfect tracks: L4, score 100", code == 0 and v["valid"] and "achieved=L4" in v["message"] and v["score"] == 100.0
         and v["level"] is None and v["improves_record"] is True, v)
    m = metrics()
    test("perfect tracks: counts", m["eff_T_90"]["numerators_denominators"] == [[480, 480]] and m["eff_H_50"]["value"] == 100.0
         and m["eff_high_pT_90"]["numerators_denominators"] == [[120, 120]] and m["fake_rate"]["value"] == 0.0, m["eff_T_90"])
    code, v = submit(table=lambda t: t.take(np.random.default_rng(1).permutation(len(t))))
    test("row order does not matter", v["valid"] and v["score"] == 100.0, v)
    code, v2 = submit(extra=["--jobs", "2"])
    test("two processes give the same verdict", v2 == dict(v, message=v2["message"]) and v2["score"] == 100.0, v2)
    def is_trained(d):
        d["submission.json"].update(trained=True)
        d["training_manifest.json"]["samples"] = trained
    code, v = submit(n_runs=3, edit=is_trained)
    test("three runs", v["valid"] and "achieved=L4" in v["message"], v)
    code, v = submit(n_runs=3, edit=is_trained, same_runs=True)
    test("refused: equal runs of a trained method", code == 1 and "same scored tracks" in v["message"], v)
    def explained(d, text="No random step."):
        is_trained(d)
        d["submission.json"]["equal_runs_explained"] = text
    code, v = submit(n_runs=3, edit=explained, same_runs=True)
    m = io_.read_json(os.path.join(tmp, "m.json"))
    test("equal runs with an explanation: valid, counted as three runs, stated in the verdict", code == 0 and v["valid"] and "achieved=L4" in v["message"]
         and "EQUAL RUNS: 0 and 1, 0 and 2, 1 and 2" in v["message"] and m["runs"] == 3 and m["equal_runs"] == [[0, 1], [0, 2], [1, 2]]
         and m["equal_runs_explained"] == "No random step.", v)
    code, v = submit(n_runs=3, edit=lambda d: explained(d, " "), same_runs=True)
    test("refused: equal runs with a blank explanation", code == 1 and "equal_runs_explained" in v["message"], v)
    code, v = submit(n_runs=3, edit=explained)
    test("an explanation without equal runs changes nothing", code == 0 and "EQUAL RUNS" not in v["message"], v)
    code, v = submit(n_runs=3, same_runs=True)
    test("equal runs of an untrained method are allowed and stated", code == 0 and v["valid"] and "EQUAL RUNS" in v["message"], v)
    code, v = submit(n_runs=3, edit=lambda d: (is_trained(d), d["training_manifest.json"].update(samples=[{"sample": "ttbar_pu200", "use": "choose", "events": [10, 11]}])))
    test("grid search on validation events as the only training", code == 0 and v["valid"], v)
    code, v = submit(edit=lambda d: d.update({"timing.json": "{"}))
    test("Accuracy: timing.json is not read", code == 0, v)
    code, v = submit(n_runs=3, edit=lambda d: (is_trained(d), d["submission.json"]["runs"][2].update(predictions="run1.parquet")))
    test("refused: one file for two seeds", code == 1 and "same scored tracks" in v["message"], v)
    code, v = submit(edit=lambda d: d["submission.json"].update(public_weights=["zenodo"]))
    test("public weights: L1 only on Accuracy", v["valid"] and "achieved=L1" in v["message"], v)
    worse = {k: (n, [t[:9] for t in ts]) for k, (n, ts) in perfect.items()}
    code, v = submit(worse)
    test("9 of 12 hits: loose but not tight", v["valid"] and "achieved=none" in v["message"] and metrics()["eff_T_75"]["value"] == 100.0
         and metrics()["eff_T_90"]["value"] == 0.0, v)
    dup = {k: (n, ts + [t[:8] for t in ts]) for k, (n, ts) in perfect.items()}
    code, v = submit(dup)
    test("duplicates inside better tracks are cleaned up", metrics()["duplicate_rate_T"]["value"] == 0.0 and v["score"] == 100.0, v)
    code, v = submit({k: (n, []) for k, (n, _) in perfect.items()})
    test("no tracks: fake rate null, level none", v["valid"] and metrics()["fake_rate"]["value"] is None
         and "achieved=none" in v["message"], v)
    code, v = submit(timing={})
    test("speed: L4", v["valid"] and "achieved=L4" in v["message"] and abs(v["score"] - 10000) < 1, v)
    code, v = submit(timing={"pass_ns": [125 * 10 ** 9] * 10})
    test("speed: exactly 8 per second is L2", "achieved=L2" in v["message"] and v["score"] == 8.0, v)
    code, v = submit(timing={"card": "other"})
    test("speed: no level on another card", v["valid"] and "achieved=none" in v["message"] and v["score"] is None, v)
    rec = os.path.join(tmp, "record.json")
    for name, r, kw, want in (("accuracy, equal to the record", {"accuracy": {"mean": "100", "level": "L4"}}, {}, False),
                              ("accuracy, above the record", {"accuracy": {"mean": "99.9", "level": "L4"}}, {}, True),
                              ("speed, exactly 1.2 times the record", {"speed": {"R": "8.3333333333333", "level": "L2"}}, {"timing": {"pass_ns": [10 ** 11] * 10}}, True),
                              ("speed, less than 1.2 times", {"speed": {"R": "8.34", "level": "L2"}}, {"timing": {"pass_ns": [10 ** 11] * 10}}, False),
                              ("speed, higher level", {"speed": {"R": "9.9", "level": "L1"}}, {"timing": {"pass_ns": [10 ** 11] * 10}}, True)):
        io_.write_json(rec, r)
        _, v = submit(extra=["--record", rec], **kw)
        test(f"record: {name}", v.get("improves_record") is want, v)

    # refusals
    def col(name, fn):
        def f(t):
            i = t.schema.get_field_index(name)
            return t.set_column(i, name, fn(t.column(name)))
        return f

    def first_track(t):
        return int(np.flatnonzero(t["predicted_track_id"].to_numpy() == 0)[0])

    def setv(name, pick, value):
        def fn(c):
            return pa.array(np.where(pick(c), value, c.to_numpy()), c.type)
        return col(name, fn)

    def append(change):
        def f(t):
            row = t.slice(first_track(t), 1).to_pylist()[0]
            row.update(change)
            return pa.concat_tables([t, pa.Table.from_pylist([row], schema=t.schema)])
        return f

    row0 = lambda c: np.arange(len(c)) == 0
    doc = lambda n, **k: {"edit": lambda d: d[n].update(k)}
    without = lambda n, k: {"edit": lambda d: d[n].pop(k)}
    for name, kw in {
        "prediction file missing": {"drop": "run0.parquet"},
        "submission.json missing": {"drop": "submission.json"},
        "statement missing": {"drop": "statement.json"},
        "manifest missing": {"drop": "training_manifest.json"},
        "compute report missing": {"drop": "compute.json"},
        "JSON file is not UTF-8": {"edit": lambda d: open(os.path.join(sub, "submission.json"), "wb").write(b"\xff") and d.pop("submission.json")},
        "malformed JSON": {"edit": lambda d: d.update({"compute.json": "{"})},
        "column missing": {"table": lambda t: t.drop_columns(["track_rank"])},
        "rank is a float": {"table": col("track_rank", lambda c: c.cast(pa.float64()))},
        "hit id is text": {"table": col("hit_id", lambda c: c.cast(pa.string()))},
        "null hit id": {"table": col("hit_id", lambda c: pa.array([None] + c.to_pylist()[1:], c.type))},
        "null event id": {"table": col("event_id", lambda c: pa.array([None] + c.to_pylist()[1:], c.type))},
        "event missing": {"table": lambda t: t.filter(pa.compute.not_equal(t["event_id"], t["event_id"][0]))},
        "event unknown": {"table": append({"event_id": 5})},
        "hit missing": {"table": lambda t: t.slice(1)},
        "hit unknown": {"table": append({"hit_id": 500})},
        "triple repeated": {"table": append({})},
        "track with two ranks": {"table": setv("track_rank", row0, 777)},
        "two tracks share a rank": {"table": setv("track_rank", lambda c: c.to_numpy() == 2, 1)},
        "hit with a -1 row and a track row": {"table": append({"predicted_track_id": -1})},
        "label below -1": {"table": setv("predicted_track_id", lambda c: c.to_numpy() == -1, -2)},
        "rank 0": {"table": setv("track_rank", lambda c: c.to_numpy() == 1, 0)},
        "rank null": {"table": col("track_rank", lambda c: pa.array([None if x == 1 else x for x in c.to_pylist()], c.type))},
        "two runs of a trained method": {"n_runs": 2, "edit": is_trained},
        "trained with an empty manifest": {"n_runs": 3, **doc("submission.json", trained=True)},
        "grid search that is declared as fit, on validation events": {"n_runs": 3, "edit": lambda d: (is_trained(d), d["training_manifest.json"].update(
            samples=[{"sample": "ttbar_pu200", "use": "fit", "events": [10]}]))},
        "trained with an empty event list": {"n_runs": 3, "edit": lambda d: (is_trained(d), d["training_manifest.json"].update(
            samples=[{"sample": "ttbar_pu200", "use": "fit", "events": []}]))},
        "example text in the statement": {"edit": lambda d: d.update({"statement.json": templates["statement.json"]})},
        "example text in the compute report": {"edit": lambda d: d.update({"compute.json": templates["compute.json"]})},
        "timed run does not exist": {"timing": {"run": 1}},
        "card missing": {"timing": {"card": None}},
        "pass time zero": {"timing": {"pass_ns": [10 ** 8] * 9 + [0]}},
        "equal seeds": {"n_runs": 3, "edit": lambda d: (d["submission.json"].update(trained=True), d["submission.json"]["runs"][1].update(seed=0))},
        "unknown track": doc("submission.json", track="both"),
        "trained missing": without("submission.json", "trained"),
        "public weights not declared": without("submission.json", "public_weights"),
        "module map not declared": without("submission.json", "public_module_map"),
        "number of test evaluations missing": without("submission.json", "test_evaluations"),
        "training on a test event": doc("training_manifest.json", samples=[{"sample": "ttbar_pu200", "use": "fit", "events": [3]}]),
        "sample not allowed": doc("training_manifest.json", samples=[{"sample": "pileup_only_pu0", "use": "fit", "events": [30]}]),
        "statement not confirmed": doc("statement.json", no_forbidden_shortcut_was_used=False),
        "statement not signed": doc("statement.json", signed_by=" "),
        "GPU-hours missing": without("compute.json", "gpu_hours_final"),
        "speed without timing file": {"timing": {}, "drop": "timing.json"},
        "nine passes": {"timing": {"pass_ns": [10 ** 8] * 9}},
        "pass times not integers": {"timing": {"pass_ns": [1.5] * 10}},
        "timing of 999 events": {"timing": {"events": 999}},
    }.items():
        code, v = submit(**kw)
        test(f"refused: {name}", code == 1 and v["valid"] is False and v["message"].startswith("refused: "), v)

    # timing run with other tracks than submitted
    def other(d):
        write_pred(os.path.join(sub, "timed.parquet"), {k: (n, ts[:-1]) for k, (n, ts) in perfect.items()})
    code, v = submit(timing={"predictions": "timed.parquet"}, edit=other)
    test("refused: timed tracks differ from the predictions", code == 1 and "timing run" in v["message"], v)

    # damaged files, columns twice, wrong paths
    def damage(d):
        p = os.path.join(sub, "run0.parquet")
        b = bytearray(open(p, "rb").read())
        b[len(b) // 3:len(b) // 2] = bytes(len(b) // 2 - len(b) // 3)
        open(p, "wb").write(b)
    code, v = submit(edit=damage)
    test("refused: file damaged in the middle", code == 1 and "damaged" in v["message"], v)
    submit()
    t = pq.read_table(os.path.join(sub, "run0.parquet"))
    pq.write_table(pa.table(t.columns + [t["hit_id"]], names=t.column_names + ["hit_id"]), os.path.join(sub, "run0.parquet"))
    code, out = call(check, [sub, "--inputs", inputs, "--data", data, "--out", os.path.join(tmp, "m.json")])
    test("refused: column twice", code == 1 and "more than one column hit_id" in out, out)
    keep, split_check.FORBIDDEN_FILE = split_check.FORBIDDEN_FILE, os.path.join(tmp, "none.json")
    try:
        with contextlib.redirect_stderr(io.StringIO()):
            code, out = call(check, [sub, "--inputs", inputs, "--data", data, "--out", os.path.join(tmp, "m.json")])
    finally:
        split_check.FORBIDDEN_FILE = keep
    test("missing forbidden list: exit code 2, no verdict", code == 2 and '"valid"' not in out, (code, out))
    for name, i, d in (("inputs", tmp, data), ("data", inputs, tmp)):
        r = subprocess.run([sys.executable, os.path.join(ROOT, "check.py"), sub, "--inputs", i, "--data", d], capture_output=True, text=True)
        test(f"wrong --{name}: one sentence, exit code 2", r.returncode == 2 and r.stdout == "" and len(r.stderr.splitlines()) == 1
             and f"--{name}" in r.stderr, r.stderr)
    locked = os.path.join(tmp, "locked")
    os.makedirs(locked)
    os.chmod(locked, 0o555)
    if os.access(locked, os.W_OK):                                # root may write everywhere: block the default name instead
        os.makedirs(os.path.join(locked, "metrics.json"))
    places = {"directory does not exist": ["--out", os.path.join(tmp, "none", "m.json")], "is a directory": ["--out", tmp],
              "read-only current directory, no --out": []}
    for name, more in places.items():
        r = subprocess.run([sys.executable, os.path.join(ROOT, "check.py"), sub, "--inputs", inputs, "--data", data, *more],
                           cwd=locked, capture_output=True, text=True)
        test(f"--out cannot be written: {name}", r.returncode == 2 and r.stdout == "" and len(r.stderr.splitlines()) == 1 and "--out" in r.stderr, r.stderr)
    os.chmod(locked, 0o755)

    # the timing script refuses before it times
    for name, change in (("accuracy submission", lambda: None), ("no submission.json", lambda: os.remove(os.path.join(sub, "submission.json")))):
        submit()
        change()
        before = sorted(os.listdir(sub))
        r = subprocess.run([sys.executable, os.path.join(ROOT, "example", "time_it.py"), "--inputs", inputs, "--submission", sub,
                            "--card", "x"], capture_output=True, text=True)
        test(f"time_it.py stops first: {name}", r.returncode == 1 and "nothing was timed" in r.stderr and sorted(os.listdir(sub)) == before, r.stderr)

    limit_tables()

    # planted errors: each wrong rule must be noticed by the vectors
    vec = json.load(open(os.path.join(ROOT, "conformance", "vectors.json")))
    source = {f: open(os.path.join(ROOT, f), encoding="utf-8").read() for f in ("scoring.py", "check.py", "split_check.py", "data_io.py")}
    for name, a, b in (("more than half -> at least half", "2 * max(overlap.values()) > len(hits)", "2 * max(overlap.values()) >= len(hits)"),
                       ("7 hits -> 8", "MIN_HITS = 7", "MIN_HITS = 8"),
                       ("tie to the larger id", "np.lexsort((kp, -m, kt))", "np.lexsort((-kp, -m, kt))"),
                       ("no completeness", " & (a * m >= b * n_p)", ""),
                       ("upper edge included", "(pt2 < PT2_EDGES[k + 1])", "(pt2 <= PT2_EDGES[k + 1])"),
                       ("binary32 arithmetic", "dtype=np.float32).astype(np.float64)[order]", "dtype=np.float32)[order]"),
                       ("spread divided by n", "/ (self.n - 1) if self.n > 1", "/ self.n if self.n > 1"),
                       ("no N/(N-1)", "Fraction(self.N, self.N - 1) * tot", "tot"),
                       ("L2 limit of eff_T_90", '"92.55"', '"92.54"'), ("a limit off by little", '"0.475", "0.475", "0.475"', '"0.475", "0.476", "0.475"'),
                       ("NaN charge is a charge", "((c < 0.0) | (c > 0.0))", "(c != 0.0)"),
                       ("eta < 3 includes 3", "(pz2 < SINH2_ETA[5] * pt2)", "(pz2 <= SINH2_ETA[5] * pt2)"),
                       ("ids as int64", "    pid = np.asarray(particle_id, dtype=np.uint64)", "    hit_pid = hit_pid.astype(np.int64)\n    pid = np.asarray(particle_id, dtype=np.uint64).astype(np.int64)"),
                       ("double particle id accepted", "if len(pid) > 1 and np.any", "if len(pid) > 10**9 and np.any"),
                       ("L counts particles", "c[f\"L_{s}\"] = int(on.sum())", "c[f\"L_{s}\"] = len(set(loose_p[on].tolist()))"),
                       ("no cut without clean-up", "        return np.flatnonzero(long_enough)", "        return np.arange(len(rank))"),
                       ("mean limit strict", "            return gap >= 0", "            return gap > 0"),
                       ("bound limit strict", "gap * gap >= self.q ** 2 * self.var * self.scale ** 2", "gap * gap > self.q ** 2 * self.var * self.scale ** 2"),
                       ("public weights reach L4", "            if public_weights:", "            if False:"),
                       ("record: equal counts", "gap * gap > metric.q", "gap * gap >= metric.q"), ("record: 1.1", 'Fraction("1.2")', 'Fraction("1.1")'),
                       ("agreement without its limit", "* 100 <= AGREE_PP", "* 100 < AGREE_PP"), ("quantile one rank lower", "// 100) - 1)]", "// 100) - 2)]"),
                       ("record: 1.2 must be exceeded", 'return level > old["level"] or throughput.meets(Fraction("1.2") * exact(old["R"]))',
                        'return level > old["level"] or (throughput.meets(Fraction("1.2") * exact(old["R"])) and throughput.meets(Fraction("1.2000000000000001") * exact(old["R"])))'),
                       ("record: Accuracy at a lower level is none", '        if metric.null or metric.var is None:\n            return False\n        gap',
                        '        if metric.null or metric.var is None or level < old["level"]:\n            return False\n        gap'),
                       ("labels sorted as text", "sorted(pairs)", "sorted(pairs, key=lambda p: str(p[0]))"),
                       ("rule 8: a key twice", ", object_pairs_hook=_unique_keys", ""), ("rule 8: NaN", "parse_constant=_no_constant, ", ""),
                       ("rule 9 and 12: 3.0 is an integer", "return type(x) is int and x >= 0", "return type(x) in (int, float) and x == int(x) and x >= 0"),
                       ("rule 10: two runs are enough", "if len(runs) < 3:", "if len(runs) < 2:"),
                       ("rule 10: equal seeds", " or len(set(seeds)) != len(seeds)", ""), ("rule 10: seeds true or 3.0", "all(type(x) is int for x in seeds)", "all(isinstance(x, (int, float)) for x in seeds)"),
                       ("rule 10: empty list of events", 'any(x["events"] for x', 'any(True for x'),
                       ("rule 10: only events for fitting count", 'any(x["events"] for x', 'any(x["use"] == "fit" and x["events"] for x'),
                       ("rule 10: equal runs need no explanation", "if not isinstance(why, str) or not why.strip():", "if False:"),
                       ("rule 10: equal runs always refused", "if not isinstance(why, str) or not why.strip():", "if True:"),
                       ("rule 11: blank text", "or not st[k].strip()", ""), ("rule 11: 1 is true", 'st.get("no_forbidden_shortcut_was_used") is not True', 'st.get("no_forbidden_shortcut_was_used") != True'),
                       ("rule 12: infinite hours", "0 <= x <= sys.float_info.max", "0 <= x"),
                       ("rule 13: only the start of a text", 'return "EXAMPLE TEXT" in text or "EXAMPLE NAME" in text', 'return \'"EXAMPLE TEXT\' in text or \'"EXAMPLE NAME\' in text'),
                       ("rule 14: test events", "if ids & test:", "if False:"), ("rule 14: validation events", 'if s["use"] == "fit" and ids & val:', "if False:"),
                       ("rule 14: forbidden list of the other data set", "(forbidden or {}).get(name, [])", "sum((forbidden or {}).values(), [])"),
                       ("rule 14: test list for every data set", 'if name == "ttbar_pu200":', "if True:"), ("rule 14: single numbers without limit", "0 <= pair[0] <= pair[1] < 10 ** 7", "(isinstance(e, int) or 0 <= pair[0] <= pair[1] < 10 ** 7)"),
                       ("rule 15: run is not checked", 'or not 0 <= t["run"] < len(s["runs"])', ""), ("rule 15: run may equal the number of runs", '0 <= t["run"] < len(s["runs"])', '0 <= t["run"] <= len(s["runs"])'),
                       ("rule 15: events not checked", 't["events"] != 1000 and not sample_mode', "False")):
        file = [f for f, text in source.items() if a in text]
        assert len(file) == 1, (name, file)
        d = os.path.join(tmp, "planted")
        shutil.rmtree(d, ignore_errors=True)
        os.makedirs(os.path.join(d, "conformance"))
        for f in (*source, "download.py", "split.json"):
            shutil.copy(os.path.join(ROOT, f), d)
        for f in ("run.py", "vectors.json"):
            shutil.copy(os.path.join(ROOT, "conformance", f), os.path.join(d, "conformance"))
        with open(os.path.join(d, file[0]), "w", encoding="utf-8") as f:
            f.write(source[file[0]].replace(a, b))
        r = subprocess.run([sys.executable, os.path.join(d, "conformance", "run.py")], capture_output=True, text=True)
        test(f"planted error is found: {name}", r.returncode == 1 and "DIFFERENT" in r.stdout, r.stdout[-300:] + r.stderr[-300:])
    assert vec["scoring_version"] == S.SCORING_VERSION


if __name__ == "__main__":
    main()
