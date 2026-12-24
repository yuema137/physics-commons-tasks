"""Compute the expected part of every conformance case from its input part, with the reference implementation."""
import json
import os
import sys
import tempfile
from fractions import Fraction

import h5py
import numpy as np

ROOT = os.environ.get("JETSET2_PACKAGE") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
import check  # noqa: E402
import evaluate as E  # noqa: E402
import scoring as S  # noqa: E402

hx = lambda x: None if x is None else float(x).hex()
f32 = lambda v: np.array([float.fromhex(x) if isinstance(x, str) else x for x in v], np.float64).astype(np.float32)
ROWS = (0, 1, 40, 100)                         # rows that the vectors list: all jets, and groups 0, 39 and 99 left out


def scores(c):
    p = f32([x for r in c["p"] for x in r]).reshape(-1, 4)
    return {"S_b": [hx(x) for x in S.score_b(p)], "S_c": [hx(x) for x in S.score_c(p)]}


def probabilities(c):
    why = S.check_probabilities(f32(c["p"]).reshape(1, 4))
    return {"accepted": why is None, "rule": None if why is None else "2.8" if "sum" in why else "2.7"}


def codes(c):
    j = c["jets"]
    r = S.jet_codes(c["process"], f32([x[0] for x in j]), f32([x[1] for x in j]), np.array([x[2] for x in j]),
                    np.array([x[3] for x in j], np.int64), np.array([x[4] for x in j]))
    return {"bin": r["bin"].tolist(), "spectrum": r["spec"].tolist(), "group": r["group"].tolist(), "half": (r["flags"] & 1).tolist(),
            "run": (r["flags"] >> 1).tolist()}


def weights(c):
    h = np.zeros((6, S.NSPEC), np.int64)
    for f, k, n in c["counts"]:
        h[f, k] = n
    w = S.integer_weights(h)
    return {"weights": [[f, k, int(w[f, k])] for f, k, n in c["counts"]]}


def counting(c):
    n = len(c["jets"])
    s = np.array([float.fromhex(x[0]) for x in c["jets"]])
    fl, g, w = (np.array([x[i] for x in c["jets"]]) for i in (1, 2, 3))
    k = S.Counter(1, weighted=True)
    k.add(s, fl.astype(np.uint8), np.zeros(n, np.uint8), g.astype(np.uint8), w)
    k.finish()
    out = {}
    for name, wt in (("nat", False), ("com", True)):
        a, tot = S.e_counts(k, [0], np.tile([c["targets"][name]], (101, 1)), wt)
        out[name] = {"A": [a[r].tolist() for r in ROWS], "W": [int(tot[r]) for r in ROWS]}
    out["cuts"] = [None if (x := S.efficiency_cut(k, S.B, [0], [q], L=1)) is None else hx(x[0].view(np.float64)[0]) for q in c["percents"]]
    k.close()
    return out


def quantiles(c):
    return {"t95": [hx(S.t95(float.fromhex(x))) for x in c["nu"]], "z": [hx(S.z_bonferroni(m)) for m in c["m"]]}


def bounds(c):
    v = [float.fromhex(x) for x in c["values"]]
    stat = S.jackknife([0.0] + [float.fromhex(x) for x in c["leave_out"]])
    n = c["n"]
    lb, sig, nu = S.lower_bound(float.fromhex(c["mean"]), stat, S.spread(v), n, len(v) - 1 if n == 1 else None)
    return {"sigma_stat": hx(stat), "s": hx(S.spread(v)), "sigma": hx(sig), "nu": hx(nu), "lower_bound": hx(lb)}


def calibration(c):
    p = f32([x for j in c["jets"] for x in j[0]]).reshape(-1, 4)
    y, g = (np.array([j[i] for j in c["jets"]]) for i in (1, 2))
    r = S.calibrate(lambda: iter([(p, y, g, g % 2)]))
    return {"result": None if r is None else {k: hx(v) if isinstance(v, float) else [[hx(a) for a in t] for t in v] if k == "constants" else [hx(v[i]) for i in ROWS]
                                              for k, v in r.items() if c.get("ece", True) or not k.startswith("ece")}}


def merging(c):
    if "good_sets" in c:
        return {"groups": S.merge_bins(list(range(c["bins"])), lambda b: list(b) in c["good_sets"])}
    good = lambda b: sum(c["signal"][i] for i in b) >= S.MIN_SIG and all(sum(t[i] for i in b) >= S.MIN_BG for t in c["tagged"])
    return {"groups": S.merge_bins(list(range(len(c["signal"]))), good)}


def rows(x):
    """[value for all jets, value for even left-out groups, value for odd ones] -> 101 values."""
    return [x[0]] + [x[1], x[2]] * 50


def expand(r):
    out = {"E": {}, "R": {}, "fixed": {}, "calibration": None}
    for reg, d in r["E"].items():
        out["E"][reg] = {sp: None if v is None else {"A": rows([[a, a] for a in v["A"]]), "W": rows(v["W"])} for sp, v in d.items()}
    for k, v in r["K"].items():
        out["R"][k] = {"K": rows(v), "N": [1] * 101, "S": [1] * 101}
    if r["nll"]:
        out["calibration"] = {"nll_after": rows([float.fromhex(x) for x in r["nll"]])}
    return out


