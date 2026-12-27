"""Reference checker of the task l1-fpga-trigger. SCORING.md is normative; this program follows it in exact integer arithmetic.

  python -I check.py SUBMISSION_DIR DATA_DIR [--report out.json]      claim: what the submitted files say
  python -I check.py SUBMISSION_DIR DATA_DIR --rerun all              recomputes every score from the submitted model (verification 1)
  python -I check.py SUBMISSION_DIR DATA_DIR --rerun all --hardware-rerun DIR
                                                                      DIR: evidence that the evaluator built and simulated (verification 2)
  python -I check.py SUBMISSION_DIR DATA_DIR --sample                 same steps on the 5 % sample; gives no level
  python -I check.py SUBMISSION_DIR DATA_DIR --choice                 only names the declared seed; reads manifest.json and valid_*.npy, nothing of test

If the submission has model/predict.py, this program starts it. Run the checker in a container without network.
The last line of output is one JSON object. Exit code 0: valid, 1: refused, 2: installation error, no verdict.
"""
import argparse
import hashlib
import json
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.join(HERE, "hardware"))
import numpy as np
from l1data import (COUNTED, FAMILIES, Installation, RUNS, SIM, file_sha256, load, pileup_hash, read_array, read_column, strict_json, value_hash)

import parse_reports                       # every module is loaded before a submitted program can run
import rerun

VERSION = "1.0.1"
G = 20                                     # jackknife groups
T2 = F(17291, 10000) ** 2                  # square of the 95 % point of Student's t with G - 1 = 19 degrees of freedom
MAIN = "1e-4"
ALPHAS = {"2.5e-5": F(1, 40000), "1e-4": F(1, 10000), "3e-4": F(3, 10000)}
BKG = ["recorded", "simulated"]
R0 = ["HT", "leading_eg", "second_muon"]   # simple references, in order of precedence for ties
TOL = F(9, 10)
RATIO = {3: F(11, 10), 4: F(13, 10)}
GAIN = F(1, 100)
NEEDED = 4
NOT_COUNTED = {4: ["M"]}                    # reported, but not among the four families of this level
TRANSFER = (F(4, 5), F(5, 4))
RUNRATIO = (F(67, 100), F(3, 2))
PILEUP_EDGES = [57, 65, 72]
S = 65536
INT_MAX = 2147483647
CHOICE = 5                                 # rows with index mod 5 = 4 of the simulated valid samples are the choice part
NEAR = F(99, 100)                          # seeds with more equal test scores than this fraction are nearly identical
BLANK = " \t\r\n"
HEADINGS = ["Method", "Hardware seed", "What was tried", "Artefact checks and results", "Public material", "Evaluations of the test part", "Signature"]
PLACEHOLDER = "[FILL IN"


class Refused(Exception):
    pass


# ---------------------------------------------------------------- counting

def tails(score, V, groups=G):
    """N[g], M[g] (menu events) and T[g][t] = events with V = 0 and score > t; g = 0..groups-1 leaves out group g, last row is all."""
    n = len(score)
    g = np.arange(n) % groups
    N = np.bincount(g, minlength=groups).astype(np.int64)
    M = np.bincount(g[V == 1], minlength=groups).astype(np.int64)
    sel = V == 0
    h = np.bincount(g[sel] * S + score[sel].astype(np.int64), minlength=groups * S).reshape(groups, S).astype(np.int64)
    above = h.sum(1, keepdims=True) - np.cumsum(h, axis=1)
    full = [x.sum(0, keepdims=True) for x in (N, M)] + [above.sum(0, keepdims=True)]
    return (np.append(full[0] - N, full[0]), np.append(full[1] - M, full[1]), np.vstack([full[2] - above, full[2]]))


def allowed(n, alpha):
    return int(n) * alpha.numerator // alpha.denominator


def threshold(tail, m):
    """Smallest integer t with tail[t] <= m. tail does not increase with t and tail[65535] = 0."""
    return int(np.argmax(tail <= m))


