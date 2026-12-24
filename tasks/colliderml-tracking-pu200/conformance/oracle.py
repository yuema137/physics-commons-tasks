"""Slow, literal version of SCORING.md in plain Python (standard library only). It makes and checks the vectors.

It shares no code with scoring.py and uses other algorithms (sets and fractions). It was written by the same author, so
it does not replace the second implementation that somebody else is to write.
"""
import hashlib
import json
import re
import struct
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 80
FS = {"50": Fraction(1, 2), "75": Fraction(3, 4), "90": Fraction(9, 10), "100": Fraction(1)}


def sinh2(eta):
    e = Decimal(eta).exp()
    return ((e - 1 / e) / 2) ** 2


def pt_edge2(k):
    """(0.1 * 1000^(k/11))^2"""
    return (Decimal("0.1") * (Decimal(1000).ln() * k / 11).exp()) ** 2


ETA2 = [float(sinh2(x)) for x in ("0", "0.6", "1.2", "1.8", "2.4", "3")]
PT2 = [1.0] + [float(pt_edge2(k)) for k in range(5, 11)] + [10000.0]
RHO = [0, 2, 10, 30, 60, 100, 200]


def f32(x):
    return struct.unpack("<f", struct.pack("<f", x))[0]


def classify(p, n_p):
    """Selections and bins of one particle; p holds binary32 values."""
    pt2 = p["px"] * p["px"] + p["py"] * p["py"]
    pz2 = p["pz"] * p["pz"]
    rho2 = p["vx"] * p["vx"] + p["vy"] * p["vy"]
    ch = (p["charge"] < 0 or p["charge"] > 0) and pt2 >= 1.0 and pz2 < ETA2[5] * pt2
    P = ch and p["primary"] and rho2 < 4.0 and -200.0 < p["vz"] < 200.0 and n_p >= 1
    return {"P": P, "T": P and n_p >= 7, "H": P and p["vertex_primary"] == 1, "D": ch and n_p >= 7,
            "pt": next((k for k in range(7) if PT2[k] <= pt2 < PT2[k + 1]), -1),
            "eta": next((k for k in range(5) if ETA2[k] * pt2 <= pz2 < ETA2[k + 1] * pt2), -1),
            "rho": max((k for k in range(7) if rho2 >= RHO[k] ** 2), default=-1)}


def valid(n_hits, rows):
    """rows: (hit, track, rank) with rank None if null."""
    if len({(h, t) for h, t, _ in rows}) != len(rows):
        return False
    if any(not 0 <= h < n_hits or t < -1 for h, t, _ in rows):
        return False
    if any(t >= 0 and (r is None or r < 1) for _, t, r in rows):
        return False
    on, off = {h for h, t, _ in rows if t >= 0}, {h for h, t, _ in rows if t == -1}
    if on & off or on | off != set(range(n_hits)):
        return False
    pairs = {(t, r) for _, t, r in rows if t >= 0}
    return len(pairs) == len({t for t, _ in pairs}) == len({r for _, r in pairs})


def valid_file(events, rows):
    """events: {label: number of hits}; rows: (label, hit, track, rank), None for a null."""
    small = lambda x: x is None or -2 ** 63 <= x < 2 ** 63
    if any(None in r[:3] or not small(r[2]) or not small(r[3]) for r in rows):
        return False
    if {r[0] for r in rows} != set(events):
        return False
    return all(valid(n, [r[1:] for r in rows if r[0] == e]) for e, n in events.items())


def kept_tracks(rows, cleanup=True):
    tracks = {}
    for h, t, r in rows:
        if t >= 0:
            tracks.setdefault((r, t), set()).add(h)
    kept = []
    for key in sorted(tracks):
        s = tracks[key]
        if len(s) >= 7 and not (cleanup and any(Fraction(len(s & k[1]), len(s)) > Fraction(1, 2) for k in kept)):
            kept.append((key[1], s))
    return kept