def verdict(c):
    ref = {"guards": c["guards"], "taggers": {t: expand(x) for t, x in c["reference"].items()}}
    v = check.verdict(ref, [expand(x) for x in c["seeds"]], [expand(x) for x in c["small"]], c["networks"], c["outside"],
                      None if c["record"] is None else Fraction(float.fromhex(c["record"])))
    return {"milestone": v["milestone"], "mode": v["mode"], "score": hx(v["score"]), "lower_bound": hx(v["lower_bound"]),
            "improves_record": v["improves_record"], "m": v["m"], "guards": [[g["id"], g["level"], g["passed"]] for g in v["guards"]],
            "conditions": [[x["level"], x["passed"]] for x in v["conditions"]]}


def manifest(c):
    try:
        check.check_manifest(c["manifest"], c["sample"])
        return {"accepted": True, "rule": None}
    except check.Refused as e:
        return {"accepted": False, "rule": e.rule}


def submission(c):
    """Builds the described directory and applies all refusal rules."""
    index = {"test": [{"name": n, "process": p, "rows": r} for n, p, r in c["test_files"]]}
    with tempfile.TemporaryDirectory() as d:
        for path, x in c["tree"].items():
            full = os.path.join(d, path)
            os.makedirs(full if x == "directory" else os.path.dirname(full), exist_ok=True)
            if isinstance(x, dict):
                with h5py.File(full, "w") as f:
                    for k, (typ, v, *store) in x.items():
                        if store == ["badsum"]:                      # one chunk with Fletcher-32; the last stored byte belongs to the checksum
                            ds = f.create_dataset(k, data=f32(v).astype(typ), chunks=(len(v),), fletcher32=True)
                            raw = bytearray(ds.id.read_direct_chunk((0,))[1])
                            raw[-1] ^= 1
                            ds.id.write_direct_chunk((0,), bytes(raw))
                            continue
                        opt = {"gzip": {"compression": "gzip", "shuffle": True, "fletcher32": True}, "lzf": {"compression": "lzf"}}.get(*store) if store else {}
                        f.create_dataset(k, data=f32(v).astype(typ), **opt)
            elif x.startswith("link:"):
                os.symlink(os.path.join(d, x[5:]), full)
            elif x != "directory":
                with open(full, "w") as f:
                    f.write(x)
        for path in c["halve"]:                                       # keep the first half of the bytes
            os.truncate(os.path.join(d, path), os.path.getsize(os.path.join(d, path)) // 2)
        man = c["manifest"]
        if isinstance(man, dict):
            man = {**man, "files": {f: check.sha256(os.path.join(d, f)) for f in sorted(check.list_files(d)[0])}}
            for k, v in c["change_files"].items():
                man["files"].pop(k, None) if v is None else man["files"].__setitem__(k, v)
            if not os.path.isdir(os.path.join(d, "manifest.json")):
                json.dump(man, open(os.path.join(d, "manifest.json"), "w"))
        elif man is not None:
            open(os.path.join(d, "manifest.json"), "w", encoding="utf-8", newline="").write(man)
        try:
            return {"accepted": True, "rule": None, "equal_runs": check.check_directory(d, index, False)[3]}
        except check.Refused as e:
            return {"accepted": False, "rule": e.rule, "equal_runs": None}


def dataset(c):
    """End to end on a small set of jets: weights, targets, E, rejections, calibration, guards."""
    jets = {}
    for p, j in c["jets"].items():
        a = S.jet_codes(p, f32([x[0] for x in j]), f32([x[1] for x in j]), np.array([x[2] for x in j]), np.array([x[3] for x in j], np.int64),
                        np.array([x[4] for x in j]))
        jets[p] = (a, {t: f32([y for x in j for y in x[5][i]]).reshape(-1, 4) for i, t in enumerate(("TN25", "candidate"))})
    w = {}
    for r, b in S.REGION_BINS.items():
        a = jets[S.REGIONS[r][0]][0]
        i, h = np.isin(a["bin"], b), np.zeros((6, S.NSPEC), np.int64)
        np.add.at(h, (a["flav"][i], a["spec"][i]), 1)
        w[r] = S.integer_weights(h)
    get = lambda p: [(p, jets[p][0])]
    t = E.evaluate(get, lambda p: jets[p][1]["TN25"], w, processes=list(jets))
    x = E.evaluate(get, lambda p: jets[p][1]["candidate"], w, targets=t["targets"], processes=list(jets))
    out = {"weight_sum": {r: int(v.sum()) for r, v in w.items()}, "targets": {}, "E": {}, "K": {}}
    for r, d in t["targets"].items():
        for sp, v in d.items():
            out["targets"][f"{r}:{sp}"] = None if v is None else [v[k] for k in ROWS]
    for name, y in (("TN25", t), ("candidate", x)):
        out["E"][name] = {f"{r}:{sp}": None if v is None else {"A": [v["A"][k] for k in ROWS], "W": [v["W"][k] for k in ROWS]} for r, d in y["E"].items() for sp, v in d.items()}
        out["K"][name] = {k: None if v is None else [v["K"][0], v["N"][0]] for k, v in y["R"].items()}
        out.setdefault("fixed", {})[name] = {b: {k: [*v["tagged"], v["all"]] for k, v in d.items()} for b, d in y["fixed"].items()}
        cal = E.calibration(get, lambda p: jets[p][1][name])
        out.setdefault("calibration", {})[name] = None if cal is None else {k: ([hx(v[j]) for j in ROWS] if isinstance(v, list) else hx(v)) for k, v in cal.items() if k != "constants"}
    return out


KINDS = {k: globals()[k] for k in ("scores", "probabilities", "codes", "weights", "counting", "quantiles", "bounds", "calibration", "merging", "verdict", "manifest", "submission", "dataset")}
