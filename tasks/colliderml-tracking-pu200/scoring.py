"""Scoring core of the task colliderml-tracking-pu200. SCORING.md is the normative text; this file follows it.

Integer layer: `load_truth_arrays`, `check_prediction`, `score_event` turn one event into integer counts.
Exact layer:   `Metric`, `Level tables`, `decide` compare bounds with limits in rational arithmetic (no rounding).
"""
from decimal import Decimal, localcontext
from fractions import Fraction
import hashlib
import math

import numpy as np

SCORING_VERSION = "1.1.3"

# --- constants (SCORING.md section 3); binary64 values given in hexadecimal --------------------------------------
SINH2_ETA = [0.0] + [float.fromhex(h) for h in (
    "0x1.9f0e3f1bf5001p-2",    # sinh(0.6)^2
    "0x1.23a505baedde8p+1",    # sinh(1.2)^2
    "0x1.150124a3ca07dp+3",    # sinh(1.8)^2
    "0x1.de131844d2ce8p+4",    # sinh(2.4)^2
    "0x1.916e67db9b919p+6")]   # sinh(3.0)^2
PT2_EDGES = [1.0] + [float.fromhex(h) for h in (
    "0x1.558c7aeea7a4fp+2",    # (0.1 * 1000^(5/11))^2
    "0x1.2bcf8fc7a9a80p+4",    # k = 6
    "0x1.072c5cb9766e2p+6",    # k = 7
    "0x1.ce06a40143179p+7",    # k = 8
    "0x1.9590bf1035821p+9",    # k = 9
    "0x1.640125d58fd74p+11",   # k = 10
    "0x1.3880000000000p+13")]  # k = 11, exactly 100^2
RHO2_EDGES = [0.0, 4.0, 100.0, 900.0, 3600.0, 10000.0, 40000.0]   # mm^2; the last bin has no upper edge
MIN_HITS = 7
LEVELS_F = {"50": (2, 1), "75": (4, 3), "90": (10, 9), "100": (1, 1)}   # f = b/a is tested as a*m >= b*n
SELECTIONS = ("T", "P", "H")

T95 = {k: Fraction(v) for k, v in enumerate((
    "6.313752 2.919986 2.353363 2.131847 2.015048 1.943180 1.894579 1.859548 1.833113 1.812461 "
    "1.795885 1.782288 1.770933 1.761310 1.753050 1.745884 1.739607 1.734064 1.729133 1.724718 "
    "1.720743 1.717144 1.713872 1.710882 1.708141 1.705618 1.703288 1.701131 1.699127 1.697261").split(), 1)}
Z95 = Fraction("1.645")


class Refusal(Exception):
    """The submission is refused; the text is the reason."""


class BrokenEvent(Exception):
    """A particle table that lists one particle id twice."""


