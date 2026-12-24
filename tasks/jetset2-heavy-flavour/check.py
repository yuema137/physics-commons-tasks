"""Checker for the JetSet2 heavy-flavour task (SCORING.md, task version 1.1).

  python check.py --reference WORK --submission DIR [--verification 0|1|2] [--preview DIR] [--stress DIR] [--record E] [--report out.json]

The last line of the output is one JSON object. Exit code: 0 scored, 1 refused, 2 wrong call, no reference or no verdict."""
import argparse
import datetime
import hashlib
import json
import math
import os
import re
import stat
import sys
from fractions import Fraction

import h5py
import numpy as np

import evaluate as E
import reference as REF
import scoring as S

NAMES = ("p_b", "p_c", "p_light", "p_tau")
GRADE = {0: "Self-reported", 1: "Inference-verified", 2: "Reproduced"}
HERE = os.path.dirname(os.path.abspath(__file__))


class Refused(Exception):
    """rule: number in SCORING.md, for example "2.7" (section 2, rule 7) or "11.5"."""

    def __init__(self, rule, why):
        super().__init__(f"{why} (rule {rule})")
        self.rule = rule


# ---------------------------------------------------------------- format

PLACEHOLDERS = {"todo", "tbd", "tba", "fixme", "xxx", "?", "-", "--", "...", "n/a", "na", "placeholder", "text", "name", "date", "your name", "yyyy-mm-dd"}
RUN_DIR = r"(seed|small)_[1-9][0-9]*"
PROCESS_NAMES = r"(ttbar|zprime|qcd|vhbb|vhcc|vhtautau|gammatautau)"
BLANKS = " \t\n\r\v\f"


def lower(x):
    """Lower case of the letters A to Z only."""
    return "".join(chr(ord(c) + 32) if "A" <= c <= "Z" else c for c in x)


def text(x, rule, what):
    """Section 11: real text, not blank and not template text."""
    if not isinstance(x, str) or not x.strip(BLANKS):
        raise Refused(rule, f"{what} is missing, blank or not text")
    s = lower(x.strip(BLANKS))
    if s in PLACEHOLDERS or s.startswith(("todo", "fill in")) or re.search(r"<[a-z][^<>]*>", s):
        raise Refused(rule, f"{what} still holds template text: {x.strip(BLANKS)[:60]!r}")


def integer(x, low, high=None):
    return isinstance(x, int) and not isinstance(x, bool) and x >= low and (high is None or x <= high)


def real_date(x):
    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", x):
        return False
    try:
        datetime.date.fromisoformat(x)
        return True
    except ValueError:
        return False


def is_test_file(name):
    """Section 11, rule 4. name: lower case."""
    s = name.replace("\\", "/")
    last = re.sub(r"\.(h5|hdf5)$", "", s.split("/")[-1])
    return "output_test" in s or re.search(r"(^|/)test/", s) is not None or re.fullmatch(r"(test_)?" + PROCESS_NAMES + "_[0-9]+", last) is not None


TYPES = {"files": dict, "training_files": list, "training_residues": list, "input_fields": dict, "test_evaluations": int, "outside_material": list,
         "networks": int, "statement": dict}