def count_all(bkg, sig, alpha):
    """bkg, sig: results of tails(). Returns thresholds, new background counts and accepted signal counts, one entry per row."""
    t = [threshold(bkg[2][r], allowed(bkg[0][r], alpha)) for r in range(len(bkg[0]))]
    fp = [int(bkg[2][r][t[r]]) for r in range(len(t))]
    K = {s: [int(x[1][r] + x[2][r][t[r]]) for r in range(len(t))] for s, x in sig.items()}
    return {"t": t, "new": fp, "K": K}


# ---------------------------------------------------------------- decisions

def bound_holds(full, parts, limit):
    """full - T * jackknife error >= limit, without a square root."""
    n = len(parts)
    mean = sum(parts) / n
    var = F(n - 1, n) * sum((p - mean) ** 2 for p in parts)
    d = full - limit
    return (d >= 0 and d * d >= T2 * var), float(full) - (float(T2) * float(var)) ** 0.5


def best_reference(ref, names, bkg, s):
    """Name with the largest full-sample count; the first in the list on a tie."""
    return max(names, key=lambda r: (ref["K"][r][bkg][s][-1], -names.index(r)))


def judge(seeds, ref, families=FAMILIES, declared=0):
    """declared: position of the hardware seed, which must meet L1 and L2 also alone. seeds: list of {background: {"K": {signal: counts}}}; ref: {"names", "N": {signal: sizes}, "menu", "K"}. Physics levels."""
    out = {"families": {}, "best_reference": {}}
    passed, extra = {1: [], 2: [], 3: [], 4: []}, {k: [] for k in NOT_COUNTED}
    names = ref["names"]
    for fam, members in families:
        ok = {k: True for k in passed}
        rows = {}
        for b in BKG:
            row = rows[b] = {}
            for lev, pool in ((1, [r for r in names if r in R0]), (2, names)):
                prod = own = F(1)
                for s in members:
                    r = best_reference(ref, pool, b, s)
                    out["best_reference"]["L%d %s %s" % (lev, b, s)] = r
                    menu = ref["menu"][s][-1]
                    gref = max(ref["K"][r][b][s][-1] - menu, 1)
                    prod *= F(sum(x[b]["K"][s][-1] - menu for x in seeds), len(seeds) * gref)
                    own *= F(seeds[declared][b]["K"][s][-1] - menu, gref)
                row["L%d_added_ratio_product" % lev] = float(prod)
                row["L%d_added_ratio_product_hardware_seed" % lev] = float(own)
                ok[lev] &= prod >= TOL ** len(members) and own >= TOL ** len(members)
            best = {s: best_reference(ref, names, b, s) for s in members}
            row["seeds"] = []
            for x in seeds:
                theta, gain = [], {s: [] for s in members}
                for i in range(G + 1):
                    p = F(1)
                    for s in members:
                        k, kr, n = x[b]["K"][s][i], ref["K"][best[s]][b][s][i], ref["N"][s][i]
                        p *= F(k, max(kr, 1))
                        gain[s].append(F(k - kr, n))
                    theta.append(p)
                e = {"ratio_product": float(theta[-1]), "gain": {}, "gain_bound": {}}
                g_ok = True
                for s in members:
                    a, e["gain_bound"][s] = bound_holds(gain[s][-1], gain[s][:-1], GAIN)
                    e["gain"][s] = float(gain[s][-1])
                    g_ok &= a
                for lev, lim in RATIO.items():
                    a, e["ratio_product_bound"] = bound_holds(theta[-1], theta[:-1], lim ** len(members))
                    ok[lev] &= a and g_ok
                row["seeds"].append(e)
        for k in passed:
            if ok[k]:
                (extra if fam in NOT_COUNTED.get(k, []) else passed)[k].append(fam)
        out["families"][fam] = rows
    out["passed"] = {"L%d" % k: v for k, v in passed.items()}
    level = 0
    out["met_not_counted"] = {"L%d" % k: v for k, v in extra.items()}
    for k in (1, 2, 3, 4):
        if len(passed[k]) < NEEDED:
            break
        level = k
    out["physics_level"] = level
    return out