# --- truth ----------------------------------------------------------------------------------------------------------
def load_truth_arrays(hit_pid, particle_id, charge, vx, vy, vz, px, py, pz, vertex_primary, primary):
    """Truth of one event. `hit_pid` is in the hit order used by the predictions."""
    hit_pid = np.asarray(hit_pid, dtype=np.uint64)
    pid = np.asarray(particle_id, dtype=np.uint64)
    order = np.argsort(pid, kind="stable")
    pid = pid[order]
    if len(pid) > 1 and np.any(pid[1:] == pid[:-1]):
        raise BrokenEvent("a particle id occurs twice in the particle table")
    row = np.minimum(np.searchsorted(pid, hit_pid), max(len(pid) - 1, 0))
    known = pid[row] == hit_pid if len(pid) else np.zeros(len(hit_pid), dtype=bool)
    row = np.where(known, row, -1)              # -1: a hit whose particle id is not in the table belongs to no particle
    n_p = np.bincount(row[known], minlength=len(pid)).astype(np.int64)
    # widen float32 -> binary64 exactly, before any arithmetic
    c, x, y, z, ax, ay, az = (np.asarray(a, dtype=np.float32).astype(np.float64)[order]
                              for a in (charge, vx, vy, vz, px, py, pz))
    vtx = np.asarray(vertex_primary).astype(np.int64)[order]
    prim = np.asarray(primary).astype(bool)[order]
    pt2 = ax * ax + ay * ay
    pz2 = az * az
    rho2 = x * x + y * y
    charged = ((c < 0.0) | (c > 0.0)) & (pt2 >= 1.0) & (pz2 < SINH2_ETA[5] * pt2)
    P = charged & prim & (rho2 < 4.0) & (np.abs(z) < 200.0) & (n_p >= 1)
    sel = {"P": P, "T": P & (n_p >= MIN_HITS), "H": P & (vtx == 1), "D": charged & (n_p >= MIN_HITS)}
    pt_bin = np.full(len(pid), -1, dtype=np.int64)
    for k in range(7):
        pt_bin[(pt2 >= PT2_EDGES[k]) & (pt2 < PT2_EDGES[k + 1])] = k
    eta_bin = np.full(len(pid), -1, dtype=np.int64)
    for k in range(5):
        eta_bin[(pz2 >= SINH2_ETA[k] * pt2) & (pz2 < SINH2_ETA[k + 1] * pt2)] = k
    rho_bin = np.full(len(pid), -1, dtype=np.int64)
    for k, e in enumerate(RHO2_EDGES):
        rho_bin[rho2 >= e] = k
    return {"hit_particle": row.astype(np.int64), "n_p": n_p, "sel": sel, "pt_bin": pt_bin, "eta_bin": eta_bin,
            "rho_bin": rho_bin, "pt2": pt2, "pz2": pz2, "rho2": rho2, "vz": z, "particle_id": pid}


# --- predictions ----------------------------------------------------------------------------------------------------
def check_prediction(n_hits, hit, track, rank, rank_null=None):
    """Refuse a malformed event. Returns (hit, track_index, rank_of_track, label_of_track) of rows with a track."""
    hit = np.asarray(hit)
    track = np.asarray(track, dtype=np.int64)
    rank = np.asarray(rank, dtype=np.int64)
    if len(hit) and (int(hit.max()) >= n_hits or int(hit.min()) < 0):
        raise Refusal("unknown hit")
    hit = hit.astype(np.int64)
    if np.any(track < -1):
        raise Refusal("a track label is below -1")
    on = track >= 0
    if rank_null is not None and np.any(np.asarray(rank_null)[on]):
        raise Refusal("track_rank is missing for a track")
    seen_off = np.zeros(n_hits, dtype=np.int64)
    np.add.at(seen_off, hit[~on], 1)
    if np.any(seen_off > 1):
        raise Refusal("a (event, hit, track) triple is repeated")
    h, t, r = hit[on], track[on], rank[on]
    seen_on = np.zeros(n_hits, dtype=bool)
    seen_on[h] = True
    if np.any(seen_on & (seen_off > 0)):
        raise Refusal("a hit has both a -1 row and a track row")
    if not np.all(seen_on | (seen_off > 0)):
        raise Refusal("a hit is missing")
    if np.any(r < 1):
        raise Refusal("a track_rank is below 1")
    labels, ti = np.unique(t, return_inverse=True)
    ti = ti.reshape(-1)
    if len(np.unique(ti * n_hits + h)) != len(h):
        raise Refusal("a (event, hit, track) triple is repeated")
    lo = np.full(len(labels), np.iinfo(np.int64).max)
    hi = np.full(len(labels), np.iinfo(np.int64).min)
    np.minimum.at(lo, ti, r)
    np.maximum.at(hi, ti, r)
    if np.any(lo != hi):
        raise Refusal("a track has two ranks")
    if len(np.unique(lo)) != len(lo):
        raise Refusal("two tracks of an event share a rank")
    return h, ti, lo, labels


def tracks_key(h, t, n_tracks):
    """Equal for two lists of scored tracks exactly if the sets of tracks are equal (labels and ranks ignored)."""
    o = np.lexsort((h, t))
    cut = np.searchsorted(t[o], np.arange(n_tracks + 1))
    h = h[o].astype("<i8")
    return hashlib.sha256(b"".join(sorted(hashlib.sha256(h[cut[k]:cut[k + 1]].tobytes()).digest() for k in range(n_tracks)))).digest()