def score(event, rows, cleanup=True):
    hp, parts = event["hit_particle_id"], {p["particle_id"]: p for p in event["particles"]}
    if len(parts) != len(event["particles"]):
        return None                                     # a particle id occurs twice: the program stops
    hits_of = {i: {h for h, x in enumerate(hp) if x == i} for i in parts}
    cls = {i: classify(p, len(hits_of[i])) for i, p in parts.items()}
    kept = kept_tracks(rows, cleanup)
    match = {f: [] for f in FS}                         # particle of each matched track
    fakes = 0
    pur_com = []
    for _, s in kept:
        best = min(parts, key=lambda i: (-len(s & hits_of[i]), i))
        m = len(s & hits_of[best])
        pur, com = Fraction(m, len(s)), Fraction(m, len(hits_of[best]))
        for f, v in FS.items():
            if pur >= v and com >= v:
                match[f].append(best)
        if not (pur >= FS["50"] and com >= FS["50"]):
            fakes += 1
        else:
            pur_com.append((best, pur, com))
    c = {"events": 1, "tracks": len(kept), "fakes": fakes}
    sums = {}
    for s in "TPH":
        mem = {i for i in parts if cls[i][s]}
        c[f"N_{s}"] = len(mem)
        for f in FS:
            c[f"M_{s}_{f}"] = len(mem & set(match[f]))
        c[f"L_{s}"] = sum(i in mem for i in match["50"])
        sums[f"purity_{s}"] = sum((p for i, p, _ in pur_com if i in mem), Fraction(0))
        sums[f"completeness_{s}"] = sum((q for i, _, q in pur_com if i in mem), Fraction(0))
    hi = {i for i in parts if cls[i]["T"] and 3 <= cls[i]["pt"] <= 6}
    c.update(N_hi=len(hi), M_hi_50=len(hi & set(match["50"])), M_hi_90=len(hi & set(match["90"])),
             L_hi=sum(i in hi for i in match["50"]))
    for b, n, s in (("pt", 7, "T"), ("eta", 5, "T"), ("rho", 7, "D")):
        for k in range(n):
            mem = {i for i in parts if cls[i][s] and cls[i][b] == k}
            c[f"N_{b}{k}"] = len(mem)
            c[f"M50_{b}{k}"] = len(mem & set(match["50"]))
            c[f"M90_{b}{k}"] = len(mem & set(match["90"]))
    return c, sums, [t for t, _ in kept]


T95 = dict(enumerate("6.313752 2.919986 2.353363 2.131847 2.015048 1.943180 1.894579 1.859548 1.833113 1.812461 "
                     "1.795885 1.782288 1.770933 1.761310 1.753050 1.745884 1.739607 1.734064 1.729133 1.724718 "
                     "1.720743 1.717144 1.713872 1.710882 1.708141 1.705618 1.703288 1.701131 1.699127 1.697261".split(), 1))


def quantile(n):
    return Fraction("1.645") if n == 1 else Fraction(T95[min(n - 1, 30)])


def metric(A, B):
    """A[k][i], B[k][i]: numerator and denominator of run k, event i. None if a run has denominator 0."""
    n, N = len(A), len(A[0])                            # with one event b and the bounds do not exist
    if any(sum(b) == 0 for b in B):
        return None
    R = [Fraction(sum(a), sum(b)) for a, b in zip(A, B)]
    m = sum(R) / n
    s2 = sum((r - m) ** 2 for r in R) / (n - 1) if n > 1 else Fraction(0)
    b2 = Fraction(0)
    for i in range(N):
        b2 += (sum((A[k][i] - R[k] * B[k][i]) / sum(B[k]) for k in range(n)) / n) ** 2
    return {"mean": m, "s2": s2, "b2": b2 * N / (N - 1) if N > 1 else None, "n": n}