def guards(rows, n_test, n_run):
    """rows: per seed (new events on test at the valid threshold, new events per run at the test threshold). Every seed must be inside the limits."""
    transfer = [F(r[0]) / (ALPHAS[MAIN] * n_test) for r in rows]
    ratio = [None if r[1][0] == 0 else F(r[1][1], n_run[1]) / F(r[1][0], n_run[0]) for r in rows]
    return {"rate_transfer": [float(x) for x in transfer], "rate_transfer_ok": all(TRANSFER[0] <= x <= TRANSFER[1] for x in transfer),
            "run_ratio": [None if x is None else float(x) for x in ratio],
            "run_ratio_ok": all(x is not None and RUNRATIO[0] <= x <= RUNRATIO[1] for x in ratio)}


def counted_seeds(n, pairs):
    """Number of seeds that count towards the three: a seed that is nearly identical to an earlier one of the list does not."""
    return n - len({j for _, j in pairs})


# ---------------------------------------------------------------- declared seed

def choice_value(get, data):
    """Mean over the families of the mean total acceptance of their members on the choice part, at the threshold of recorded valid. A fraction."""
    q = tails(np.concatenate([get("valid", r) for r in RUNS]), np.concatenate([data("valid", r) for r in RUNS]))
    t = threshold(q[2][-1], allowed(q[0][-1], ALPHAS[MAIN]))
    total = F(0)
    for _, members in FAMILIES:
        for s in members:
            z, V = get("valid", s)[CHOICE - 1::CHOICE], data("valid", s)[CHOICE - 1::CHOICE]
            total += F(int(((V == 1) | (z > t)).sum()), max(len(z), 1) * len(members))
    return total / len(FAMILIES)


def declared_seed(seeds, values):
    """The seed with the largest value; the smallest number among equal ones."""
    return min(k for k, v in zip(seeds, values) if v == max(values))


# ---------------------------------------------------------------- one score column

def evaluate(get, data):
    """get(part, sample) -> integer scores; data(part, sample) -> V. All counts that a verdict or the report needs."""
    V = {(p, r): data(p, r) for p in ("test", "valid") for r in RUNS}
    z = {k: get(*k) for k in V}
    n1 = len(V["test", RUNS[0]])
    cat = lambda d, p: np.concatenate([d[p, r] for r in RUNS])
    bk = {"recorded": tails(cat(z, "test"), cat(V, "test")), "simulated": tails(get("test", SIM), data("test", SIM))}
    raw = {s: (get("test", s), data("test", s)) for s in COUNTED}
    sig = {s: tails(*raw[s]) for s in COUNTED}
    out = {"alpha": {}}
    for a, frac in ALPHAS.items():
        out["alpha"][a] = {b: count_all(bk[b], sig, frac) for b in BKG}
    tv = {}
    for lab, keys in (("both", RUNS), (RUNS[0], RUNS[:1]), (RUNS[1], RUNS[1:])):
        q = tails(np.concatenate([z["valid", r] for r in keys]), np.concatenate([V["valid", r] for r in keys]))
        tv[lab] = threshold(q[2][-1], allowed(q[0][-1], ALPHAS[MAIN]))
    new = lambda r, t: int(((z["test", r] > t) & (V["test", r] == 0)).sum())
    t = out["alpha"][MAIN]["recorded"]["t"][-1]
    out["guard"] = [sum(new(r, tv["both"]) for r in RUNS), [new(r, t) for r in RUNS]]
    out["n_run"] = [n1, len(V["test", RUNS[1]])]
    out["n_test"] = sum(out["n_run"])
    a = float(ALPHAS[MAIN])
    out["run_transfer"] = {"threshold from %s, rate in %s, over alpha" % (x, y): new(y, tv[x]) / len(V["test", y]) / a
                           for x in RUNS for y in RUNS}
    out["total_rate"] = float((cat(z, "test") > t).mean())
    out["sim_over_recorded"] = float(bk["simulated"][2][-1][t] / bk["simulated"][0][-1] / a)
    hz = np.bincount(cat(z, "test"), minlength=S)
    below = np.cumsum(hz) - hz
    out["auc"] = {}
    for s in COUNTED:
        hs = np.bincount(raw[s][0], minlength=S)
        num = int(sum(int(x) * int(y) for x, y in zip(hs, 2 * below + hz) if x))
        out["auc"][s] = num / (2 * int(hs.sum()) * int(hz.sum()))
    pv = data("test", SIM, "pv")
    if pv is not None:
        sc, v = get("test", SIM), data("test", SIM)
        q = bk["simulated"]
        t3 = threshold(q[2][-1], allowed(q[0][-1], F(1, 1000)))
        qi = np.searchsorted(PILEUP_EDGES, pv, side="right")
        out["pileup_rate_over_1e-3"] = [float(((sc > t3) & (v == 0) & (qi == i)).sum() / max((qi == i).sum(), 1) * 1000) for i in range(4)]
    out["sizes"] = {s: [int(x) for x in sig[s][0]] for s in COUNTED}
    out["menu"] = {s: [int(x) for x in sig[s][1]] for s in COUNTED}
    out["bkg_sizes"] = {b: [int(x) for x in bk[b][0]] for b in BKG}
    return out