def clean_up(h, ti, rank, n_hits, enabled=True):
    """Tracks kept after the 7-hit cut and the duplicate clean-up, as indices into `rank`. `enabled=False` skips the
    clean-up but not the cut; no verdict uses it (SCORING.md section 4)."""
    n_t = np.bincount(ti, minlength=len(rank))
    long_enough = n_t >= MIN_HITS
    if not enabled:
        return np.flatnonzero(long_enough)
    rows = long_enough[ti]
    h, ti = h[rows], ti[rows]
    mult = np.bincount(h, minlength=n_hits)
    shares = np.zeros(len(rank), dtype=bool)
    shares[ti[mult[h] > 1]] = True              # tracks without a shared hit are always kept
    keep = long_enough.copy()
    if shares.any():
        rows = shares[ti]
        hs, ts = h[rows], ti[rows]
        o = np.argsort(ts, kind="stable")
        hs, ts = hs[o], ts[o]
        start = np.searchsorted(ts, np.arange(len(rank) + 1))
        kept_on_hit = {}
        cand = np.flatnonzero(shares)
        for t in cand[np.argsort(rank[cand], kind="stable")].tolist():
            hits = hs[start[t]:start[t + 1]].tolist()
            overlap = {}
            for x in hits:
                for k in kept_on_hit.get(x, ()):
                    overlap[k] = overlap.get(k, 0) + 1
            if overlap and 2 * max(overlap.values()) > len(hits):
                keep[t] = False
            else:
                for x in hits:
                    kept_on_hit.setdefault(x, []).append(t)
    return np.flatnonzero(keep)


COUNT_NAMES = (["events", "tracks", "fakes"]
               + [f"N_{s}" for s in SELECTIONS] + [f"M_{s}_{f}" for s in SELECTIONS for f in LEVELS_F]
               + [f"L_{s}" for s in SELECTIONS]
               + ["N_hi", "M_hi_50", "M_hi_90", "L_hi"]
               + [f"{q}_pt{k}" for k in range(7) for q in ("N", "M50", "M90")]
               + [f"{q}_eta{k}" for k in range(5) for q in ("N", "M50", "M90")]
               + [f"{q}_rho{k}" for k in range(7) for q in ("N", "M50", "M90")])
INDEX = {n: i for i, n in enumerate(COUNT_NAMES)}
SUM_NAMES = [f"{q}_{s}" for s in SELECTIONS for q in ("purity", "completeness")]