def holds(q, side, limit, scale=1, use_mean=False):
    if q is None:
        return False
    d = q["mean"] * scale - Fraction(limit)
    d = d if side == ">=" else -d
    if not use_mean and q["b2"] is None:
        return False
    return d >= 0 and (use_mean or d * d >= quantile(q["n"]) ** 2 * (q["s2"] / q["n"] + q["b2"]) * scale * scale)


def dec(f):
    return Decimal(f.numerator) / Decimal(f.denominator)


def bounds(q, scale=1):
    w = dec(quantile(q["n"])) * dec(q["s2"] / q["n"] + q["b2"]).sqrt()
    return (dec(q["mean"]) - w) * scale, (dec(q["mean"]) + w) * scale


def seed64(kind, seed, number):
    return int(hashlib.sha256(f"colliderml-tracking-pu200/v1.1/{kind}/{seed}/{number}".encode()).hexdigest()[:16], 16)


def splitmix(state, n):
    out, M = [], 2 ** 64 - 1
    for _ in range(n):
        state = (state + 0x9E3779B97F4A7C15) & M
        z = state
        z = ((z ^ (z >> 30)) * 0xBF58476D1CE4E5B9) & M
        z = ((z ^ (z >> 27)) * 0x94D049BB133111EB) & M
        out.append(z ^ (z >> 31))
    return out


def hit_order(seed, event, n):
    k = splitmix(seed64("hits", seed, event), n)
    return sorted(range(n), key=lambda i: (k[i], i))


# limits of task.md section 9, typed a second time: metric, side, limit per level, scale
LINES = {"accuracy": [("eff_T_90", ">=", ["82.8", "93.01", "94.3", "97.5"]),
                      ("eff_high_pT_90", ">=", [None, "89.9", "89.9", "93.2"]),
                      ("eff_T_50", ">=", ["95.9", "98.4", "98.4", "98.4"]),
                      ("fake_rate", "<=", ["3.4", "0.475", "0.475", "0.475"]),
                      ("fakes_per_event", "<=", ["52", "4.33", "4.33", "4.33"]),
                      ("duplicate_rate_T", "<=", ["0.606"] * 4),
                      ("duplicates_per_event_T", "<=", ["5.09"] * 4),
                      ("duplicate_rate_high_pT", "<=", [None, "0.92", "0.92", "0.92"])]
         + [(f"eff_eta{k}_90", ">=", [None, v, v, v])
            for k, v in enumerate(["93.49", "91.94", "86.97", "93.83", "95.84"])],
         "speed": [("eff_T_90", ">=", ["91.7", "91.7", "92.3", "92.3"]),
                   ("eff_high_pT_90", ">=", ["85.9", "85.9", "89.9", "89.9"]),
                   ("eff_T_50", ">=", ["98.4"] * 4),
                   ("fake_rate", "<=", ["1.4", "1.4", "0.475", "0.475"]),
                   ("fakes_per_event", "<=", ["22.9", "22.9", "4.33", "4.33"]),
                   ("duplicate_rate_T", "<=", ["0.606"] * 4),
                   ("duplicates_per_event_T", "<=", ["5.09"] * 4)]}
RATE = {"L1": "3.6", "L2": "10", "L3": "100", "L4": "1000"}


def ratio(name):
    """(numerator terms, denominator, scale)"""
    fixed = {"eff_T_90": (["M_T_90"], "N_T", 100), "eff_high_pT_90": (["M_hi_90"], "N_hi", 100),
             "eff_T_50": (["M_T_50"], "N_T", 100), "fake_rate": (["fakes"], "tracks", 100),
             "fakes_per_event": (["fakes"], "events", 1), "duplicate_rate_T": (["L_T", "-M_T_50"], "L_T", 100),
             "duplicates_per_event_T": (["L_T", "-M_T_50"], "events", 1),
             "duplicate_rate_high_pT": (["L_hi", "-M_hi_50"], "L_hi", 100)}
    if name in fixed:
        return fixed[name]
    k = name[len("eff_eta")]
    return [f"M90_eta{k}"], f"N_eta{k}", 100