# ---------------------------------------------------------------- files

def data_reader(root):
    def data(part, sample, what="v"):
        p = os.path.join(root, part, "%s.%s.npy" % (sample, what))
        if what == "pv" and not os.path.exists(p):
            return None
        return read_array(p, np.uint8 if what == "v" else np.int64)
    return data


def needed():
    return [("test", s) for s in RUNS + [SIM] + COUNTED] + [("valid", r) for r in RUNS + COUNTED]


def check_scores(seeds, rows, explained=False):
    """seeds: one {file name: bytes} for each seed; rows: {file name: rows} of the 21 needed files in the order of needed().
    Other files are ignored. Returns the columns of each seed, for each seed the SHA-256 of its 11 test columns joined in that order,
    and the pairs of positions of nearly identical seeds."""
    if min(rows.values()) == 0:
        raise Installation("a sample has no rows")
    cols, out, pairs = [], [], []
    for files in seeds:
        c = {}
        for name, n in rows.items():
            if name not in files:
                raise Refused("missing score file " + name)
            try:
                c[name] = read_column(files[name], n)
            except ValueError as e:
                raise Refused("%s: %s" % (name, e))
        if len({int(v) for x in c.values() for v in (x.min(), x.max())}) == 1:
            raise Refused("all scores of a seed are equal")
        cols.append(c)
        h = hashlib.sha256()
        for name, x in c.items():
            if name.startswith("test_"):
                h.update(x.tobytes())
        out.append(h.hexdigest())
    tests = [name for name in rows if name.startswith("test_")]
    n = sum(rows[name] for name in tests)
    for j in range(len(cols)):
        for i in range(j):
            if sum(int((cols[i][name] == cols[j][name]).sum()) for name in tests) > NEAR * n:
                pairs.append((i, j))
    if pairs and not explained:
        raise Refused("seeds number %d and %d of the list have equal scores in more than 99 %% of the test events, and manifest.json has no text equal_runs_explained" % (pairs[0][0] + 1, pairs[0][1] + 1))
    return cols, out, pairs


def read_scores(folder):
    files = {}
    for part, s in needed():
        p = os.path.join(folder, "%s_%s.npy" % (part, s))
        if os.path.isfile(p):
            with open(p, "rb") as f:
                files[os.path.basename(p)] = f.read()
    return files


def score_getter(columns):
    return lambda part, s: columns["%s_%s.npy" % (part, s)].astype(np.int64)