def score_event(truth, hit, track, rank, rank_null=None, cleanup=True, with_key=False):
    """Integer counts (COUNT_NAMES) and the reported float sums (SUM_NAMES) of one event; with `with_key` also tracks_key."""
    n_hits = len(truth["hit_particle"])
    h, ti, rk, _ = check_prediction(n_hits, hit, track, rank, rank_null)
    kept = clean_up(h, ti, rk, n_hits, cleanup)
    n_particles = len(truth["n_p"])
    new = np.full(len(rk), -1, dtype=np.int64)
    new[kept] = np.arange(len(kept))
    t = new[ti]
    rows = t >= 0
    same = tracks_key(h[rows], t[rows], len(kept)) if with_key else None
    t, p = t[rows], truth["hit_particle"][h[rows]]
    n_t = np.bincount(t, minlength=len(kept)).astype(np.int64)
    t, p = t[p >= 0], p[p >= 0]                 # hits of no particle count in n_t only
    key, m = np.unique(t * max(n_particles, 1) + p, return_counts=True)
    kt, kp = key // max(n_particles, 1), key % max(n_particles, 1)
    order = np.lexsort((kp, -m, kt))            # most hits first; a tie goes to the smaller particle id
    first = np.unique(kt[order], return_index=True)[1]
    major, m_major = np.zeros(len(kept), dtype=np.int64), np.zeros(len(kept), dtype=np.int64)
    major[kt[order][first]], m_major[kt[order][first]] = kp[order][first], m[order][first]
    p, m = major, m_major                       # m = 0 for a track without any known particle: never matched
    n_p = truth["n_p"][p] if n_particles else np.zeros(len(kept), dtype=np.int64)
    matched = {f: (a * m >= b * n_t) & (a * m >= b * n_p) for f, (a, b) in LEVELS_F.items()}
    found = {}
    for f in LEVELS_F:
        found[f] = np.zeros(n_particles, dtype=bool)
        found[f][p[matched[f]]] = True
    c = {"events": 1, "tracks": len(kept), "fakes": int(len(kept) - matched["50"].sum())}
    sums = {}
    loose_p = p[matched["50"]]
    pur = (m / np.maximum(n_t, 1))[matched["50"]]
    com = (m / np.maximum(n_p, 1))[matched["50"]]
    for s in SELECTIONS:
        w = truth["sel"][s]
        c[f"N_{s}"] = int(w.sum())
        for f in LEVELS_F:
            c[f"M_{s}_{f}"] = int((w & found[f]).sum())
        on = w[loose_p]
        c[f"L_{s}"] = int(on.sum())
        sums[f"purity_{s}"] = math.fsum(pur[on].tolist())
        sums[f"completeness_{s}"] = math.fsum(com[on].tolist())
    T, D = truth["sel"]["T"], truth["sel"]["D"]
    hi = T & (truth["pt_bin"] >= 3)
    c.update(N_hi=int(hi.sum()), M_hi_50=int((hi & found["50"]).sum()), M_hi_90=int((hi & found["90"]).sum()),
             L_hi=int(hi[loose_p].sum()))
    for name, sel, bins, nb in (("pt", T, truth["pt_bin"], 7), ("eta", T, truth["eta_bin"], 5),
                                ("rho", D, truth["rho_bin"], 7)):
        for q, w in (("N", sel), ("M50", sel & found["50"]), ("M90", sel & found["90"])):
            b = np.bincount(bins[w & (bins >= 0)], minlength=nb)
            for k in range(nb):
                c[f"{q}_{name}{k}"] = int(b[k])
    out = np.array([c[n] for n in COUNT_NAMES], dtype=np.int64), np.array([sums[n] for n in SUM_NAMES])
    return (*out, same) if with_key else out


# --- metrics: ratios of sums of integers ----------------------------------------------------------------------------
# name: (unit, numerator, denominator); numerator and denominator are {count name: integer factor}
METRICS = {"eff_T_90": ("%", {"M_T_90": 1}, {"N_T": 1}),
           "eff_high_pT_90": ("%", {"M_hi_90": 1}, {"N_hi": 1}),
           "eff_T_50": ("%", {"M_T_50": 1}, {"N_T": 1}),
           "fake_rate": ("%", {"fakes": 1}, {"tracks": 1}),
           "fakes_per_event": ("", {"fakes": 1}, {"events": 1}),
           "duplicate_rate_T": ("%", {"L_T": 1, "M_T_50": -1}, {"L_T": 1}),
           "duplicates_per_event_T": ("", {"L_T": 1, "M_T_50": -1}, {"events": 1}),
           "duplicate_rate_high_pT": ("%", {"L_hi": 1, "M_hi_50": -1}, {"L_hi": 1})}
for _s in SELECTIONS:
    for _f in LEVELS_F:
        METRICS.setdefault(f"eff_{_s}_{_f}", ("%", {f"M_{_s}_{_f}": 1}, {f"N_{_s}": 1}))
for _s in ("P", "H"):
    METRICS[f"duplicate_rate_{_s}"] = ("%", {f"L_{_s}": 1, f"M_{_s}_50": -1}, {f"L_{_s}": 1})
    METRICS[f"duplicates_per_event_{_s}"] = ("", {f"L_{_s}": 1, f"M_{_s}_50": -1}, {"events": 1})
for _v, _n in (("pt", 7), ("eta", 5), ("rho", 7)):
    for _k in range(_n):
        for _f in ("50", "90"):
            METRICS[f"eff_{_v}{_k}_{_f}"] = ("%", {f"M{_f}_{_v}{_k}": 1}, {f"N_{_v}{_k}": 1})
METRICS["tracks_per_event"] = ("", {"tracks": 1}, {"events": 1})