def evaluate(name, runs):
    """runs[k][i] is the dictionary of counts of event i in run k."""
    num, den, scale = ratio(name)
    A = [[sum(-e[t[1:]] if t[0] == "-" else e[t] for t in num) for e in r] for r in runs]
    return metric(A, [[e[den] for e in r] for r in runs]), scale


def line_holds(track, level, name, runs):
    q, scale = evaluate(name, runs)
    i = int(level[1]) - 1
    side, lim = next((s, v[i]) for m, s, v in LINES[track] if m == name)
    mean = track == "accuracy" and (level == "L2" or "eta" in name)
    return holds(q, side, lim, scale, mean)


def level_holds(track, level, runs, rate=None):
    i = int(level[1]) - 1
    ok = all(line_holds(track, level, m, runs) for m, _, v in LINES[track] if v[i] is not None)
    return ok and (track == "accuracy" or holds(rate, ">=", RATE[level]))


def throughput(pass_ns, events):
    r = [Fraction(events * 10 ** 9, t) for t in pass_ns]
    m = sum(r) / len(r)
    return {"mean": m, "s2": sum((x - m) ** 2 for x in r) / (len(r) - 1), "b2": Fraction(0), "n": len(r)}


def verdict(track, runs, public_weights=False, rate=None, record=None):
    """(level or None, improves_record)"""
    ok = [v for v in ("L1", "L2", "L3", "L4") if level_holds(track, v, runs, rate)
          and not (track == "accuracy" and public_weights and v != "L1")]
    level = ok[-1] if ok else None
    if level in (None, "L1"):
        return level, False
    if record is None:
        return level, True
    if track == "speed":
        return level, level > record["level"] or holds(rate, ">=", Fraction(record["R"]) * 12 / 10)
    q, scale = evaluate("eff_T_90", runs)
    d = q["mean"] * scale - Fraction(record["mean"])
    return level, d > 0 and d * d > quantile(q["n"]) ** 2 * (q["s2"] / q["n"] + q["b2"]) * scale ** 2


def agree(p, q):
    """p, q: (numerator, denominator) of a percentage"""
    if p[1] == 0 or q[1] == 0:
        return p[1] == q[1]
    return abs(Fraction(*p) - Fraction(*q)) <= Fraction(1, 1000)


def nearest_rank(values, q):
    return min(v for v in values if 100 * sum(x <= v for x in values) >= q * len(values))


class Int(str):
    """An integer literal"""


class Real(str):
    """Any other number literal"""


def parse(text):
    """A JSON object with its numbers kept as text, or None."""
    def pairs(p):
        assert len({k for k, _ in p}) == len(p)
        return dict(p)

    def constant(_):
        raise ValueError
    try:
        x = json.loads(text, parse_int=Int, parse_float=Real, parse_constant=constant, object_pairs_hook=pairs)
    except (ValueError, AssertionError):
        return None
    return x if isinstance(x, dict) else None


def integer(x, low=None, high=None):
    return isinstance(x, Int) and (low is None or int(x) >= low) and (high is None or int(x) <= high)


def words(x):
    return isinstance(x, str) and not isinstance(x, (Int, Real)) and re.search(r"\S", x) is not None


def text_type(x):
    return isinstance(x, str) and not isinstance(x, (Int, Real))


