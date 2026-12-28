"""Run check.py on all conformance cases.  Usage: python conformance/run.py   (exit code 0 if all conform)"""
import csv
import importlib.util
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


check = load(os.path.join(HERE, "..", "check.py"), "check")
compare = load(os.path.join(HERE, "compare.py"), "compare")


def read_case(folder):
    with open(os.path.join(folder, "case.json")) as f:
        man = json.load(f)
    with open(os.path.join(folder, "events.csv"), newline="") as f:
        rows = list(csv.reader(f))
    head, body = rows[0], rows[1:]
    col = {h: [r[i] for r in body] for i, h in enumerate(head)}
    truth = [np.array(col[k], dtype=int).astype(np.uint8) for k in ("y", "content", "tracks")]
    groups = [[np.array([float.fromhex(v) for v in col[h]]) for h in head if h[0] == g and h[1:].isdigit()] for g in "SRTU"]
    return truth, groups, man


def load_json(*path):
    with open(os.path.join(HERE, *path), encoding="utf-8") as f:
        return json.load(f)


def evaluate(truth, groups, man):
    """The report of check.py for a case, in the form it has in a report file."""
    try:
        for g, tag in zip(groups, "SRTU"):
            for k, q in enumerate(g):
                check.check_values(f"{tag}{k + 1}", len(q), np.arange(len(q)), q)
        return json.loads(json.dumps(check.evaluate(*truth, *groups[:3], man, groups[3], man.get("reference_seeds", ()), man.get("single_seeds", ()),
                                                    man.get("published_standard", True))))
    except check.Undecided:
        return {"status": "undecided"}
    except check.Refused:
        return {"status": "refused"}


class Stop(Exception):
    pass


def main(stop=False):
    """stop: raise Stop at the first failure (for tests/mutation.py)."""
    failed = 0

    def result(name, bad):
        nonlocal failed
        print(f"{'ok  ' if not bad else 'FAIL'} {name}" + "".join("\n     " + str(b) for b in bad[:10]))
        failed += bool(bad)
        if stop and bad:
            raise Stop(name)

    for name in sorted(os.listdir(os.path.join(HERE, "cases"))):
        truth, groups, man = read_case(os.path.join(HERE, "cases", name))
        result(name, compare.differences(evaluate(truth, groups, man), load_json("cases", name, "expected.json")))
    v = load_json("manifests.json")
    truth, groups, man = read_case(os.path.join(HERE, "cases", v["case"]))
    bad = []
    for x in v["variants"]:
        got = evaluate(truth, groups, {**man, **x["change"]})
        if got["status"] != "scored" or got["milestone"] != x["milestone"] or ("refcheck.pass" in got) != x["refcheck"]:
            bad.append(f"{x['change']}: {got.get('milestone')}, expected {x['milestone']}")
    result("manifests.json", bad)
    with open(os.path.join(HERE, "strata.csv"), newline="") as f:
        rows = list(csv.reader(f))[1:]
    v = np.array([[float.fromhex(x) for x in r[:31]] for r in rows])
    c, t = check.strata(v[:, :10], v[:, 10:20], v[:, 20:30], v[:, 30])
    result("strata.csv", [i for i, r in enumerate(rows) if (int(r[31]), int(r[32])) != (c[i], t[i])])
    with open(os.path.join(HERE, "t_quantile.csv"), newline="") as f:
        rows = list(csv.reader(f))[1:]
    result("t_quantile.csv", [r for r in rows if abs(check.t95(float.fromhex(r[0])) / float.fromhex(r[1]) - 1) > 1e-12])
    base = os.path.join(HERE, "folders")
    bad = []
    for name, x in load_json("folders", "expected.json").items():
        _, rep = check.score_folder(os.path.join(base, name), os.path.join(base, x["truth"]))
        if rep["status"] != x["status"] or rep.get("warnings") != x.get("warnings"):
            bad.append(f"{name}: {rep['status']} {rep.get('warnings')}, expected {x}")
    result("folders", bad)
    v = load_json("rerun.json")
    truth, groups, man = read_case(os.path.join(HERE, "cases", v["case"]))
    a, bad = groups[0][int(v["file"][1:]) - 1], []
    for x in v["variants"]:
        b = a.copy()
        for i, new in x["changes"]:
            b[i] = float.fromhex(new)
        try:
            *got, ok = check.rerun_change(a, b, truth[0])
        except check.Undecided:
            got, ok = None, "undecided"
        if ok != x["pass"] or got and any(abs(g - float.fromhex(x[k])) > 1e-11 for g, k in zip(got, ("rms", "max", "eps_change"))):
            bad.append(f"{x['name']}: {ok} {got}, expected {x}")
    result("rerun.json", bad)
    bad = []
    for sub, again, want in load_json("folders", "rerun.json"):
        rep = check.compare_rerun(os.path.join(base, sub), os.path.join(base, again), os.path.join(base, "truth.parquet"))
        if rep["rerun.status"] != want:
            bad.append(f"{sub}, {again}: {rep['rerun.status']} ({rep['rerun.message']}), expected {want}")
    result("reruns of folders", bad)
    print("all conform" if not failed else f"{failed} failed")
    return bool(failed)


if __name__ == "__main__":
    sys.exit(main())