def check_layout(names, seeds):
    """names: entries of the submission folder. A name that begins with "seed" must be the folder of a listed seed."""
    extra = sorted(x for x in names if x.startswith("seed") and x not in {"seed%d" % k for k in seeds})
    if extra:
        raise Refused("%s does not belong to a seed listed in manifest.json" % extra[0])


def parse_manifest(text):
    try:
        return strict_json(text)
    except (ValueError, RecursionError) as e:
        raise Refused("manifest.json: %s" % e)


def statement_fault(raw, method):
    """raw: bytes of statement.md, or None. Returns what is wrong, or None. The headings are those of statement_template.md."""
    if raw is None:
        return "is missing"
    try:
        lines = [x.rstrip(BLANK) for x in raw.decode("utf-8").split("\n")]
    except ValueError:
        return "is not UTF-8"
    if any(PLACEHOLDER in x for x in lines):
        return "still has a place marked %s ...]" % PLACEHOLDER
    parts, name = {}, None
    for x in lines:
        if x.startswith("## "):
            name = x[3:]
            if name in parts and name in HEADINGS:
                return "has the heading '%s' twice" % name
            parts[name] = []
        elif name is not None:
            parts[name].append(x)
    for h in HEADINGS:
        if h not in parts:
            return "has no line '## %s'" % h
        if not "\n".join(parts[h]).strip(BLANK):
            return "has nothing under '## %s'" % h
    if method.strip(BLANK) not in "\n".join(parts["Method"]):
        return "does not repeat the text of the manifest field method under '## Method'"
    return None


def check_manifest(m):
    """Refuses a wrong manifest; returns the declared hardware seed, None if it is not named."""
    if type(m) is not dict:
        raise Refused("manifest.json is not an object")
    for k, t in (("method", str), ("deterministic", bool), ("seeds", list), ("test_evaluations", int), ("models_trained", int),
                 ("compute", str), ("public_material", str), ("architecture", str)):
        if type(m.get(k)) is not t:
            raise Refused("manifest.json: field %s must be of type %s" % (k, t.__name__))
    for k in ("method", "compute", "public_material", "architecture"):
        if not m[k].strip(BLANK):
            raise Refused("manifest.json: field %s is empty; write none if there is nothing to say" % k)
    if type(m.get("equal_runs_explained", "")) is not str:
        raise Refused("manifest.json: equal_runs_explained must be a string")
    seeds = m["seeds"]
    if not seeds or any(type(x) is not int or not 0 <= x <= INT_MAX for x in seeds) or len(set(seeds)) != len(seeds):
        raise Refused("manifest.json: seeds must be different integers from 0 to 2147483647")
    if m["deterministic"] and len(seeds) != 1:
        raise Refused("a deterministic method has exactly one score set")
    if not 1 <= m["test_evaluations"] <= INT_MAX or not 0 <= m["models_trained"] <= INT_MAX:
        raise Refused("manifest.json: test_evaluations or models_trained is outside its range")
    if not m["deterministic"] and m["models_trained"] < len(seeds):
        raise Refused("manifest.json: models_trained is smaller than the number of seeds")
    if "hardware_seed" not in m:
        return None
    declared = m["hardware_seed"]
    if type(declared) is not int or declared not in seeds:
        raise Refused("manifest.json: hardware_seed must be one of the seeds")
    return declared


def read_manifest(sub):
    p = os.path.join(sub, "manifest.json")
    try:
        with open(p, "rb") as f:
            m = parse_manifest(f.read())
    except OSError as e:
        raise Refused("manifest.json: %s" % e)
    check_manifest(m)
    check_layout(os.listdir(sub), m["seeds"])
    s = os.path.join(sub, "statement.md")
    raw = None
    if os.path.isfile(s):
        with open(s, "rb") as f:
            raw = f.read()
    fault = statement_fault(raw, m["method"])
    if fault:
        raise Refused("statement.md (the signed statement; see statement_template.md) " + fault)
    return m