def check_manifest(m, sample=False, whitelist=None, train=None):
    """Section 11 of SCORING.md, rules in their order. train: names of the released training files. Returns a list of warnings."""
    wl = whitelist or json.load(open(os.path.join(HERE, "whitelist.json")))
    if not isinstance(m, dict):
        raise Refused("11.1", "manifest.json is not an object")
    for k, t in TYPES.items():
        if k not in m:
            raise Refused("11.1", f"manifest.json: '{k}' is missing")
        if not isinstance(m[k], t) or (t is int and isinstance(m[k], bool)):
            raise Refused("11.1", f"manifest.json: '{k}' must be " + {dict: "an object", list: "a list", int: "an integer"}[t])
    if not m["files"]:
        raise Refused("11.2", "'files' is empty; make_manifest.py writes it")
    for k, v in m["files"].items():
        if not isinstance(v, str) or not re.fullmatch(r"[0-9a-f]{64}", v):
            raise Refused("11.2", f"files: the SHA-256 of {k} is not 64 lower-case hexadecimal digits")
    if not m["training_files"]:
        raise Refused("11.3", "training_files must hold at least one file")
    for f in m["training_files"]:
        text(f, "11.3", "an entry of training_files")
    for f in m["training_files"]:
        s = lower(f)
        if is_test_file(s):
            raise Refused("11.4", f"a test file is listed as training data: {f}")
        if re.search(r"jetset[ _-]?v?1(?![0-9a-z_])|qg8w\.to8p|mc-flavtag", s):
            raise Refused("11.4", f"JetSet v1 is listed as training data: {f}")
    if not m["training_residues"] or not all(integer(r, 0, 9) for r in m["training_residues"]):
        raise Refused("11.5", "training_residues must hold at least one entry, all integers from 0 to 9")
    if 9 in m["training_residues"]:
        raise Refused("11.5", "test events (residue 9) are listed as training data")
    for obj, fields in m["input_fields"].items():
        if obj not in wl:
            raise Refused("11.6", f"input fields that are not allowed: dataset {obj}")
        if not isinstance(fields, list):
            raise Refused("11.6", f"input_fields: {obj} is not a list")
        bad = [f for f in fields if f not in wl[obj]]
        if bad:
            raise Refused("11.6", f"input fields that are not allowed: {obj}: {', '.join(map(str, bad))}")
    if not any(m["input_fields"].values()):
        raise Refused("11.6", "input_fields names no field")
    if m["test_evaluations"] < 0:
        raise Refused("11.7", "test_evaluations is negative")
    if m["networks"] < 1:
        raise Refused("11.7", "networks must be at least 1")
    for x in m["outside_material"]:
        text(x, "11.8", "an entry of outside_material")
    st = m["statement"]
    for k in ("tried", "outside_material", "artefact_checks", "signed_by", "date"):
        text(st.get(k), "11.9", f"the signed statement: '{k}'")
    if not real_date(st["date"]):
        raise Refused("11.9", "the signed statement: 'date' must be a real date of the form 2026-12-31")
    if st.get("no_forbidden_shortcut") is not True:
        raise Refused("11.9", "the signed statement does not confirm that no forbidden shortcut was used")
    if lower(st["signed_by"].strip(BLANKS)) == "package example" and not sample:
        raise Refused("11.10", "the signed statement is the one of the package example")
    if "equal_runs_explained" in m:
        text(m["equal_runs_explained"], "11.11", "equal_runs_explained")
    warn = []
    if 8 in m["training_residues"]:
        warn.append("validation events (residue 8) were used for fitting")
    if train is not None:
        known = {t.split("/")[-1] for t in train}
        other = [f for f in m["training_files"] if f.replace("\\", "/").split("/")[-1] not in known]
        if other:
            warn.append(f"{len(other)} training files are not in the released training set, first {other[0]}; check the name, and declare outside data")
    for k in ("cost", "training"):
        if k not in m:
            warn.append(f"manifest.json: '{k}' (metrics M10 and M11) is not given")
    return warn


def list_files(sub):
    """All files of a submission except manifest.json, as paths with '/', all directories, and all links and special files. Links are not followed."""
    files, dirs, odd = set(), set(), set()
    for root, ds, fs in os.walk(sub, followlinks=False):
        rel = os.path.relpath(root, sub).replace(os.sep, "/")
        pre = "" if rel == "." else rel + "/"
        for n in ds + fs:
            mode = os.lstat(os.path.join(root, n)).st_mode
            (files if stat.S_ISREG(mode) else dirs if stat.S_ISDIR(mode) else odd).add(pre + n)
    return files - {"manifest.json"}, dirs, odd


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check_tree(sub, man, index):
    """Section 2, rules 2 to 5. Returns the seed and small directories."""
    files, dirs, odd = list_files(sub)
    if odd:
        raise Refused("2.2", f"{min(odd)} is a link or a special file; links are not followed")
    test = {os.path.basename(e["name"]): e["process"] for e in index["test"]}
    for d in sorted(dirs):
        if d != "model" and not d.startswith("model/") and not re.fullmatch(RUN_DIR, d):
            raise Refused("2.2", f"{d} is a directory that does not belong in a submission" + (" (a file is expected there)" if d.split("/")[-1] in test else ""))
    for f in sorted(files):
        top, _, rest = f.partition("/")
        if top == "model" and rest:
            continue
        if not rest or rest not in test:
            raise Refused("2.2", f"unexpected file name {f}" + (" (a directory is expected there)" if f == "model" or re.fullmatch(RUN_DIR, f) else ""))
    runs = {k: [os.path.join(sub, d) for d in sorted((d for d in dirs if re.fullmatch(k + "_[0-9]+", d)), key=lambda d: int(d.split("_")[1]))] for k in ("seed", "small")}
    if not runs["seed"]:
        raise Refused("2.3", "no prediction directory seed_1")
    for kind, ds in runs.items():
        for d in ds:
            b = os.path.basename(d)
            miss = [n for n, p in test.items() if (kind == "seed" or p == "ttbar") and f"{b}/{n}" not in files]
            if miss:
                raise Refused("2.3", f"{b}: {len(miss)} prediction files are missing, first {min(miss)}")
    if files != set(man["files"]):
        extra, gone = sorted(files - set(man["files"])), sorted(set(man["files"]) - files)
        raise Refused("2.4", f"the list 'files' of the manifest does not match the directory: {f'{extra[0]} is not listed' if extra else f'{gone[0]} does not exist'}")
    for f in sorted(files):
        try:
            h = sha256(os.path.join(sub, f))
        except OSError as e:
            raise Refused("2.5", f"{f}: cannot be read ({e.strerror})") from None
        if h != man["files"][f]:
            raise Refused("2.5", f"{f}: the SHA-256 differs from the manifest")
    return runs["seed"], runs["small"]


