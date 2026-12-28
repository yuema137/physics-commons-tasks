"""Reference checker for the task `belle2-flavour-tagging`. SCORING.md is the normative definition; this program follows it.

Usage:
  python -I check.py SUBMISSION_DIR --truth data/full/TFlaT_test_samples.parquet [--standard DIR] [--report report.json]

SUBMISSION_DIR holds predictions_seed<k>.parquet (at least 3), reference_seed<k>.parquet (the matched reference),
manifest.json and statement.txt; if the reference averages M > 1 networks, also single_seed<k>_net<m>.parquet with the
predictions of each of the M networks of every reference seed k. --standard is a folder with the predictions_seed<k>.parquet files of the published
standard reference; level L2 is tested against it. The last line of output is the JSON verdict line.
  python -I check.py SUBMISSION_DIR --write-hashes      put the SHA-256 of the prediction files into manifest.json, then stop
  python -I check.py SUBMISSION_DIR --truth ... --standard DIR --rerun RERUN_DIR
RERUN_DIR is a copy of the submission folder in which the predictions come from a rerun of the saved networks (SCORING.md section 11).
Exit code: 0 accepted, 3 refused, 4 undecided (SCORING.md section 9), 5 the rerun does not agree, 2 wrong usage, 1 any other error.
"""
import argparse
import hashlib
import itertools
import json
import math
import os
import re
import sys

import numpy as np
from scipy.special import stdtr, stdtrit

TRAIN = "TFlaT_training_samples.parquet"
VALIDATION = "TFlaT_validation_samples.parquet"
OFFICIAL_ROWS = 1_000_000
OFFICIAL_TRUTH_SHA256 = "469d028368301ecf4bed1cd7010cd4114a89ab734d8349df4eeec16dc4169af0"  # of the canonical truth bytes, SCORING.md section 2
STANDARD_SHA256 = {"dc44aa1456015ca431c37f59d198525cfd0a3c91cab911048049b5a375555ee4",   # of the three prediction files in reference/standard; they change only in a new version
                   "b82faf70d2e83036efe8292d451641e2f1284e6353b9f62abf5fadf7a656b2a9",
                   "2eae90054076f8773af4a58f84061a8f63f85ff5e70b9125d0992fb64d6b5637"}

EDGES = [0.1, 0.25, 0.45, 0.6, 0.725, 0.875]  # inner edges, binary64
NB = 7
QMAX = 0.9999998
CUT = 0.9
TAU = 1e-9
NU_MAX = 1e6
M_MIN = 1e-9
L1_VALUE = 0.33  # L1: smallest mean eps, reached by boosted trees (task.md section 9)
MATCH = 0.97  # L2: smallest mean eps in units of the mean eps of the standard reference
FLOOR = 0.03  # refcheck of a reference with one network per seed
SPREAD = 0.5  # smallest allowed RMS difference of two single networks, in units of that between the standard networks
STRONG = 0.8  # a submission with at least this eps in every file is not tested for flavour differences in bins that it nearly empties
AVERAGE = 1e-6  # largest allowed difference between a reference file and the average of its single networks
FLOOR_SINGLES = 0.01  # refcheck of the single networks of a reference with several
RERUN_RMS, RERUN_MAX, RERUN_EPS = 0.001, 0.02, 0.0005  # largest changes in a rerun: RMS and maximum of the change of qr, relative change of eps
BLANK = "\t\n\v\f\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000"  # Unicode White_Space
LEVELS = [("L3", 0.10), ("L4 candidate", 0.30)]
STRATA = ["lepton", "kaon", "other", "tracks1-3", "tracks4-6", "tracks7+"]
TRK = "getVariableByRank(pi+:tflat, p, {}, {})"
COUNT = TRK.format("countInList(pi+:tflat)/6", 1)


class Refused(Exception):
    pass


class Undecided(Exception):
    pass


# ------------------------------------------------------------------ input

def strata(electron, muon, kaon, scaled_count):
    """content 0 lepton-like, 1 kaon-like, 2 other; tracks 0, 1, 2 for 1-3, 4-6, 7 or more (SCORING.md section 1)."""
    lep = (electron > CUT).any(1) | (muon > CUT).any(1)
    content = np.where(lep, 0, np.where((kaon > CUT).any(1), 1, 2))
    x = 6.0 * scaled_count
    k = np.rint(x)
    if not (np.abs(x - k) < 1e-3).all():
        raise SystemExit("truth file: a scaled track count is not a multiple of 1/6")
    return content.astype(np.uint8), np.where(k <= 3, 0, np.where(k <= 6, 1, 2)).astype(np.uint8)


def load_truth(path):
    import pyarrow.parquet as pq
    ids = [[TRK.format(v, k) for k in range(1, 11)] for v in ("electronID", "muonID", "kaonID")]
    tab = pq.read_table(path, columns=["qrCombined", COUNT] + sum(ids, []))
    y = tab["qrCombined"].to_numpy()
    if not ((y == 0) | (y == 1)).all():
        raise SystemExit("truth file: qrCombined is not 0 or 1 everywhere")
    cols = [np.stack([tab[c].to_numpy().astype(np.float64) for c in names], 1) for names in ids]
    content, tracks = strata(*cols, tab[COUNT].to_numpy().astype(np.float64))
    return y.astype(np.uint8), content, tracks


def truth_digest(y, content, tracks):
    return hashlib.sha256(np.stack([y, content, tracks], 1).astype(np.uint8).tobytes()).hexdigest()


def check_values(name, n, row, qr):
    """The refusals of SCORING.md sections 2 and 3 on the decoded columns. Returns qr in the order of the test file."""
    if len(row) and (row.min() < 0 or row.max() >= n):
        raise Refused(f"{name}: a row is out of range 0 to {n - 1}")
    seen = np.bincount(row, minlength=n) if len(row) else np.zeros(n, int)
    if (seen > 1).any():
        raise Refused(f"{name}: a row is repeated")
    if (seen == 0).any():
        raise Refused(f"{name}: {int((seen == 0).sum())} rows are missing")
    out = np.empty(n)
    out[row] = qr
    if not np.isfinite(out).all():
        raise Refused(f"{name}: a qr is not finite")
    if (np.abs(out) > 1).any():
        raise Refused(f"{name}: a qr lies outside [-1, 1]")
    if (out == out[0]).all():
        raise Refused(f"{name}: all qr values are equal")
    return out