def broken_rules(files, test, validation, forbidden=None, pipeline=False, equal_runs=()):
    """The rules 8 to 15 of section 2 that a submission breaks. files: name -> text, or None if the file is missing."""
    names = ("submission.json", "statement.json", "compute.json", "training_manifest.json")
    s, st, c, man = (parse(files[n]) if files.get(n) is not None else None for n in names)
    if None in (s, st, c, man):
        return [8]
    bad = set()
    runs = s.get("runs") if isinstance(s.get("runs"), list) else []
    trained = s.get("trained") is True
    ok9 = [text_type(s.get("track")) and s["track"] in ("accuracy", "speed"), isinstance(s.get("trained"), bool), isinstance(s.get("public_module_map"), bool),
           isinstance(s.get("public_weights"), list), runs != [], all(isinstance(r, dict) and text_type(r.get("predictions")) for r in runs),
           integer(s.get("test_evaluations"), 0)]
    if not all(ok9):
        bad.add(9)
    listed = []                                                  # (data set, use, first, last)
    entries = man.get("samples")
    for e in entries if isinstance(entries, list) else [None]:
        if not (isinstance(e, dict) and e.get("use") in ("fit", "choose") and e.get("sample") in ("ttbar_pu200", "ttbar_pu0") and isinstance(e.get("events"), list)):
            bad.add(14)
            continue
        if e["sample"] == "ttbar_pu0" and forbidden is None:
            bad.add(14)
        for x in e["events"]:
            a, b = x if isinstance(x, list) and len(x) == 2 else (x, x)
            if integer(a, 0) and integer(b, int(a), 10 ** 7 - 1):
                listed.append((e["sample"], e["use"], int(a), int(b)))
            else:
                bad.add(14)
    for sample, use, a, b in listed:
        closed = list((forbidden or {}).get(sample, []))
        if sample == "ttbar_pu200":
            closed += list(test) + (list(validation) if use == "fit" else []) + [b if b > 99999 else -1]
        if any(a <= x <= b for x in closed):
            bad.add(14)
    if trained:
        seeds = [r.get("seed") if isinstance(r, dict) else None for r in runs]
        if len(runs) < 3 or not all(integer(x) for x in seeds) or len({int(x) for x in seeds if integer(x)}) != len(runs):
            bad.add(10)
        if not listed and 14 not in bad:
            bad.add(10)
        if equal_runs and not words(s.get("equal_runs_explained")):
            bad.add(10)
    if not all(words(st.get(k)) for k in ("what_was_tried", "artefact_checks", "signed_by", "date")) or st.get("no_forbidden_shortcut_was_used") is not True:
        bad.add(11)
    hours = [c.get("gpu_hours_final"), c.get("gpu_hours_development")]
    if not (integer(c.get("models_trained"), 0) and integer(c.get("models_used"), 0) and words(c.get("hardware"))
            and all(isinstance(x, (Int, Real)) and 0 <= Decimal(x) < Decimal("1.7976931348623158e308") for x in hours)):
        bad.add(12)
    if not pipeline and any(t in files[n] for n in names for t in ("EXAMPLE TEXT", "EXAMPLE NAME")):
        bad.add(13)
    if s.get("track") == "speed":
        t = parse(files["timing.json"]) if files.get("timing.json") is not None else None
        if t is None or not (integer(t.get("events"), 1 if pipeline else 1000, None if pipeline else 1000)
                             and isinstance(t.get("pass_ns"), list) and len(t["pass_ns"]) == 10 and all(integer(x, 1) for x in t["pass_ns"])
                             and integer(t.get("run"), 0, len(runs) - 1) and text_type(t.get("card")) and text_type(t.get("predictions"))):
            bad.add(15)
    return sorted(bad)


def array_hash(arrays):
    """arrays: (type, values)"""
    fmt = {"float32": "f", "uint8": "B", "uint16": "H", "uint32": "I", "uint64": "Q", "int64": "q", "bool": "?"}
    h = hashlib.sha256()
    for t, a in arrays:
        if t.startswith("list of "):
            off = [sum(len(x) for x in a[:k]) for k in range(len(a) + 1)]
            inner = [x for y in a for x in y]
            h.update(struct.pack("<Q", len(off)) + struct.pack(f"<{len(off)}q", *off))
            t, a = t[8:], inner
        h.update(struct.pack("<Q", len(a)) + struct.pack(f"<{len(a)}{fmt[t]}", *a))
    return h.hexdigest()