class Metric:
    """Exact mean and variance of one metric over runs. `counts` is a list of int64 arrays (events, COUNT_NAMES)."""

    def __init__(self, name, counts):
        self.name = name
        self.unit, num, den = METRICS[name]
        self.n = len(counts)
        self.N = len(counts[0])
        A = [sum(f * c[:, INDEX[k]] for k, f in num.items()) for c in counts]
        B = [sum(f * c[:, INDEX[k]] for k, f in den.items()) for c in counts]
        SA, SB = [int(a.sum()) for a in A], [int(b.sum()) for b in B]
        self.null = any(b == 0 for b in SB)
        self.sums = list(zip(SA, SB))
        if self.null:
            return
        R = [Fraction(a, b) for a, b in self.sums]
        self.runs = R
        self.mean = sum(R) / self.n
        self.s2 = sum((r - self.mean) ** 2 for r in R) / (self.n - 1) if self.n > 1 else Fraction(0)
        self.b2 = self.var = None                   # one event: no event error, so no bound
        if self.N > 1:
            tot = Fraction(0)
            for k in range(self.n):
                for q in range(self.n):
                    tot += (int(A[k] @ A[q]) - R[q] * int(A[k] @ B[q]) - R[k] * int(B[k] @ A[q])
                            + R[k] * R[q] * int(B[k] @ B[q])) / (SB[k] * SB[q])
            self.b2 = Fraction(self.N, self.N - 1) * tot / self.n ** 2
            self.var = self.s2 / self.n + self.b2
        self.q = T95[min(self.n - 1, 30)] if self.n > 1 else Z95
        self.scale = 100 if self.unit == "%" else 1

    def meets(self, side, limit, use_mean=False):
        """side '>=': lower bound (or mean) >= limit; '<=': upper bound (or mean) <= limit. Exact."""
        if self.null:
            return False
        gap = self.mean * self.scale - Fraction(limit)
        if side == "<=":
            gap = -gap
        if use_mean:
            return gap >= 0
        if self.b2 is None:
            return False
        return gap >= 0 and gap * gap >= self.q ** 2 * self.var * self.scale ** 2

    def report(self):
        if self.null:
            return {"value": None, "unit": self.unit, "numerators_denominators": self.sums}
        out = {"value": to_float(self.mean * self.scale), "unit": self.unit, "numerators_denominators": self.sums,
               "runs": [to_float(r * self.scale) for r in self.runs], "seed_sd": to_float(self.s2, self.scale)}
        out["event_error"] = None if self.b2 is None else to_float(self.b2, self.scale)
        out.update(lower95=self.bound(-1), upper95=self.bound(+1))
        return out

    def bound(self, sign):
        if self.null or self.var is None:
            return None
        with localcontext() as ctx:
            ctx.prec = 50
            w = _dec(self.q) * _dec(self.var).sqrt()
            return float((_dec(self.mean) + sign * w) * self.scale)


def _dec(f):
    return Decimal(f.numerator) / Decimal(f.denominator)


def to_float(f, sqrt_scale=None):
    """Nearest binary64 of a rational, or of scale * sqrt(rational)."""
    if sqrt_scale is None:
        return f.numerator / f.denominator
    with localcontext() as ctx:
        ctx.prec = 50
        return float(_dec(f).sqrt() * sqrt_scale)


class Throughput:
    """R in events per second from integer nanoseconds of the passes."""

    def __init__(self, pass_ns, events):
        r = [Fraction(events * 10 ** 9, t) for t in pass_ns]
        self.n = len(r)
        self.mean = sum(r) / self.n
        self.var = sum((x - self.mean) ** 2 for x in r) / (self.n - 1) / self.n
        self.q = T95[self.n - 1]

    def meets(self, limit):
        gap = self.mean - Fraction(limit)
        return gap >= 0 and gap * gap >= self.q ** 2 * self.var

    def report(self):
        with localcontext() as ctx:
            ctx.prec = 50
            w = _dec(self.q) * _dec(self.var).sqrt()
            return {"R": to_float(self.mean), "lower95": float(_dec(self.mean) - w)}


# --- level tables of task.md section 9 --------------------------------------------------------------------------------
def _table(rows):
    return {lev: [(m, side, lim[i]) for m, side, lim in rows if lim[i] is not None]
            for i, lev in enumerate(("L1", "L2", "L3", "L4"))}