def check_file(path, rows, what):
    """Section 2, rules 6 to 8, for one file. Returns the smallest and largest S_b and a digest of the values."""
    lo = hi = worst = None
    dig = [hashlib.sha256() for _ in NAMES]
    try:
        with h5py.File(path, "r") as f:
            if set(f) != set(NAMES):
                raise Refused("2.6", f"{what}: the arrays must be named {', '.join(NAMES)}")
            for k in NAMES:
                if not isinstance(f.get(k, getlink=True), h5py.HardLink) or not isinstance(f[k], h5py.Dataset) or f[k].is_virtual or f[k].external:
                    raise Refused("2.6", f"{what}: {k} is not an array stored in this file")
                if f[k].dtype != np.dtype("<f4"):
                    raise Refused("2.6", f"{what}: {k} is not a float32 array")
                if f[k].shape != (rows,):
                    raise Refused("2.6", f"{what}: {k} has shape {f[k].shape}, expected ({rows},)")
                plist = f[k].id.get_create_plist()
                if {plist.get_filter(i)[0] for i in range(plist.get_nfilters())} - {h5py.h5z.FILTER_DEFLATE, h5py.h5z.FILTER_SHUFFLE, h5py.h5z.FILTER_FLETCHER32}:
                    raise Refused("2.6", f"{what}: {k} uses a filter other than gzip, shuffle and Fletcher-32")
            for a in range(0, rows, REF.BLOCK):
                p = np.stack([f[k][a:a + REF.BLOCK] for k in NAMES], 1)
                why = S.check_probabilities(p)
                if why:
                    e = Refused("2.8" if "sum" in why else "2.7", f"{what}: {why}")
                    if worst is None or e.rule < worst.rule:
                        worst = e
                    continue
                for i, d in enumerate(dig):
                    d.update(p[:, i].tobytes())
                b = S.bits(S.score_b(p))
                if len(b):
                    lo = b.min() if lo is None else min(lo, b.min())
                    hi = b.max() if hi is None else max(hi, b.max())
    except (OSError, RuntimeError, KeyError, ValueError, TypeError) as e:
        raise Refused("2.6", f"{what}: damaged or not a readable HDF5 file ({type(e).__name__})") from None
    if worst:
        raise worst
    return lo, hi, "".join(d.hexdigest() for d in dig)


def check_files(d, index, processes=None):
    """All prediction files of one run. processes: files of other processes may be missing. Returns {file name: digest of the values}."""
    b, lo, hi, dig, bad = os.path.basename(d), [], [], {}, []
    for e in index["test"]:
        n = os.path.basename(e["name"])
        path = os.path.join(d, n)
        if not os.path.exists(path) and processes is not None and e["process"] not in processes:
            continue
        if not os.path.isfile(path):
            raise Refused("2.3", f"{b}: {n} is missing or not a file")
        try:
            x, y, dig[n] = check_file(path, e["rows"], f"{b}/{n}")
        except Refused as r:
            bad.append(r)
            continue
        if x is not None:
            lo.append(x)
            hi.append(y)
    if bad:
        raise min(bad, key=lambda r: int(r.rule.split(".")[1]))
    if lo and min(lo) == max(hi):
        raise Refused("2.9", f"{b}: all scores are equal")
    return dig


def equal_runs(digests):
    """digests: {run: {file: digest}}. Pairs of runs that hold the same values in at least one file."""
    names = list(digests)
    return [(a, b, n) for i, a in enumerate(names) for b in names[i + 1:]
            for n in sorted(set(digests[a]) & set(digests[b])) if digests[a][n] == digests[b][n]]