def verdict(res, g, deterministic, n_seeds, hardware):
    """n_seeds: counted_seeds(). res: judge(), g: guards(), hardware: status of the declared seed. Returns physics level, level, score and notes."""
    phys, notes = res["physics_level"], []
    if not (g["rate_transfer_ok"] and g["run_ratio_ok"]):
        phys = 0
        notes.append("a stability limit is broken")
    if not deterministic and n_seeds < 3:
        phys = 0
        notes.append("fewer than three different seeds")
    level = phys if hardware == "passed" else 0
    fam = {}
    for f, rows in res["families"].items():
        k = len(rows[BKG[0]]["seeds"][0]["gain"])
        fam[f] = min(x["ratio_product"] for b in BKG for x in rows[b]["seeds"]) ** (1 / k)
    return {"physics_level": phys, "level": level, "score": sorted(fam.values())[-NEEDED], "families": fam, "notes": notes}


def output(level=None, score=None, sample=False, scores_verified=False, hardware_verified=False, test_evaluations=None):
    """The last line of output without its message. level None: refused. The claim becomes the milestone only if scores and hardware were rerun."""
    ok = level is not None
    verification = 0 if not ok or sample or not scores_verified else 2 if hardware_verified else 1
    claim = "L%d" % level if ok and level and not sample else None
    return {"valid": ok, "level": None, "verification": verification, "claim": claim, "milestone": claim if verification == 2 else None,
            "score": round(score, 5) if ok else None, "test_evaluations": test_evaluations if ok else None, "improves_record": None, "message": ""}


def check_installation(root, folder, sample):
    """Compares reference files and prepared data with their published SHA-256; returns the reference counts."""
    def sha(name):
        try:
            return file_sha256(os.path.join(folder, name))
        except OSError as e:
            raise Installation("reference file: %s" % e)
    try:
        with open(os.path.join(folder, "SHA256SUMS")) as f:
            sums = dict(reversed(x.split()) for x in f if x.strip())
    except (OSError, ValueError) as e:
        raise Installation("%s: %s" % (os.path.join(folder, "SHA256SUMS"), e))
    name = "reference_%s.json" % ("sample" if sample else "full")
    for f in (name, "data_hashes.json"):
        if sums.get(f) != sha(f):
            raise Installation("%s is damaged: its SHA-256 differs from SHA256SUMS" % os.path.join(folder, f))
    ref = json.load(open(os.path.join(folder, name)))
    if ref["version"] != VERSION:
        raise Installation("reference file is for version " + ref["version"])
    want = json.load(open(os.path.join(folder, "data_hashes.json")))["sample" if sample else "full"]
    for part, s in needed():
        X, V = load(root, part, s)
        got = {"rows": len(V), "menu": int(V.sum()), "sha256": value_hash(X, V)}
        if part == "test" and s == SIM:
            got["pileup_sha256"] = pileup_hash(read_array(os.path.join(root, part, s + ".pv.npy"), np.int64))
        if got != want.get(part + "/" + s):
            raise Installation("%s/%s in %s is not the published data (%s mode); use --sample with sample data, or run prepare.py again" % (part, s, root, "sample" if sample else "full"))
    return ref


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("submission")
    ap.add_argument("data")
    ap.add_argument("--sample", action="store_true")
    ap.add_argument("--choice", action="store_true", help="only name the declared seed, from the score files of valid")
    ap.add_argument("--reference", default=os.path.join(HERE, "reference"), help="folder with the reference counts, the data hashes and SHA256SUMS")
    ap.add_argument("--report")
    ap.add_argument("--rerun", choices=("fixed", "all", "none"), default="fixed", help="events whose scores are recomputed from the submitted model")
    ap.add_argument("--hardware-rerun", metavar="DIR", help="evidence of the declared seed that the evaluator built and simulated, with the netlist simulation")
    ap.add_argument("--timeout", type=int, default=3600, help="seconds for one start of model/predict.py")
    ap.add_argument("--program-user", type=int, metavar="UID", help="run model/predict.py as this user, who must not be able to write anything here; needs a checker that runs as root in a container")
    a = ap.parse_args()
    try:
        choose(a) if a.choice else run(a)
    except Installation as e:
        print("installation error, no verdict: %s" % e, file=sys.stderr)
        sys.exit(2)