ACCURACY = _table([
    ("eff_T_90", ">=", ("82.8", "92.55", "94.3", "97.5")),
    ("eff_high_pT_90", ">=", (None, "89.9", "89.9", "93.2")),
    ("eff_T_50", ">=", ("95.9", "98.4", "98.4", "98.4")),
    ("fake_rate", "<=", ("3.4", "0.475", "0.475", "0.475")),
    ("fakes_per_event", "<=", ("52", "4.33", "4.33", "4.33")),
    ("duplicate_rate_T", "<=", ("0.606",) * 4),
    ("duplicates_per_event_T", "<=", ("5.09",) * 4),
    ("duplicate_rate_high_pT", "<=", (None, "0.20", "0.20", "0.20"))])
ETA_LIMITS = ("93.03", "91.52", "86.16", "93.39", "95.65")      # Accuracy L2 to L4, mean over runs
SPEED = _table([
    ("eff_T_90", ">=", ("91.7", "91.7", "92.3", "92.3")),
    ("eff_high_pT_90", ">=", ("85.9", "85.9", "89.9", "89.9")),
    ("eff_T_50", ">=", ("98.4",) * 4),
    ("fake_rate", "<=", ("1.4", "1.4", "0.475", "0.475")),
    ("fakes_per_event", "<=", ("22.9", "22.9", "4.33", "4.33")),
    ("duplicate_rate_T", "<=", ("0.606",) * 4),
    ("duplicates_per_event_T", "<=", ("5.09",) * 4)])
SPEED_R = {"L1": "3.6", "L2": "8", "L3": "100", "L4": "1000"}
AGREE_METRICS = ("eff_T_90", "eff_high_pT_90", "eff_T_50", "fake_rate", "duplicate_rate_T")
AGREE_PP = Fraction("0.1")


def decide(track, metrics, throughput=None, public_weights=False):
    """Highest level whose every line holds (None if L1 fails), and the failed lines of each level."""
    failed = {}
    for lev in ("L1", "L2", "L3", "L4"):
        bad = []
        use_mean = track == "accuracy" and lev == "L2"
        for m, side, lim in (ACCURACY if track == "accuracy" else SPEED)[lev]:
            if not metrics[m].meets(side, lim, use_mean):
                bad.append(f"{m} {side} {lim}")
        if track == "accuracy" and lev != "L1":
            for k, lim in enumerate(ETA_LIMITS):
                if not metrics[f"eff_eta{k}_90"].meets(">=", lim, True):
                    bad.append(f"eff_eta{k}_90 >= {lim} (mean)")
            if public_weights:
                bad.append("public weights or outputs count for L1 only")
        if track == "speed" and (throughput is None or not throughput.meets(SPEED_R[lev])):
            bad.append(f"R >= {SPEED_R[lev]}")
        failed[lev] = bad
    return achieved({lev: not bad for lev, bad in failed.items()}), failed


def achieved(levels):
    """Highest level that holds, from {level: True or False}; a level does not need the lower ones."""
    return max((lev for lev, ok in levels.items() if ok), default=None)


def exact(x):
    """A record value: decimal text, or a JSON number read as its shortest decimal."""
    return Fraction(x if isinstance(x, str) else repr(x))


def improves_record(track, level, metric, throughput, old):
    """`old` is {"mean", "level"} (accuracy) or {"R", "level"} (speed), or None if there is no record."""
    if level not in ("L2", "L3", "L4"):
        return False
    if old is None:
        return True
    if track == "accuracy":                          # the bound must be strictly above the record's mean
        if metric.null or metric.var is None:
            return False
        gap = metric.mean * metric.scale - exact(old["mean"])
        return gap > 0 and gap * gap > metric.q ** 2 * metric.var * metric.scale ** 2
    return level > old["level"] or throughput.meets(Fraction("1.2") * exact(old["R"]))


def agrees(p, q):
    """Two metrics in percent agree within 0.1 percentage points (limit included), or both are null."""
    if p.null or q.null:
        return p.null and q.null
    return abs(p.mean - q.mean) * 100 <= AGREE_PP


def nearest_rank(values, q):
    """The smallest value with at least q percent of the values at or below it."""
    v = sorted(values)
    return v[max(0, -(-q * len(v) // 100) - 1)]