def check_runs(seeds, small, index, man):
    """Rules 6 to 10 for all runs. Returns the warnings."""
    dig, bad = {}, []
    for d in seeds + small:
        try:
            dig[os.path.basename(d)] = check_files(d, index, ["ttbar"] if d in small else None)
        except Refused as r:
            bad.append(r)
    if bad:
        raise min(bad, key=lambda r: int(r.rule.split(".")[1]))
    same = equal_runs(dig)
    if not same:
        return []
    a, b, n = same[0]
    if "equal_runs_explained" not in man:
        raise Refused("2.10", f"{a} and {b} hold the same predictions in {n}; if this is intended, explain it in 'equal_runs_explained'")
    pairs = sorted({f"{x} = {y}" for x, y, _ in same})
    return [f"runs with equal predictions ({', '.join(pairs)}). Explanation given: {man['equal_runs_explained'].strip()}"]


def no_constant(x):
    raise ValueError(x)


def read_manifest(path):
    """Strict JSON in UTF-8 without byte-order mark. NaN and Infinity are not JSON."""
    if os.path.islink(path) or not os.path.isfile(path):
        raise Refused("2.1", "manifest.json is missing or not a file")
    try:
        with open(path, "rb") as f:
            raw = f.read()
        if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
            raise ValueError("it is in UTF-16; save it as UTF-8")
        if raw[:3] == b"\xef\xbb\xbf":
            raise ValueError("it begins with a byte-order mark; save it as UTF-8 without one")
        return json.loads(raw.decode("utf-8"), parse_constant=no_constant)
    except (OSError, ValueError, RecursionError) as e:
        raise Refused("11.1", f"manifest.json is not valid JSON: {e}") from None


def check_directory(sub, index, sample):
    """All refusal rules. Returns the manifest, the seed and small directories, whether runs are equal, and the warnings."""
    man = read_manifest(os.path.join(sub, "manifest.json"))
    warn = check_manifest(man, sample, train=[e["name"] for e in index.get("train", [])] or None)
    seeds, small = check_tree(sub, man, index)
    equal = check_runs(seeds, small, index, man)
    return man, seeds, small, bool(equal), warn + equal


WINDOW, MIN_JETS = 100_000, 100


def auc(s, sig):
    """Probability that a signal jet has a higher value than another jet; equal values count one half."""
    a, b = s[sig], np.sort(s[~sig])
    return float((np.searchsorted(b, a, "left") + np.searchsorted(b, a, "right")).sum()) / (2.0 * len(a) * len(b))


def order_warnings(work, index, dirs):
    """Section 10: finds rows or columns in a wrong order. In the first and the last 100,000 rows of each file, each p_k must separate its class."""
    gn2, out = REF.released(work, "GN2"), []
    for e in index["test"]:
        name, n = os.path.basename(e["name"]), e["rows"]
        parts = [x for x in REF.block_list({"test": [e]})]
        for lo, hi in {(0, min(WINDOW, n)), (max(n - WINDOW, 0), n)}:
            flav, ref = [], []
            for _, a, b in parts:
                if a < hi and b > lo:
                    q = slice(max(lo - a, 0), min(hi, b) - a)
                    with np.load(REF.path(work, e, a)) as z:
                        flav.append(z["flav"][q])
                    ref.append(gn2((e, a, b))[q])
            flav, ref = np.concatenate(flav), np.concatenate(ref)
            use = flav != S.NONE
            y = S.LAB[flav[use]]
            for d in dirs:
                path = os.path.join(d, name)
                if not os.path.exists(path):
                    continue
                with h5py.File(path, "r") as f:
                    p = np.stack([f[k][lo:hi] for k in NAMES], 1)[use]
                for k in range(4):
                    sig = y == k
                    if min(sig.sum(), (~sig).sum()) >= MIN_JETS:
                        x, g = auc(p[:, k], sig), auc(ref[use][:, k], sig)
                        if x < 0.6 or x < g - 0.2:
                            out.append(f"{os.path.basename(d)}/{name}, rows {lo} to {hi}: {NAMES[k]} separates its class with an AUC of {x:.3f} (GN2: {g:.3f}); "
                                       "check row order and column order")
    return sorted(out)


def predictions(d):
    def load(key):
        e, a, b = key
        with h5py.File(os.path.join(d, os.path.basename(e["name"])), "r") as f:
            return np.stack([f[k][a:b] for k in NAMES], 1)
    return load


# ---------------------------------------------------------------- verdict (pure function of the counts)

def e_values(res, region, sp):
    """E for all 101 rows, or None."""
    x = (res["E"].get(region) or {}).get(sp)
    return None if x is None else [min(p) / w for p, w in zip(x["A"], x["W"])]


def e_exact(res, region, sp):
    x = (res["E"].get(region) or {}).get(sp)
    return None if x is None else [Fraction(int(min(p)), int(w)) for p, w in zip(x["A"], x["W"])]