def load_predictions(path, n):
    import pyarrow as pa
    import pyarrow.parquet as pq
    name = os.path.basename(path)
    try:
        tab = pq.ParquetFile(path).read()
    except Exception as e:
        raise Refused(f"{name}: unreadable ({type(e).__name__})")
    if sorted(tab.column_names) != ["qr", "row"] or tab.schema.field("row").type != pa.int64() \
            or tab.schema.field("qr").type != pa.float64():
        raise Refused(f"{name}: the columns must be exactly row (int64) and qr (float64); found "
                      + ", ".join(f"{f.name} ({f.type})" for f in tab.schema))
    if tab["row"].null_count or tab["qr"].null_count:
        raise Refused(f"{name}: a value is null")
    return check_values(name, n, tab["row"].to_numpy(), tab["qr"].to_numpy())


FORMS = {"predictions": r"predictions_seed([0-9]+)\.parquet", "reference": r"reference_seed([0-9]+)\.parquet",
         "single": r"single_seed([0-9]+)_net([0-9]+)\.parquet"}


def prediction_files(folder):
    """{group: paths in the order of their numbers}. Refuses any other file or folder named *.parquet."""
    if not os.path.isdir(folder):
        raise Refused(f"{folder} is not a folder")
    out = {g: {} for g in FORMS}
    for name in sorted(os.listdir(folder)):
        if not name.lower().endswith(".parquet"):
            continue
        for g, form in FORMS.items():
            m = re.fullmatch(form, name, re.A)
            if m:
                key = tuple(map(int, m.groups()))
                if key in out[g]:
                    raise Refused(f"{name}: another file has the same numbers")
                if not os.path.isfile(os.path.join(folder, name)):
                    raise Refused(f"{name} is a folder, not a file; write one Parquet file")
                out[g][key] = os.path.join(folder, name)
                break
        else:
            raise Refused(f"{name}: unexpected name; expected predictions_seed<k>.parquet, reference_seed<k>.parquet or single_seed<k>_net<m>.parquet")
    return {g: [v[k] for k in sorted(v)] for g, v in out.items()}


def seed_of(path):
    return int(re.search(r"_seed([0-9]+)", os.path.basename(path), re.A).group(1))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def read_text(folder, name):
    try:
        with open(os.path.join(folder, name), "rb") as f:
            raw = f.read()
    except OSError as e:
        raise Refused(f"{name} is missing or unreadable ({type(e).__name__})")
    if raw[:2] in (b"\xff\xfe", b"\xfe\xff"):
        raise Refused(f"{name} is UTF-16; save it as UTF-8")
    try:
        return raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        raise Refused(f"{name} is not UTF-8")