def choose(a):
    """The rule for the declared seed alone. No file of the test part is opened, neither of the data nor of the submission."""
    data, values = data_reader(a.data), []
    try:
        with open(os.path.join(a.submission, "manifest.json"), "rb") as f:
            m = parse_manifest(f.read())
        seeds = m.get("seeds") if type(m) is dict else None
        if type(seeds) is not list or not seeds or any(type(k) is not int for k in seeds):
            raise Refused("manifest.json: seeds must be a list of integers")
        for k in seeds:
            c = {}
            for part, s in needed():
                if part == "valid":
                    name = "%s_%s.npy" % (part, s)
                    with open(os.path.join(a.submission, "seed%d" % k, name), "rb") as f:
                        c[name] = read_column(f.read(), len(data(part, s)))
            values.append(choice_value(score_getter(c), data))
            print("seed %d: mean acceptance on the choice part %.8f" % (k, float(values[-1])))
    except (OSError, ValueError, Refused) as e:
        print("refused: %s" % e)
        sys.exit(1)
    print(json.dumps({"declared_seed": declared_seed(seeds, values)}))


def run(a):
    line = output()
    code = 1
    try:
        m = read_manifest(a.submission)
        ref = check_installation(a.data, a.reference, a.sample)
        data = data_reader(a.data)
        names = [("%s_%s.npy" % (p, s), p, s) for p, s in needed()]
        columns, test_hashes, equal = check_scores([read_scores(os.path.join(a.submission, "seed%d" % k)) for k in m["seeds"]],
                                                   {f: len(data(p, s)) for f, p, s in names}, bool(m.get("equal_runs_explained", "").strip(BLANK)))
        values = [choice_value(score_getter(c), data) for c in columns]
        declared, named = declared_seed(m["seeds"], values), check_manifest(m)
        if named not in (None, declared) and not a.sample:
            raise Refused("manifest.json names hardware_seed %d, but the rule of SCORING.md section 7 gives %d (mean acceptance on the choice part: %s)"
                          % (named, declared, ", ".join("seed %d %.8f" % (k, float(v)) for k, v in zip(m["seeds"], values))))
        ev = [evaluate(score_getter(c), data) for c in columns]
        for s in COUNTED:
            if ev[0]["sizes"][s] != ref["N"][s] or ev[0]["menu"][s] != ref["menu"][s]:
                raise Installation("data and reference file do not match for %s (use --sample with sample data)" % s)
        res = judge([e["alpha"][MAIN] for e in ev], ref, declared=m["seeds"].index(declared))
        g = guards([e["guard"] for e in ev], ev[0]["n_test"], ev[0]["n_run"])
        total = sum(len(data(part, x)) for part, x in needed() if part == "test")
        hw = parse_reports.check(os.path.join(a.submission, "seed%d" % declared, "hardware"), total,
                                 test_hashes[m["seeds"].index(declared)])
        w = verdict(res, g, m["deterministic"], counted_seeds(len(m["seeds"]), equal), hw["status"])
        phys, notes = w["physics_level"], w["notes"]
        if hw["status"] != "passed":
            notes.append("hardware of the declared seed %d: %s" % (declared, hw["status"]))
        again = None
        if a.hardware_rerun:
            again = parse_reports.check(a.hardware_rerun, total, test_hashes[m["seeds"].index(declared)])
            if again["status"] == "passed":
                parse_reports.check_netlist(again, a.hardware_rerun, total, test_hashes[m["seeds"].index(declared)])
            if again["status"] == "passed" and hw["status"] == "passed":
                parse_reports.same_design(again, hw)
        # The submitted program runs last: everything above has been read and decided. After it nothing is read again but its own output and the input
        # arrays, whose hashes were taken before it started.
        try:
            how, recomputed = (None, 0) if a.rerun == "none" else rerun.compare(
                a.submission, m["seeds"], dict(zip(m["seeds"], columns)), a.data, names, a.rerun == "all", a.timeout, lambda text: print(text, file=sys.stderr, flush=True), a.program_user)
        except rerun.Mismatch as e:
            raise Refused(e)
        if again:
            if again["status"] != "passed":
                notes.append("evaluator's build and simulation: %s" % again["status"])
        if named not in (None, declared):
            notes.append("the sample gives seed %d as declared seed, manifest.json names %d; only the full data count" % (declared, named))
        if m["deterministic"] and m["models_trained"] > 1:
            notes.append("WARNING: deterministic is true, but %d models were trained: the evaluator must check that no seed was chosen" % m["models_trained"])
        for i, j in equal:
            notes.append("EQUAL SEEDS: %d and %d have nearly the same scores and count once (see equal_runs_explained)" % (m["seeds"][i], m["seeds"][j]))
        if len(m["seeds"]) > 1:
            print("recorded, not verified: all seeds have the architecture and bit widths:", m["architecture"])
        print("signal                              menu %   total acceptance %, recorded / simulated background, mean over seeds")
        for s in COUNTED:
            n, cells = ref["N"][s][-1], []
            for al in ALPHAS:
                cells.append("%s: " % al + " / ".join("%.2f" % (100 * sum(e["alpha"][al][b]["K"][s][-1] for e in ev) / len(ev) / n) for b in BKG))
            print("%-34s %6.2f   %s" % (s, 100 * ref["menu"][s][-1] / n, "   ".join(cells)))
        print("declared seed %d; mean acceptance on the choice part:" % declared, {k: round(float(v), 8) for k, v in zip(m["seeds"], values)})
        print("families passed:", res["passed"], "| conditions met, not counted:", res["met_not_counted"])
        print("stability:", g)
        print("family ratio A / A_ref (smallest over seeds and backgrounds):", {f: round(x, 4) for f, x in w["families"].items()})
        if a.sample:
            notes.append("SAMPLE run: no level")
            phys = 0
        all_scores = how is not None and a.rerun == "all"
        line.update(output(w["level"], w["score"], a.sample, all_scores, again is not None and again["status"] == "passed" and hw["status"] == "passed", m["test_evaluations"]))
        notes.insert(0, "test part evaluated %d time(s), as declared" % m["test_evaluations"])
        notes.insert(0, "physics part: %s" % ("L%d" % phys if phys else "no level"))
        notes.insert(0, "verified: scores and hardware were rerun" if line["verification"] == 2 else "scores verified, hardware claimed, not verified" if line["verification"] else "claimed, not verified")
        notes.append("no model in the submission: the scores cannot be verified" if how is None and a.rerun != "none" else "no score recomputed" if how is None
                     else "%s recomputed %d events for each seed, no difference" % (how, recomputed))
        if how == "predict.py" and a.program_user is None:
            notes.append("WARNING: model/predict.py ran as the user of the checker and could have changed it; a verification counts only with --program-user (SCORING.md, section 3.1)")
        if line["verification"] == 2:
            notes.append("still to do by the evaluator: read exceptions.rpt and the core (SCORING.md, section 7), and run new_events.py (section 6.1)")
        line["message"] = "; ".join(notes)
        if a.report:
            os.makedirs(os.path.dirname(os.path.abspath(a.report)), exist_ok=True)
            json.dump({"version": VERSION, "sample": a.sample, "judgement": res, "guards": g, "hardware_seed": declared, "choice": [float(v) for v in values], "architecture": m["architecture"], "hardware": hw, "hardware_rerun": again, "recomputed": {"model": how, "events_per_seed": recomputed}, "seeds": ev, "verdict": line},
                      open(a.report, "w"), indent=1)
        code = 0
    except Refused as e:
        line["message"] = "refused: %s" % e
    print(json.dumps(line))
    sys.exit(code)


if __name__ == "__main__":
    main()