def verdict(ref, seeds, small=(), networks=1, outside=False, record=None):
    """seeds, small: results of evaluate(); seeds with 'calibration'. record: Fraction. Returns the levels and all intermediate values."""
    T = ref["taggers"]
    n = len(seeds)
    mode = "seeds" if n >= 3 else "single training" if len(small) >= 3 else "too few runs"
    out = {"mode": mode, "seeds": n, "small_runs": len(small), "E": {}, "guards": [], "conditions": []}
    cond = lambda level, text, ok: out["conditions"].append({"level": level, "text": text, "passed": bool(ok)})
    for r in S.REGIONS:
        for sp in ("nat", "com"):
            v = [e_values(x, r, sp) for x in seeds]
            if any(x is None for x in v) or e_values(T["TN25"], r, sp) is None:
                continue
            mean = [math.fsum(c) / n for c in zip(*v)]
            stat = S.jackknife(mean)
            sm = [e_values(x, "M", sp) for x in small]                                # small runs: always region M
            lb = sig = nu = s = None
            if mode == "seeds":
                s = S.spread([x[0] for x in v])
                lb, sig, nu = S.lower_bound(mean[0], stat, s, n)
            elif mode == "single training":
                s = S.spread([x[0] for x in sm])
                lb, sig, nu = S.lower_bound(mean[0], stat, s, 1, len(small) - 1)
            out["E"][f"{r}:{sp}"] = {"per_seed": [x[0] for x in v], "mean": mean[0], "sigma_stat": stat, "seed_spread": s, "sigma": sig,
                                     "nu": None if nu is None or math.isinf(nu) else nu, "lower_bound": lb,
                                     "TN25": e_values(T["TN25"], r, sp)[0], "GN3": e_values(T["GN3"], r, sp)[0]}
    eM = [out["E"].get("M:nat"), out["E"].get("M:com")]
    if None in eM:
        raise Refused("region M holds no b-jets, or no light jets")
    out["score"] = min(e["mean"] for e in eM)
    exact = min(sum(e_exact(x, "M", sp)[0] for x in seeds) / n for sp in ("nat", "com"))
    out["score_exact"] = f"{exact.numerator}/{exact.denominator}"
    out["lower_bound"] = None if eM[0]["lower_bound"] is None else min(e["lower_bound"] for e in eM)

    def reaches(region, limit, limit_mp, strict=False):
        """Lower bound of E >= limit (strict: >) on both spectra (section 9)."""
        good = True
        for sp in ("nat", "com"):
            e = out["E"].get(f"{region}:{sp}")
            if e is None or e["lower_bound"] is None:
                return False
            d = e["lower_bound"] - limit(e)
            if abs(d) < S.BAND:
                sm = [e_exact(x, "M", sp) for x in small]
                top = max(e_exact(T[t], region, sp)[0] for t in ("TN25", "GN3"))
                good &= S.exact_reaches([e_exact(x, region, sp) for x in seeds], [x[0] for x in sm], mode, lambda mp: limit_mp(mp, top), strict=strict)
            else:
                good &= d > 0
        return bool(good)

    # guards
    m = len(ref["guards"]) + 1
    z = S.z_bonferroni(m)
    out["m"], out["z"] = m, z
    ok = {"L2": True, "L3": True}

    def guard(gid, level, limit, refname, r, runs, exact=None):
        """r: 101 ratios of the mean over the runs. runs: the ratio of each run in row 0, reported only. exact: r as Fractions; the fitted
        calibration has none and must stay below its limit. The margin uses the jackknife error only, never the scatter of the runs."""
        sig = S.jackknife(r)
        if exact:
            d = r[0] + z * sig - limit
            lim = Fraction(str(limit))
            passed = d > 0 if abs(d) >= S.BAND else S.exact_reaches([exact], [], "one run", lambda mp: mp.mpf(lim.numerator) / lim.denominator, m, True)
            passed = passed and exact[0] >= lim - Fraction(1, 20)
        else:
            passed = r[0] - z * sig <= limit + S.BAND and r[0] <= limit + 0.02 + S.BAND
        out["guards"].append({"id": gid, "level": level, "ratio": r[0], "limit": limit, "sigma": sig, "run_scatter": S.spread(runs) if n > 1 else None,
                              "reference": refname, "passed": bool(passed)})
        ok[level] &= bool(passed)

    for g in ref["guards"]:
        for level, limit, name in (("L2", 0.90, "TN25"), ("L3", 0.95, g["better"])):
            K = [int(k) for k in T[name]["R"][g["id"]]["K"]]
            X = [[max(int(k), 1) for k in x["R"][g["id"]]["K"]] for x in seeds]
            exact = [Fraction(n * k, sum(c)) for k, c in zip(K, zip(*X))]
            guard(g["id"], level, limit, name, [float(x) for x in exact], [K[0] / x[0] for x in X], exact)
    if T["TN25"]["calibration"]:
        q = T["TN25"]["calibration"]["nll_after"]
        c = [x["calibration"]["nll_after"] for x in seeds]
        for level in ("L2", "L3"):
            guard("calibration", level, 1.02, "TN25", [math.fsum(v) / n / b for v, b in zip(zip(*c), q)], [x[0] / q[0] for x in c])

    # levels; L1 and L2 are exact integer comparisons
    A = {sp: [min(x["E"]["M"][sp]["A"][0]) for x in seeds] for sp in ("nat", "com")}
    W = {sp: seeds[0]["E"]["M"][sp]["W"][0] for sp in ("nat", "com")}
    l1 = sum(A["nat"]) >= n * min(T["GN2"]["E"]["M"]["nat"]["A"][0])
    cond("L1", "mean E_nat >= E_nat of GN2v01", l1)
    e2 = all(200 * sum(A[sp]) >= 153 * n * W[sp] for sp in A)
    cond("L2", "mean E_nat and mean E_com >= 0.765", e2)
    cond("L2", "all guards at 0.90 of TN25-86M, calibration at 1.02", ok["L2"])
    lb = out["lower_bound"]
    e3 = reaches("M", lambda e: S.F3, lambda mp, top: mp.mpf(77) / 100 * mp.root(mp.mpf(11) / 10, 4))
    e4 = reaches("M", lambda e: S.F4, lambda mp, top: mp.mpf(77) / 100 * mp.root(mp.mpf(13) / 10, 4))
    cond("L3", f"lower bound of E >= {S.F3:.6f}", e3)
    cond("L3", "all guards at 0.95 of the better of TN25-86M and GN3EPCLV01, calibration at 1.02", ok["L3"])
    cond("L3", "single network", networks == 1)
    cond("L4", f"lower bound of E >= {S.F4:.6f}", e4)
    hi = True
    for r in ("Z1", "Z2"):
        good = reaches(r, lambda e: S.H4 * max(e["TN25"], e["GN3"]), lambda mp, top: mp.mpf(top.numerator) / top.denominator * mp.root(mp.mpf(13) / 10, 4))
        lim = [S.H4 * max(e["TN25"], e["GN3"]) for e in (out["E"].get(f"{r}:{sp}") for sp in ("nat", "com")) if e]
        cond("L4", f"lower bound of E at high pT in {r} >= 1.30^(1/4) times the larger reference value, natural and common: {lim}", good)
        hi &= good
    level = None                                                  # every level needs all lower levels
    for name, good in (("L1", l1), ("L2", e2 and ok["L2"]), ("L3", e3 and ok["L3"] and networks == 1), ("L4", e4 and hi)):
        if not good:
            break
        level = name
    out["numerical_level"], out["milestone"] = level, None if outside else level
    out["improves_record"] = bool(out["milestone"] in ("L3", "L4") and (record is None or reaches("M", lambda e: float(record), lambda mp, top:
                                                                        mp.mpf(record.numerator) / record.denominator, True)))
    return out