def no_repeats(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        names = [k for k, _ in pairs]
        raise ValueError(f"the key {next(k for k in names if names.count(k) > 1)!r} is repeated")
    return out


def no_constant(x):
    raise ValueError(f"{x} is not a JSON value")


def load_manifest(folder):
    try:
        m = json.loads(read_text(folder, "manifest.json"), object_pairs_hook=no_repeats, parse_constant=no_constant)
    except (ValueError, RecursionError) as e:
        raise Refused(f"manifest.json is not valid JSON ({e})")
    if not isinstance(m, dict):
        raise Refused("manifest.json is not an object")
    return m


def blank(x):
    return not isinstance(x, str) or not x.strip(BLANK)


def check_manifest(m):
    for key, allowed in (("fit_files", TRAIN), ("choose_files", VALIDATION)):
        if not isinstance(m.get(key), list):
            raise Refused(f"manifest.json: {key} must be a list of file names")
        for f in m[key]:
            if f != allowed:
                raise Refused(f"manifest.json: {key} lists {f!r}; only {allowed} is allowed")
    if not m["fit_files"]:
        raise Refused("manifest.json: fit_files is empty")
    info = m.get("outside_information")
    if not isinstance(info, list):
        raise Refused("manifest.json: outside_information must be a list; use [] if none was used")
    for x in info:
        if blank(x) or x.strip(BLANK).lower() in ("none", "no", "n/a", "nothing"):
            raise Refused(f"manifest.json: outside_information contains {x!r}; use [] if none was used")
    if type(m.get("recipe_only", False)) is not bool:
        raise Refused("manifest.json: recipe_only must be true or false")


def check_hashes(m, files):
    want = m.get("sha256")
    if not isinstance(want, dict):
        raise Refused("manifest.json: sha256 must list every prediction file (check.py <folder> --write-hashes writes it)")
    names = {os.path.basename(p): p for g in files.values() for p in g}
    for name in sorted(set(want) | set(names)):
        if name not in names:
            raise Refused(f"manifest.json: sha256 lists {name}, which is not in the folder")
        if name not in want:
            raise Refused(f"manifest.json: sha256 has no entry for {name}")
        if want[name] != sha256(names[name]):
            raise Refused(f"{name}: the SHA-256 differs from the manifest; the file is damaged or was changed")


def check_statement(text):
    lines = [x.strip(BLANK) for x in re.split(r"\r\n|\r|\n", text)]
    for k in "1234":
        if not any(x.startswith(k + ".") and x[2:].strip(BLANK) for x in lines):
            raise Refused(f"statement.txt: answer {k} is missing (a line that starts with '{k}.')")
    names = [x[7:].strip(BLANK) for x in lines if x.startswith("Signed:")]
    if not any(names):
        raise Refused("statement.txt: the signature is missing (a line 'Signed: <name>')")
    if any("<" in x or ">" in x or x.lower() in ("your name", "name") for x in names):
        raise Refused("statement.txt: the signature is a placeholder")


def check_equal(S, R, U, man):
    """No reference file may equal a submission file. Equal files within S or R need an explanation. Returns the equal pairs, also of U."""
    pairs = []
    for i, a in enumerate(S):
        for j, b in enumerate(R):
            if np.array_equal(a, b):
                raise Refused(f"submission file {i + 1} and reference file {j + 1} have the same qr")
    for tag, g in (("S", S), ("R", R), ("U", U)):
        pairs += [f"{tag}{i + 1}={tag}{j + 1}" for j in range(len(g)) for i in range(j) if np.array_equal(g[i], g[j])]
    runs = [p for p in pairs if p[0] != "U"]
    if runs and blank(man.get("equal_runs_explained")):
        raise Refused(f"files with the same qr: {', '.join(runs)}; if this is right, explain it in the manifest (equal_runs_explained)")
    return pairs


def warnings_of(tag, runs):
    """Signs of a careless mistake. They do not change the verdict."""
    out = []
    eps = [r.value("eps") for r in runs]
    for k, r in enumerate(runs):
        others = eps[:k] + eps[k + 1:]
        mean = math.fsum(others) / len(others) if others else 0.0
        for code, hit in (("eps_low", eps[k] < 0.001), ("auc_below_half", r.U2 < int(r.Ny[0]) * int(r.Ny[1])),
                          ("no_negative_qr", not (r.qr < 0).any()), ("two_values", len(np.unique(r.qr)) <= 2),
                          ("seed_far", len(runs) >= 3 and abs(eps[k] - mean) > 0.05 * abs(mean))):
            if hit:
                out.append(f"{tag}{k + 1}:{code}")
    return out


# ------------------------------------------------------------------ one run

def at_least(x, limit):
    """x >= limit for a decisive number. x is known to 1e-11, so a value closer than 2e-11 needs higher precision (SCORING.md section 9)."""
    if abs(x - limit) <= 2e-11:
        raise Undecided(f"a decisive number ({x!r}) is within 2e-11 of its limit {limit!r}; recompute with 30 digits")
    return x >= limit


def sign(a):
    return 1.0 if at_least(a, -TAU) else -1.0


def div(a, b):
    return a / b if b else None


class Run:
    """Counts (exact integers), sums and per-event influence values of one prediction file."""

    def __init__(self, qr, y, content, tracks):
        self.N = N = len(qr)
        self.y = y = y.astype(np.int64)
        r = np.abs(qr)
        self.r = r
        self.bin = np.where(qr == 0, NB, np.searchsorted(np.array(EDGES), r, side="right"))
        self.q = (qr > 0).astype(np.int64)
        self.s = np.where(qr == 0, 0, np.where(self.q == y, 1, -1))  # q*t
        self.member = np.stack([content == 0, content == 1, content == 2, tracks == 0, tracks == 1, tracks == 2])
        # counts[bin][q][y], bin 7 = untagged (there q is 0)
        self.n = np.bincount(self.bin * 4 + self.q * 2 + y, minlength=4 * (NB + 1)).reshape(NB + 1, 2, 2)
        self.Ny = np.bincount(y, minlength=2)
        # log loss
        self.qc = np.clip(qr, -QMAX, QMAX)
        self.loss = -np.log((1.0 + np.where(y == 1, self.qc, -self.qc)) / 2)
        # AUC: for each event, twice the number of events of the other class on its "wrong-order free" side
        _, inv = np.unique(qr, return_inverse=True)
        neg = np.bincount(inv, weights=1 - y).astype(np.int64)
        pos = np.bincount(inv, weights=y).astype(np.int64)
        below = np.cumsum(neg) - neg
        above = pos.sum() - np.cumsum(pos)
        self.place2 = np.where(y == 1, (2 * below + neg)[inv], (2 * above + pos)[inv])
        self.U2 = int(self.place2[y == 1].sum())
        self.qr = qr
        self._val = {}

    # binned efficiency and calibration on a subset of events (mask None = all)
    def _binned(self, mask):
        b = self.bin if mask is None else self.bin[mask]
        s = self.s if mask is None else self.s[mask]
        r = self.r if mask is None else self.r[mask]
        N = len(b)
        n = np.bincount(b, minlength=NB + 1)[:NB].tolist()
        good = np.bincount(b[s == 1], minlength=NB + 1)[:NB].tolist()
        S = [2 * g - k for g, k in zip(good, n)]  # sum of q*t
        order = np.argsort(b, kind="stable")
        ends = np.cumsum([0] + n)
        rs = r[order]
        A = [math.fsum(rs[ends[i]:ends[i + 1]].tolist() + [-S[i]]) for i in range(NB)]
        return N, n, S, A

    def subset(self, j):
        """j = None for all events, or a stratum index."""
        if j not in self._val:
            N, n, S, A = self._binned(None if j is None else self.member[j])
            ntag = sum(n)
            eps = math.fsum(S[i] * abs(S[i]) / (n[i] * N) for i in range(NB) if n[i]) if N else None
            C = div(math.fsum(abs(a) for a in A), ntag)
            self._val[j] = dict(N=N, n=n, S=S, A=A, ntag=ntag, eps=eps, C=C)
        return self._val[j]

    def value(self, name):
        kind, _, arg = name.partition(":")
        if kind == "eps":
            return self.subset(int(arg) if arg else None)["eps"]
        if kind == "C":
            return self.subset(int(arg) if arg else None)["C"]
        if kind == "loss":
            return math.fsum(self.loss.tolist()) / self.N
        if kind == "auc":
            return div(self.U2, 2 * int(self.Ny[0]) * int(self.Ny[1]))
        i = int(arg)
        n1, n0 = int(self.n[i, :, 1].sum()), int(self.n[i, :, 0].sum())  # true B0, true B0bar
        if kind == "adw":
            if not n1 or not n0:
                return None
            return abs(int(self.n[i, 0, 1]) / n1 - int(self.n[i, 1, 0]) / n0)
        if kind == "amu":
            N1, N0 = int(self.Ny[1]), int(self.Ny[0])
            return div(abs(n1 * N0 - n0 * N1), n1 * N0 + n0 * N1)
        if kind == "cbin":
            v = self.subset(None)
            return div(abs(v["A"][i]), v["n"][i])
        raise KeyError(name)

    def influence(self, name):
        """Per-event influence values, mean zero (SCORING.md section 6)."""
        kind, _, arg = name.partition(":")
        N = self.N
        if kind in ("eps", "C"):
            j = int(arg) if arg else None
            v = self.subset(j)
            if kind == "eps":
                D = np.array([v["S"][i] / v["n"][i] if v["n"][i] else 0.0 for i in range(NB)] + [0.0])[self.bin]
                out = D * np.abs(D) + 2 * np.abs(D) * (self.s - D) - v["eps"]
                scale = N / v["N"]
            else:
                sg = np.array([sign(a) for a in v["A"]] + [0.0])[self.bin]
                out = np.where(self.bin < NB, sg * (self.r - self.s) - v["C"], 0.0)
                scale = N / v["ntag"]
            return out * scale if j is None else np.where(self.member[j], out * scale, 0.0)
        if kind == "loss":
            return self.loss - self.value("loss")
        y = self.y
        if kind == "auc":
            A = self.value("auc")
            n1, n0 = int(self.Ny[1]), int(self.Ny[0])
            return np.where(y == 1, N / n1 * (self.place2 / (2 * n0) - A), N / n0 * (self.place2 / (2 * n1) - A))
        i = int(arg)
        here = self.bin == i
        n1, n0 = int(self.n[i, :, 1].sum()), int(self.n[i, :, 0].sum())
        if kind == "adw":
            k1, k0 = int(self.n[i, 0, 1]), int(self.n[i, 1, 0])
            sg = 1.0 if k1 * n0 >= k0 * n1 else -1.0
            wrong = self.s == -1
            return sg * N * np.where(here, np.where(y == 1, (wrong - k1 / n1) / n1, -(wrong - k0 / n0) / n0), 0.0)
        if kind == "amu":
            N1, N0 = int(self.Ny[1]), int(self.Ny[0])
            a, b = n1 / N1, n0 / N0
            sg = 1.0 if n1 * N0 >= n0 * N1 else -1.0
            return sg * 2 * N / (a + b) ** 2 * np.where(y == 1, b * (here - a) / N1, -a * (here - b) / N0)
        if kind == "cbin":
            v = self.subset(None)
            sg = sign(v["A"][i])
            return np.where(here, N / v["n"][i] * (sg * (self.r - self.s) - self.value(name)), 0.0)
        raise KeyError(name)

    def sigma(self, name):
        return stat_error(self.influence(name))


def stat_error(z):
    return math.sqrt(float(np.dot(z, z))) / len(z)


def eps_public(qr, y):
    """The calculation of the public evaluate.py. (None, None) where that program divides by zero."""
    r, tagflav, truth = np.abs(qr), np.ceil(qr) * 2 - 1, 2 * y.astype(np.int64) - 1
    edges = [0.0] + EDGES + [1.0]
    total, var = [], []
    for lo, hi in zip(edges[:-1], edges[1:]):
        k = (r > lo) & (r < hi)
        n = int(k.sum())
        if n == 0:
            return None, None
        w = int((tagflav[k] != truth[k]).sum()) / n
        e = n / len(qr)
        total.append(e * (1 - 2 * w) ** 2)
        var.append((4 * e * (1 - 2 * w)) ** 2 * w * (1 - w) / n)
    return math.fsum(total), math.sqrt(math.fsum(var))


def calibration_line(qc, y):
    """Maximum-likelihood fit (SCORING.md section 4). Returns a, b and their errors, or None."""
    q1, q0 = qc[y == 1], qc[y == 0]
    if not len(q1) or not len(q0) or q0.max() <= q1.min() or q1.max() <= q0.min():
        return None
    x = np.log(1 + qc) - np.log(1 - qc)

    def nll(a, b):
        z = a + b * x
        return math.fsum((np.logaddexp(0, z) - y * z).tolist())

    a, b = 0.0, 0.0
    cur = nll(a, b)
    for _ in range(500):
        z = a + b * x
        p = 1 / (1 + np.exp(-z))
        g = y - p
        v = p * (1 - p)
        g0, g1 = math.fsum(g.tolist()), math.fsum((g * x).tolist())
        h00, h01, h11 = math.fsum(v.tolist()), math.fsum((v * x).tolist()), math.fsum((v * x * x).tolist())
        det = h00 * h11 - h01 * h01
        da, db = (h11 * g0 - h01 * g1) / det, (h00 * g1 - h01 * g0) / det
        if max(abs(da), abs(db)) <= 1e-11 * (1 + abs(a) + abs(b)):
            return a, b, math.sqrt(h11 / det), math.sqrt(h00 / det)
        k = 1.0
        while k > 1e-9:
            new = nll(a + k * da, b + k * db)
            if new <= cur * (1 + 1e-13):
                break
            k /= 2
        a, b, cur = a + k * da, b + k * db, new
    raise RuntimeError("the calibration fit did not reach its tolerance")


# ------------------------------------------------------------------ comparisons

def t95(nu):
    """The 0.95 quantile of Student's t for real nu >= 1, polished by Newton steps on the distribution function."""
    t = float(stdtrit(nu, 0.95))
    c = math.exp(math.lgamma((nu + 1) / 2) - math.lgamma(nu / 2)) / math.sqrt(nu * math.pi) if nu < 1e5 else 0.3989422804014327
    for _ in range(3):
        t -= (float(stdtr(nu, t)) - 0.95) / (c * math.exp(-(nu + 1) / 2 * math.log1p(t * t / nu)))
    return t


def spread2(x):
    """Sample variance from pair differences; exactly 0 for identical values."""
    n = len(x)
    return math.fsum((x[i] - x[j]) ** 2 for i in range(n) for j in range(i)) / (n * (n - 1))


class Compare:
    """d(g) = mean(P) - (1+g) mean(Q) for one quantity, with sigma_d and t (SCORING.md section 7)."""

    def __init__(self, P, Q, name):
        self.p, self.q = [x.value(name) for x in P], [x.value(name) for x in Q]
        self.ok = None not in self.p + self.q
        if not self.ok:
            return
        self.mp, self.mq = math.fsum(self.p) / len(P), math.fsum(self.q) / len(Q)
        zp = sum(x.influence(name) for x in P) / len(P)
        zq = sum(x.influence(name) for x in Q) / len(Q)
        N = len(zp)
        zd = zp - zq
        self.zdiff2, self.dq, self.qq = (float(np.dot(a, b)) / N ** 2 for a, b in ((zd, zd), (zd, zq), (zq, zq)))
        self.zp, self.zq = zp, zq
        self.vp, self.vq = spread2(self.p) / len(P), spread2(self.q) / len(Q)

    def at(self, g):
        c = 1 + g
        d = self.mp - c * self.mq
        stat = self.zdiff2 if g == 0 else float(np.dot(self.zp - c * self.zq, self.zp - c * self.zq)) / len(self.zp) ** 2
        vq = c * c * self.vq
        var = stat + self.vp + vq
        den = self.vp ** 2 / (len(self.p) - 1) + vq ** 2 / (len(self.q) - 1)
        t = t95(min(var * var / den, NU_MAX) if den else NU_MAX)
        return d, math.sqrt(var), t

    def margin(self, g):
        d, s, t = self.at(g)
        return d - t * s

    def lower_bound(self):
        """Largest g in [-1, G] with margin(g) >= 0, by bisection. Uses the expanded square for speed."""
        def m(g):
            c = 1 + g
            stat = max(self.zdiff2 - 2 * g * self.dq + g * g * self.qq, 0.0)
            vq = c * c * self.vq
            var = stat + self.vp + vq
            den = self.vp ** 2 / (len(self.p) - 1) + vq ** 2 / (len(self.q) - 1)
            t = t95(min(var * var / den, NU_MAX) if den else NU_MAX)
            return self.mp - c * self.mq - t * math.sqrt(var)
        lo, hi = -1.0, self.mp / self.mq - 1
        if m(lo) < 0:
            return None
        while hi - lo > 1e-13:
            mid = (lo + hi) / 2
            if mid in (lo, hi):
                break
            if m(mid) >= 0:
                lo = mid
            else:
                hi = mid
        return lo


def condition_list():
    """L3 and L4: (name, direction in which the quantity gets worse, tolerance and hard limit as functions of the reference mean)"""
    out = [("loss", 1, lambda m: 0.0, lambda m: 0.01 * m), ("auc", -1, lambda m: 0.001, lambda m: 0.002),
           ("C", 1, lambda m: max(0.0, 0.01 - m), lambda m: max(0.01, 0.02 - 2 * m))]
    out += [(f"adw:{i}", 1, lambda m: 0.01, lambda m: 0.02) for i in range(NB)]
    out += [(f"amu:{i}", 1, lambda m: 0.01, lambda m: 0.02) for i in range(NB)]
    return out + [(f"eps:{j}", -1, lambda m: 0.01 * abs(m), lambda m: 0.02 * abs(m)) for j in range(6)]


def match_list():
    """L2: (name, direction in which the quantity gets worse, largest change for the worse of the mean, as a function of the standard mean)"""
    out = [("loss", 1, lambda m: 0.03 * m), ("auc", -1, lambda m: 0.01), ("C", 1, lambda m: 0.03)]
    out += [(f"{x}:{i}", 1, lambda m: 0.1) for x in ("adw", "amu") for i in range(NB)]
    return out + [(f"eps:{j}", -1, lambda m: 0.1 * abs(m)) for j in range(6)]


# ------------------------------------------------------------------ evaluation

def binom(k, n):
    return math.sqrt(k / n * (1 - k / n) / n) if n else None


def describe(run, rep, tag):
    """Full metric vector of one run (task.md section 7.3) into the flat report."""
    def put(key, v, u="none"):
        rep[f"{tag}.{key}"] = v
        if u != "none":
            rep[f"{tag}.{key}.err"] = u

    v = run.subset(None)
    N = run.N
    put("N", N)
    put("count", run.n.reshape(-1).tolist())
    put("auc_2U", run.U2)
    put("eps", v["eps"], run.sigma("eps"))
    put("eps_public", *eps_public(run.qr, run.y))
    put("tag", v["ntag"] / N, binom(v["ntag"], N))
    bad = [int(run.n[i, 0, 1] + run.n[i, 1, 0]) for i in range(NB)]
    put("w", div(sum(bad), v["ntag"]), binom(sum(bad), v["ntag"]))
    for y, name, q in ((1, "B0", 0), (0, "B0bar", 1)):
        k, m = int(run.n[:NB, q, y].sum()), int(run.n[:NB, :, y].sum())
        put(f"w_{name}", div(k, m), binom(k, m))
    put("C", v["C"], run.sigma("C") if v["ntag"] else None)
    fit = calibration_line(run.qc, run.y) or (None,) * 4
    put("cal_a", fit[0], fit[2])
    put("cal_b", fit[1], fit[3])
    both = run.Ny[0] and run.Ny[1]
    put("auc", run.value("auc"), run.sigma("auc") if both else None)
    put("loss", run.value("loss"), run.sigma("loss"))
    for i in range(NB):
        b, n = f"bin{i + 1}.", v["n"][i]
        put(b + "f", n / N, binom(n, N))
        put(b + "w", div(bad[i], n), binom(bad[i], n))
        put(b + "D", div(v["S"][i], n), 2 * binom(bad[i], n) if n else None)
        w, e = {}, {}
        for y, name, q in ((1, "B0", 0), (0, "B0bar", 1)):
            k, m, M = int(run.n[i, q, y]), int(run.n[i, :, y].sum()), int(run.Ny[y])
            w[y] = (div(k, m), binom(k, m))
            put(b + f"w_{name}", *w[y])
            put(b + f"eff_{name}", div(m, M), binom(m, M))
        ok = w[1][0] is not None and w[0][0] is not None
        put(b + "dw", w[1][0] - w[0][0] if ok else None, math.hypot(w[1][1], w[0][1]) if ok else None)
        n1, n0, N1, N0 = int(run.n[i, :, 1].sum()), int(run.n[i, :, 0].sum()), int(run.Ny[1]), int(run.Ny[0])
        mu = div(n1 * N0 - n0 * N1, n1 * N0 + n0 * N1)
        put(b + "mu", mu, run.sigma(f"amu:{i}") if mu is not None else None)
        put(b + "calib", run.value(f"cbin:{i}"), run.sigma(f"cbin:{i}") if n else None)
        for q, name in ((1, "plus"), (0, "minus")):
            m = (run.bin == i) & (run.q == q)
            nq = int(m.sum())
            if nq:
                diff = run.r[m] - run.s[m]
                a = math.fsum(run.r[m].tolist() + [-int(run.s[m].sum())])
                c = abs(a) / nq
                z = sign(a) * diff - c
                put(b + f"calib_{name}", c, math.sqrt(float(np.dot(z, z))) / nq)
            else:
                put(b + f"calib_{name}", None, None)
    for j, name in enumerate(STRATA):
        u = run.subset(j)
        p = f"stratum_{name}."
        put(p + "N", u["N"])
        put(p + "eps", u["eps"], run.sigma(f"eps:{j}") if u["N"] else None)
        k = (u["ntag"] - sum(u["S"])) // 2
        put(p + "w", div(k, u["ntag"]), binom(k, u["ntag"]))
        put(p + "C", u["C"], run.sigma(f"C:{j}") if u["ntag"] else None)


def budget_problem(man):
    """Same number of networks and at least the same training budget (task.md section 9). None if fine."""
    try:
        s, r = man["submission"], man["reference"]
        ms, mr, bs, br = (x[k] for k in ("networks_per_seed", "training_events_per_seed") for x in (s, r))
    except (KeyError, TypeError):
        return "number of networks or training budget not declared"
    if not all(type(x) is int and x >= 1 for x in (ms, mr, bs, br)):
        return "number of networks or training budget is not a positive integer"
    if ms != mr:
        return "the matched reference has a different number of networks"
    if br < bs:
        return "the matched reference has a smaller training budget"
    return None


def counts(T, R, i):
    """Bin i counts for |dw| and |mu|: at least 1% of the events in every file of the standard reference, or of R if there is none."""
    return all(100 * x.subset(None)["n"][i] >= x.N for x in T or R)


def nearly_empty(S, i):
    """Bin i has less than 1% of the events in every submission file, and every file has eps >= 0.8: |dw| and |mu| of this bin are not tested."""
    return all(100 * x.subset(None)["n"][i] < x.N for x in S) and at_least(min(x.value("eps") for x in S) - STRONG, -TAU)


def singles_problem(networks, reference_seeds, single_seeds, equal):
    """The single-network files must be complete: as many as declared for every reference seed, no others, no two equal. None if so."""
    out = []
    for k in reference_seeds:
        n = single_seeds.count(k)
        if n != networks:
            out.append(f"reference seed {k} has {n} single-network files, {networks} are needed (single_seed{k}_net<m>.parquet)")
    for k in sorted(set(single_seeds) - set(reference_seeds)):
        out.append(f"there are single-network files for seed {k}, but no reference file of this seed")
    out += [f"two single-network files have the same qr: {p}" for p in equal if p[0] == "U"]
    return "; ".join(out) or None


def average_differences(R, U, reference_seeds, single_seeds):
    """For each reference file the largest difference, over the events, from the average qr of its single networks."""
    out = []
    for r, k in zip(R, reference_seeds):
        nets = [u.qr for u, j in zip(U, single_seeds) if j == k]
        out.append(float(np.abs(r.qr - sum(nets) / len(nets)).max()))
    return out


def rms_differences(runs):
    """{(j, k): RMS difference of qr over all events} for all pairs j < k."""
    def rms(a, b):
        return math.sqrt(float(np.dot(a - b, a - b)) / len(a))
    return {(j, k): rms(runs[j].qr, runs[k].qr) for k in range(len(runs)) for j in range(k)}


def evaluate(y, content, tracks, S, R, T, man, U=(), reference_seeds=(), single_seeds=(), published=True):
    """S, R, T, U: lists of qr arrays (submission, matched reference, standard reference, single reference networks when the
    reference averages more than one). reference_seeds, single_seeds: the seed number of each R and U file (default: R 1, 2, ...). Returns the flat report."""
    if len(S) < 3:
        raise Refused(f"{len(S)} submission files are given, at least 3 are needed")
    equal = check_equal(S, R, U, man)
    S, R, T, U = ([Run(q, y, content, tracks) for q in g] for g in (S, R, T, U))
    rep = {"status": "scored"}
    for g, tag in ((S, "S"), (R, "R"), (T, "T")):
        for k, run in enumerate(g):
            describe(run, rep, f"{tag}{k + 1}")
    rep["equal_runs"] = equal
    rep["warnings"] = warnings_of("S", S) + warnings_of("R", R)
    rep["score"] = math.fsum(x.value("eps") for x in S) / len(S)
    notes, milestone = [], None

    def record(key, c, g):
        d, s, t = c.at(g)
        rep[key + ".d"], rep[key + ".sigma"], rep[key + ".t"] = d, s, t
        return d, s, t

    def not_below(key, group, share):
        """The test of refcheck: not significantly below the standard reference, and not more than the given share below it."""
        c = Compare(group, T, "eps")
        d, s, t = record(key, c, 0.0)
        rep[key + ".floor"] = d + share * c.mq
        near, floor = at_least(d + t * s, -TAU), at_least(rep[key + ".floor"], -TAU)
        rep[key + ".pass"] = near and floor

    rep["L1.d"] = rep["score"] - L1_VALUE
    rep["L1.pass"] = at_least(rep["L1.d"], -TAU)
    if rep["L1.pass"]:
        milestone = "L1"
    else:
        notes.append(f"L1 not reached: the mean eps {rep['score']:.6f} is below {L1_VALUE}")
    if T:
        c = Compare(S, T, "eps")
        d, s, t = record("L2", c, 0.0)   # for information, with the one-sided 95% bounds of the difference
        rep["L2.lower"], rep["L2.upper"] = d - t * s, d + t * s
        rep["L2.threshold"] = MATCH * c.mq
        rep["L2.margin"] = c.mp - rep["L2.threshold"]
        rep["L2.pass"] = at_least(rep["L2.margin"], -TAU)
        alike = True
        for name, worse, limit in match_list():
            key, i = "match." + name, int(name[4:]) if name[:3] in ("adw", "amu") else None
            if i is not None and (not counts(T, R, i) or nearly_empty(S, i)):
                rep[key + ".pass"] = None
                continue
            p, q = ([x.value(name) for x in g] for g in (S, T))
            if None in p + q:   # in a bin that counts this fails; any other undefined quantity is skipped
                rep[key + ".pass"] = None if i is None else False
                alike &= i is None
                continue
            mean = math.fsum(q) / len(q)
            rep[key + ".d"], rep[key + ".limit"] = math.fsum(p) / len(p) - mean, limit(mean)
            rep[key + ".pass"] = at_least(TAU, worse * rep[key + ".d"] - rep[key + ".limit"])
            alike &= rep[key + ".pass"]
        rep["match.pass"] = alike
        if rep["L2.pass"] and alike:
            milestone = "L2"
        if not rep["L2.pass"]:
            notes.append(f"L2 not reached: the mean eps {rep['score']:.6f} is below the threshold {rep['L2.threshold']:.6f}")
        if not alike:
            notes.append("L2 not reached: outside its limits: " + ", ".join(k[6:-5] for k, v in rep.items() if k.startswith("match.") and k != "match.pass" and v is False))
    else:
        notes.append("L2 not tested, no standard reference given")

    cap = None
    if len(R) < 3:
        cap = "fewer than 3 matched-reference files"
    elif budget_problem(man):
        cap = budget_problem(man)
    elif man.get("recipe_only"):
        cap = "declared as a recipe improvement"
    if len(R) >= 3:
        m = man["reference"].get("networks_per_seed") if isinstance(man.get("reference"), dict) else None
        singles = (R if m == 1 else U) if type(m) is int and m >= 1 else None
        problem = None
        if singles is not None and m > 1:
            seeds = list(reference_seeds) or list(range(1, len(R) + 1))
            problem = singles_problem(m, seeds, list(single_seeds), equal)
            if not problem:
                bad = []
                for i, (k, x) in enumerate(zip(seeds, average_differences(R, U, seeds, single_seeds))):
                    rep[f"R{i + 1}.average_difference"] = x
                    if not at_least(AVERAGE, x):
                        bad.append(f"reference seed {k} is not the average of its single networks: the largest difference in qr is {x:.3g}, allowed is {AVERAGE:g}")
                if T:
                    standard, single = rms_differences(T), rms_differences(U)
                    limit = SPREAD * math.fsum(standard.values()) / len(standard)
                    j, k = min(single, key=single.get)
                    rep["singles.rms_min"], rep["singles.rms_limit"] = single[j, k], limit
                    if not at_least(single[j, k] - limit, -TAU):
                        bad.append(f"two single networks are too similar: U{j + 1} (seed {single_seeds[j]}) and U{k + 1} (seed {single_seeds[k]}), "
                                   f"RMS difference of qr {single[j, k]:.3g}, at least {limit:.3g} is needed")
                problem = "; ".join(bad) or None
        if problem:
            cap = f"{cap}; {problem}" if cap else problem
        elif not T:
            notes.append("reference networks not compared with a standard reference, none given")
        elif singles is None:
            pass  # the budget rule already excludes the levels
        else:
            not_below("refcheck", singles, FLOOR if m == 1 else FLOOR_SINGLES)
            if not rep["refcheck.pass"]:
                cap = cap or "the reference networks are below the standard reference"
        good = {}
        for (prefix, Q), (name, worse, tol, hard) in itertools.product((("cond.", R), ("condT.", T)) if T else (("cond.", R),), condition_list()):
            good.setdefault(prefix, True)
            if name[:3] in ("adw", "amu") and nearly_empty(S, int(name[4:])):
                rep[prefix + name + ".pass"] = None
                continue
            c = Compare(S, Q, name)
            key = prefix + name
            if not c.ok:
                # In a bin that counts, a quantity that a file of either side lacks makes the condition fail. Any other undefined quantity is skipped.
                skip = name[:3] not in ("adw", "amu") or not counts(T, R, int(name[4:]))
                rep[key + ".pass"] = None if skip else False
                good[prefix] &= skip
                continue
            d, s, t = record(key, c, 0.0)
            change = worse * d
            limit = hard(c.mq) if name[0] != "a" or name == "auc" or counts(T, R, int(name[4:])) else None
            rep[key + ".tolerance"], rep[key + ".hard"] = tol(c.mq), limit
            small, noise = (at_least(TAU, x) for x in (change - tol(c.mq), change - t * s))
            bounded = limit is None or at_least(TAU, change - limit)
            rep[key + ".pass"] = bounded and (small or noise)
            good[prefix] &= rep[key + ".pass"]
        rep["conditions.pass"] = good["cond."]
        if T:
            rep["conditionsT.pass"] = good["condT."]
        c = Compare(S, R, "eps")
        positive = not at_least(M_MIN, c.mq)
        rep["m"] = c.mq
        rep["G"] = c.mp / c.mq - 1 if positive else None
        rep["G.lower"] = c.lower_bound() if positive else None
        for name, g in LEVELS:
            key = name.split()[0]
            d, s, t = record(key, c, g)
            rep[key + ".pass"] = at_least(d - t * s, -TAU) and positive
            if rep[key + ".pass"] and all(good.values()) and not cap:
                milestone = name
        for prefix, text in (("cond.", "matched"), ("condT.", "standard")):
            if not good.get(prefix, True):
                notes.append(f"a condition for L3 and above fails against the {text} reference")
    if cap:
        notes.append("no level above L2: " + cap)
    if not published:   # the official test file, but the folder of --standard is missing or is not the published one
        milestone = "L1" if rep["L1.pass"] else None
        notes.append("no level above L1: " + ("the files given with --standard are not the published standard reference (their SHA-256 differ from those in check.py)"
                                              if T else "the published standard reference was not given (--standard reference/standard)"))
    if man.get("outside_information"):
        milestone = None
        notes.append("no level: outside information is declared")
    if milestone is not None:
        notes.append("computed from submitted files this level is a claim; task.md section 12 says how it is verified")
    if milestone == "L4 candidate":
        notes.append("L4 also needs the physics conversion and confirmation on data")
    rep["milestone"] = milestone
    rep["notes"] = notes
    return rep


COST = ["parameters_trainable", "parameters_non_trainable", "model_size_bytes", "macs_full_event",
        "macs_mean_padding_skipped", "macs_tool", "latency_median_ms", "latency_p99_ms", "latency_spread_ms",
        "throughput_events_per_s", "throughput_spread", "hardware", "precision", "library_versions", "batch_size"]


def print_report(rep, man):
    for k, v in rep.items():
        if not k.endswith(".err"):
            e = rep.get(k + ".err")
            print(f"{k} = {'null' if v is None else v}" + (f" +- {e:.3g}" if e is not None else ""))
    cost = man.get("cost") if isinstance(man.get("cost"), dict) else {}
    vals = {k: man.get(k) for k in ("submission", "reference", "test_evaluations", "eps_without_id_columns")}
    vals.update({"cost." + k: cost.get(k) for k in COST})
    print("Declared by the submitter, not checked:")
    for k, v in vals.items():
        print(f"{k} = {'MISSING' if v is None else json.dumps(v)}")


def score_folder(folder, truth, standard=None, show=False):
    """Returns the verdict line and the report."""
    out = {"valid": False, "level": None, "verification": 0, "milestone": None, "score": None, "improves_record": False, "message": ""}
    try:
        man = load_manifest(folder)
        check_manifest(man)
        check_statement(read_text(folder, "statement.txt"))
        files = prediction_files(folder)
        if len(files["predictions"]) < 3:
            raise Refused(f"{len(files['predictions'])} predictions_seed<k>.parquet files are given, at least 3 are needed; the folder has: "
                          + ", ".join(sorted(os.listdir(folder))))
        check_hashes(man, files)
        y, content, tracks = load_truth(truth)
        n = len(y)
        S, R, U = ([load_predictions(p, n) for p in files[g]] for g in ("predictions", "reference", "single"))
        try:
            paths = prediction_files(standard)["predictions"] if standard else []
            T = [load_predictions(p, n) for p in paths]
        except Refused as e:
            raise SystemExit(f"the standard reference cannot be used: {e}")
        if standard and len(T) < 3:
            raise SystemExit("--standard needs at least 3 predictions_seed<k>.parquet files")
        official = n == OFFICIAL_ROWS and truth_digest(y, content, tracks) == OFFICIAL_TRUTH_SHA256
        published = len(paths) == len(STANDARD_SHA256) and {sha256(p) for p in paths} == STANDARD_SHA256
        rep = evaluate(y, content, tracks, S, R, T, man, U, *([seed_of(p) for p in files[g]] for g in ("reference", "single")), published=published or not official)
        rep["official_truth"], rep["published_standard"] = official, published if standard else None
        if show:
            print_report(rep, man)
        out["valid"] = True
        if official:
            out.update(score=rep["score"], milestone=rep["milestone"], message="; ".join(rep["notes"]))
        else:
            out["message"] = "pipeline test, no score: the truth file is not the official test file"
        if rep["equal_runs"]:
            out["message"] += "; files with the same qr: " + ", ".join(rep["equal_runs"]) + f" ({str(man.get('equal_runs_explained') or 'not explained').strip()})"
        if rep["warnings"]:
            out["message"] += "; WARNING, possible mistake: " + ", ".join(rep["warnings"])
    except Refused as e:
        out["message"], rep = f"refused: {e}", {"status": "refused"}
    except Undecided as e:
        out["valid"], out["message"], rep = True, f"undecided: {e}", {"status": "undecided"}
    return out, rep


def rerun_change(a, b, y):
    """Submitted and rerun qr of one file: (RMS change, largest change, relative change of eps, whether all are within the limits), SCORING.md section 11."""
    d = b - a
    rms, top = math.sqrt(math.fsum((d * d).tolist()) / len(d)), float(np.abs(d).max())
    none = np.zeros(len(y), np.uint8)
    old, new = (Run(q, y, none, none).value("eps") for q in (a, b))
    ok = [at_least(x, -TAU) for x in (RERUN_RMS - rms, RERUN_MAX - top, RERUN_EPS * old - abs(new - old))]
    return rms, top, div(new - old, old), all(ok)


def compare_rerun(folder, rerun, truth, standard=None):
    """The rerun test of SCORING.md section 11, for a submission that was scored. Returns the entries for the report."""
    rep = {}
    try:
        man = [{k: v for k, v in load_manifest(f).items() if k != "sha256"} for f in (folder, rerun)]
        if man[0] != man[1]:
            raise Refused("manifest.json differs in more than sha256")
        files = [{os.path.basename(p): p for g in prediction_files(f).values() for p in g} for f in (folder, rerun)]
        if set(files[0]) != set(files[1]):
            raise Refused("only one of the two folders has " + ", ".join(sorted(set(files[0]) ^ set(files[1]))))
        levels = []
        for f in (folder, rerun):
            out, r = score_folder(f, truth, standard)
            if r["status"] != "scored":
                rep["rerun.status"], rep["rerun.message"] = r["status"], out["message"].split(": ", 1)[1]
                return rep
            levels.append(r["milestone"])
        rep["rerun.score"], rep["rerun.milestone"] = r["score"], levels[1]
        y = load_truth(truth)[0]
        bad = []
        for name in files[0]:
            rms, top, eps, ok = rerun_change(*(load_predictions(f[name], len(y)) for f in files), y)
            rep.update({f"rerun.{name}.rms": rms, f"rerun.{name}.max": top, f"rerun.{name}.eps_change": eps, f"rerun.{name}.pass": ok})
            if not ok:
                bad.append(f"{name}: RMS change of qr {rms:.3g}, largest {top:.3g}, relative change of eps {0 if eps is None else eps:.3g}; "
                           f"allowed are {RERUN_RMS:g}, {RERUN_MAX:g} and {RERUN_EPS:g}")
        if levels[0] != levels[1] and levels[0] in [name for name, _ in LEVELS]:   # up to L2 the submitted level stands if the files agree
            bad.append(f"the level is {levels[0]} with the submitted files and {levels[1]} with the rerun files")
        rep["rerun.status"], rep["rerun.message"] = "differs" if bad else "agrees", "; ".join(bad)
    except Refused as e:
        rep["rerun.status"], rep["rerun.message"] = "refused", str(e)
    except Undecided as e:
        rep["rerun.status"], rep["rerun.message"] = "undecided", str(e)
    return rep


def write_hashes(folder):
    try:
        man = load_manifest(folder)
        man["sha256"] = {os.path.basename(p): sha256(p) for g in prediction_files(folder).values() for p in g}
    except Refused as e:
        print(f"refused: {e}")
        return 3
    path = os.path.join(folder, "manifest.json")
    with open(path + ".new", "w", encoding="utf-8") as f:
        json.dump(man, f, indent=2)
    os.replace(path + ".new", path)
    print(f"{path}: {len(man['sha256'])} hashes written")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("submission")
    ap.add_argument("--truth", help="the public test file")
    ap.add_argument("--write-hashes", action="store_true", help="write the SHA-256 of the prediction files into manifest.json and stop")
    ap.add_argument("--standard", help="folder with the published standard reference predictions")
    ap.add_argument("--report", help="write all computed values to this JSON file")
    ap.add_argument("--rerun", metavar="DIR", help="copy of the submission folder with the predictions of the rerun networks; compared with the submission")
    ap.add_argument("--verification", type=int, choices=(0, 1, 2), help="written into the verdict line; with --rerun the program sets it")
    a = ap.parse_args()
    if a.write_hashes:
        return write_hashes(a.submission)
    if not a.truth:
        ap.error("--truth is required")
    if a.rerun and a.verification is not None:
        ap.error("--rerun sets the verification itself")
    out, rep = score_folder(a.submission, a.truth, a.standard, show=True)
    out["verification"] = a.verification or 0
    code = {"scored": 0, "refused": 3, "undecided": 4}[rep["status"]]
    if a.rerun and not code:
        again = compare_rerun(a.submission, a.rerun, a.truth, a.standard)
        rep.update(again)
        for k, v in again.items():
            print(f"{k} = {'null' if v is None else v}")
        status = again["rerun.status"]
        code = {"agrees": 0, "refused": 3, "undecided": 4, "differs": 5}[status]
        if status == "agrees":
            out["verification"] = 1
            if out["score"] is not None:
                out["score"] = min(out["score"], again["rerun.score"])
        out["message"] = f"rerun {status}" + (f" ({again['rerun.message']})" if again["rerun.message"] else "") + (f"; {out['message']}" if out["message"] else "")
    if a.report:
        with open(a.report, "w", encoding="utf-8") as f:
            json.dump(rep, f, indent=0)
    print(json.dumps(out))
    return code


if __name__ == "__main__":
    sys.exit(main())