# ---------------------------------------------------------------- reports

def rejection(x):
    if x is None:
        return None
    if min(x["K"]) == 0:
        return {"value": None if x["K"][0] == 0 else x["N"][0] / x["K"][0], "error": None, "tagged": x["K"][0]}
    v = [a / b for a, b in zip(x["N"], x["K"])]
    return {"value": v[0], "error": S.jackknife(v) if len(v) > 1 else v[0] / math.sqrt(x["K"][0]), "tagged": x["K"][0]}


def vector(res):
    """Metrics M1 to M9 of one seed."""
    out = {"M1": {}, "rejections": {k: rejection(x) for k, x in res["R"].items() if not k.startswith("guard:")}, "M5": {}}
    for r in S.REGIONS:
        for sp in ("nat", "com"):
            x = (res["E"].get(r) or {}).get(sp)
            if x:
                e = [min(a) / w for a, w in zip(x["A"], x["W"])]
                out["M1"][f"{r}:{sp}"] = {"E": e[0], "error": S.jackknife(e), "E_c": x["A"][0][0] / x["W"][0], "E_light": x["A"][0][1] / x["W"][0],
                                          "equivalent_luminosity_gain": (e[0] / 0.77) ** 4 - 1 if r == "M" else None}
    for b, x in res["fixed"].items():
        out["M5"][b] = {f"cut{q}": {("false_negative_rate" if k == "b" else "false_positive_rate_" + k):
                                    None if not v["all"] else (1 - v["tagged"][i] / v["all"] if k == "b" else v["tagged"][i] / v["all"])
                                    for k, v in x.items()} for i, q in enumerate((70, 77))}
    c = res.get("calibration")
    if c:
        out["M8"] = {"nll_before": c["nll_before"][0], "nll_after": c["nll_after"][0], "ece_before": c["ece_before"], "ece_after": c["ece_after"],
                     "constants": c["constants"]}
    return out


def agreement(ref, a, b):
    """Section 11: numerical agreement of two runs of the same seed. Returns the violations."""
    bad = []
    for sp in ("nat", "com"):
        x, y = a["E"]["M"][sp], b["E"]["M"][sp]
        d = abs(min(x["A"][0]) - min(y["A"][0]))
        if 1000 * d > x["W"][0]:
            bad.append(f"E_{sp} differs by {d / x['W'][0]:.5f}")
    for g in ref["guards"]:
        p, q = a["R"][g["id"]]["K"][0], b["R"][g["id"]]["K"][0]
        if 100 * abs(p - q) > min(p, q):
            bad.append(f"{g['id']}: tagged {p} and {q}")
    if a["calibration"] and b["calibration"]:
        p, q = a["calibration"]["nll_after"][0], b["calibration"]["nll_after"][0]
        if abs(p - q) > 0.01 * min(p, q):
            bad.append("calibration NLL differs by more than 1%")
    return bad


def run(ref, work, index, d, scratch, processes=None):                # small runs (processes given): E in region M is enough
    get = lambda proc: REF.codes(work, index, proc)
    load = predictions(d)
    w = {k: np.array(v) for k, v in ref["weights"].items()}
    have = [p for p in S.PROCESSES if p in ref["rows"] and (processes is None or p in processes)]
    r = E.evaluate(get, load, w, scratch, ref["targets"], ref["guards"], have)
    r["calibration"] = E.calibration(get, load) if processes is None else None
    return r


def stress(work, index, d, base, scratch):
    """M9: R_c and R_light at 77% on perturbed copies of one ttbar file, divided by the values without perturbation."""
    out = {}
    for p in ("P1", "P2", "P3"):
        q = os.path.join(d, p)
        names = os.listdir(q) if os.path.isdir(q) else []
        e = next((e for e in index["test"] if e["process"] == "ttbar" and os.path.basename(e["name"]) in names), None)
        if e is None:
            continue
        check_file(os.path.join(q, os.path.basename(e["name"])), e["rows"], f"stress test {p}")
        K = []
        for load in (predictions(q), predictions(base)):
            c = S.Counter(1, scratch=scratch)
            for key, m in REF.codes(work, index, "ttbar"):
                if key[0] is e:
                    c.add(S.score_b(load(key)), m["flav"], np.where(np.isin(m["bin"], S.REGION_BINS["M"]), 0, S.NONE).astype(np.uint8), m["group"])
            c.finish()
            K.append([E.k_at(c, "b", k, [0], 77)["K"][0] for k in ("c", "light")])
            c.close()
        out[p] = {k: K[1][i] / K[0][i] if K[0][i] else None for i, k in enumerate(("R_c", "R_light"))}
    return out


def fraction(x):
    try:
        r = Fraction(x)
    except (ValueError, ZeroDivisionError):
        raise argparse.ArgumentTypeError(f"{x} is not a fraction a/b or a decimal number") from None
    if not 0 <= r <= 1:
        raise argparse.ArgumentTypeError(f"{x} is not between 0 and 1")
    return r


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--reference", required=True, help="WORK directory of reference.py")
    ap.add_argument("--submission", required=True)
    ap.add_argument("--verification", type=int, choices=[0, 1, 2], default=0)
    ap.add_argument("--preview", help="another set of predictions to compare with (the submitter's own, shuffled rows, other batch size)")
    ap.add_argument("--stress", help="directory with P1, P2, P3 predictions of one ttbar file")
    ap.add_argument("--record", type=fraction, help="score_exact of the current record, as a fraction a/b or a decimal number")
    ap.add_argument("--scratch")
    ap.add_argument("--report")
    a = ap.parse_args(argv)
    line = {"valid": False, "level": GRADE[a.verification], "verification": a.verification, "milestone": None, "score": None,
            "improves_record": False, "rule": None, "message": ""}
    try:
        ref = json.load(open(os.path.join(a.reference, "reference.json")))
        index = json.load(open(os.path.join(a.reference, "files.json")))
    except (OSError, ValueError) as e:
        print(f"no usable reference in {a.reference}: {e}", file=sys.stderr)
        return 2
    try:
        man, dirs, small, equal, warn = check_directory(a.submission, index, bool(ref["sample"]))
        order = order_warnings(a.reference, index, dirs + small)
        warn += order
        res = [run(ref, a.reference, index, d, a.scratch) for d in dirs]
        sm = [run(ref, a.reference, index, d, a.scratch, ["ttbar"]) for d in small]
        v = verdict(ref, res, sm, man["networks"], bool(man["outside_material"]), a.record)
        rep = {"verdict": v, "warnings": warn, "metrics": [vector(r) for r in res], "M10": man.get("cost"), "M11": man.get("training"),
               "test_evaluations": man["test_evaluations"]}
        if a.stress:
            rep["M9_stress"] = stress(a.reference, index, a.stress, dirs[0], a.scratch)
        if a.preview:
            rep["agreement"] = {}
            for d, r in zip(dirs, res):
                p = os.path.join(a.preview, os.path.basename(d))
                if os.path.isdir(p):
                    check_files(p, index)
                    rep["agreement"][os.path.basename(d)] = agreement(ref, run(ref, a.reference, index, p, a.scratch), r)
        if a.report:
            json.dump(rep, open(a.report, "w"), indent=1)
        show(rep)
        line["valid"] = True
        if ref["sample"]:
            line["message"] = "pipeline test, no score"
        else:
            line.update(milestone=v["milestone"], score=v["score"], improves_record=v["improves_record"])
            fail = [c for c in v["conditions"] if not c["passed"]]
            line["message"] = f"{fail[0]['level']} not reached: {fail[0]['text']}" if fail else "all numerical conditions hold"
            if v["lower_bound"] is not None:
                line["message"] += f"; lower bound of E = {v['lower_bound']:.5f}"
            if man["outside_material"]:
                line["message"] += "; outside material declared, listed separately without a level"
            if man["networks"] > 1:
                line["message"] += "; ensemble, listed separately"
            if equal:
                line["message"] += "; some runs hold equal predictions, explained in the manifest"
            if v["mode"] == "single training":
                line["message"] += "; single training"
            if v["milestone"] == "L4":
                line["message"] += "; L4 candidate until the physics conversion is checked and the gain is confirmed on collision data"
            if a.verification == 0:
                line["message"] += "; preview, levels are judged at verification 1"
    except Refused as e:
        line["message"], line["rule"] = f"refused: {e}", e.rule
    except S.FitError as e:
        print(f"no verdict: {e}", file=sys.stderr)
        return 2
    if line["valid"] and order:
        line["message"] += f"; {len(order)} warnings about row or column order, see above"
    print(json.dumps(line))
    return 0 if line["valid"] else 1


def show(rep):
    v = rep["verdict"]
    for i, m in enumerate(rep["metrics"], 1):
        print(f"seed {i}")
        for k, x in m["M1"].items():
            print(f"  E {k:6s} {x['E']:.5f} +- {x['error']:.5f}   c cut {x['E_c']:.5f}   light cut {x['E_light']:.5f}")
        for k, x in m["rejections"].items():
            if x:
                val = "inf" if x["value"] is None else f"{x['value']:.6g}"
                print(f"  R {k:32s} {val:>12s} +- {'-' if x['error'] is None else format(x['error'], '.3g')}   (tagged {x['tagged']})")
        for k, x in m["M5"].items():
            print(f"  fixed cuts {k}: {json.dumps(x)}")
        if "M8" in m:
            print("  calibration", json.dumps(m["M8"]))
    for k in ("M9_stress", "M10", "M11", "agreement"):
        print(k, json.dumps(rep.get(k)))
    for k, e in v["E"].items():
        print(f"{k}: mean {e['mean']:.6f}  sigma_stat {e['sigma_stat']:.6f}  seed spread {e['seed_spread']}  lower bound {e['lower_bound']}")
    for g in v["guards"]:
        print(f"guard {g['level']} {g['id']}: ratio {g['ratio']:.4f}, limit {g['limit']}, sigma {g['sigma']:.4f}, against {g['reference']}: {'pass' if g['passed'] else 'FAIL'}; scatter of the runs {g['run_scatter']}")
    for c in v["conditions"]:
        print(f"{'pass' if c['passed'] else 'fail'}  {c['level']}  {c['text']}")
    for w in rep["warnings"]:
        print("warning:", w)


if __name__ == "__main__":
    sys.exit(main())
