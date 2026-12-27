"""Write vectors.json with oracle.py. Deterministic: a second run gives the same bytes.   python conformance/generate.py"""
import json
import math
import os
import random
import struct

import oracle as O

HERE = os.path.dirname(os.path.abspath(__file__))
rng = random.Random(1)
BASE = {"charge": 1.0, "vx": 0.0, "vy": 0.0, "vz": 0.0, "px": 2.0, "py": 0.0, "pz": 0.0, "vertex_primary": 2, "primary": True}


def step(x, up):
    """Next binary32 value above or below a positive binary32 value."""
    i = struct.unpack("<I", struct.pack("<f", x))[0]
    return struct.unpack("<f", struct.pack("<I", i + (1 if up else -1)))[0]


def both(x):
    return {"dec": repr(x), "hex": x.hex()}


def num(d):
    """Exact fraction (or decimal) as nearest binary64."""
    return both(float(d))


def constants():
    return {"sinh2_eta": [both(x) for x in O.ETA2], "pt2_edges": [both(x) for x in O.PT2],
            "rho2_edges": [both(float(r * r)) for r in O.RHO],
            "t95": {str(k): v for k, v in O.T95.items()}, "q_single_run": "1.645"}


def limits():
    """Every line of every level, as in the table of SCORING.md section 10."""
    out = []
    for track, lines in O.LINES.items():
        for name, side, lims in lines:
            for i, lim in enumerate(lims):
                if lim is not None:
                    mean = track == "accuracy" and (i == 1 or "eta" in name)
                    out.append({"track": track, "level": f"L{i + 1}", "metric": name, "side": side,
                                "on": "mean" if mean else "bound", "limit": lim})
    return out + [{"track": "speed", "level": k, "metric": "R", "side": ">=", "on": "bound", "limit": v} for k, v in O.RATE.items()]


def selection():
    cases = []

    def add(note, n_p=7, **kw):
        p = dict(BASE, **kw)
        for k in ("charge", "vx", "vy", "vz", "px", "py", "pz"):
            p[k] = O.f32(p[k])
        c = O.classify(p, n_p)
        cases.append({"note": note, "n_p": n_p, "particle": {k: (v.hex() if isinstance(v, float) else v) for k, v in p.items()},
                      "expect": {k: (int(v) if isinstance(v, bool) else v) for k, v in c.items()}})

    def around(note, key, value, sign=1, **kw):
        v = O.f32(value)
        for name, x in (("below", step(v, False)), ("nearest", v), ("above", step(v, True))):
            add(f"{note}, {name}", **dict(kw, **{key: sign * x}))

    for k in range(8):
        around(f"pT edge {k}", "px", math.sqrt(O.PT2[k]))
        around(f"pT edge {k} on py, px = 0.5", "py", math.sqrt(O.PT2[k] - 0.25), -1, px=0.5)
    for k in range(1, 6):
        around(f"eta edge {k}", "pz", 2 * math.sqrt(O.ETA2[k]))
        around(f"eta edge {k}, negative side, pT = 1", "pz", math.sqrt(O.ETA2[k]), -1, px=1.0)
    for k in range(1, 7):
        around(f"rho edge {k}", "vx", float(O.RHO[k]))
    around("rho edge 1 on two axes", "vy", math.sqrt(4 - 1.44), 1, vx=1.2)
    around("vz edge", "vz", 200.0)
    around("vz edge, negative side", "vz", 200.0, -1)
    add("px = 0.6, py = 0.8: the sum of squares of the widened values decides", px=0.6, py=0.8)
    add("px = 0.8, py = -0.6", px=0.8, py=-0.6)
    for n in (0, 1, 6, 7, 8):
        add(f"n_p = {n}", n_p=n)
    add("neutral", charge=0.0)
    add("charge -1", charge=-1.0)
    add("not primary", primary=False)
    add("hard scatter", vertex_primary=1)
    add("hard scatter, 6 hits", vertex_primary=1, n_p=6)
    add("not primary, displaced", primary=False, vx=50.0, vy=50.0)
    exact = {1: ("0x1.1bffee0000000p+0", "0x1.795eb00000000p+0", "0x1.2cb06e0000000p+0"),
             2: ("0x1.ba89b80000000p+0", "0x1.1326b60000000p+0", "0x1.894ace0000000p+1"),
             3: ("0x1.05c3600000000p+0", "0x1.8949100000000p+0", "0x1.5b7ed20000000p+2"),
             4: ("0x1.b554600000000p+0", "0x1.dc3f3a0000000p+0", "0x1.b9cbb40000000p+3"),
             5: ("0x1.434f940000000p+0", "0x1.49f8ce0000000p+0", "0x1.213e780000000p+4")}
    for k, xyz in exact.items():
        px, py, pz = map(float.fromhex, xyz)
        assert pz * pz == O.ETA2[k] * (px * px + py * py)
        add(f"pz2 equals E{k} * pt2 exactly", px=px, py=py, pz=pz)
    add("charge is not a number", charge=float("nan"))
    add("vz is not a number", vz=float("nan"))
    add("px is not a number", px=float("nan"))
    for r in (300.0, 301.0, 5000.0):
        add(f"rho = {r}: last bin", vx=r)
    add("outside every selection, with bins", charge=0.0, px=3.0, pz=3.0, vx=20.0)
    add("pz is not a number", pz=float("nan"))
    add("vx is not a number", vx=float("nan"))
    return cases


def part(i, **kw):
    return dict(BASE, particle_id=i, **kw)


def rows_of(n, tracks):
    """tracks: (label, rank, hits); other hits get a -1 row."""
    rows = [(h, t, r) for t, r, hits in tracks for h in hits]
    used = {h for h, _, _ in rows}
    return rows + [(h, -1, None) for h in range(n) if h not in used]


def hex_particles(particles):
    return [{k: (v.hex() if isinstance(v, float) else v) for k, v in p.items()} for p in particles]


def event_case(note, hp, particles, tracks, cleanup=True):
    ev = {"hit_particle_id": hp, "particles": particles}
    rows = rows_of(len(hp), tracks)
    assert O.valid(len(hp), rows), note
    if O.score(ev, rows, cleanup) is None:
        return {"note": note, "hit_particle_id": hp, "particles": hex_particles(particles), "rows": rows, "cleanup": cleanup,
                "error": True}
    c, sums, kept = O.score(ev, rows, cleanup)
    return {"note": note, "hit_particle_id": hp,
            "particles": hex_particles(particles), "rows": rows, "cleanup": cleanup, "error": False, "kept_tracks": sorted(kept), "counts": {k: v for k, v in c.items() if v},
            "sums": {k: num(v) for k, v in sums.items() if v}}


def events():
    R = range
    two = [part(5), part(9, px=20.0, vertex_primary=1)]
    hp = [5] * 10 + [9] * 10
    out = [event_case("no tracks", hp, two, []),
           event_case("no particles in any selection", [5] * 10, [part(5, charge=0.0)], [(0, 1, R(10))]),
           event_case("two perfect tracks", hp, two, [(0, 1, R(10)), (1, 2, R(10, 20))]),
           event_case("a 6-hit track is dropped", hp, two, [(0, 1, R(6)), (1, 2, R(10, 17))]),
           event_case("tie for the majority: the smaller particle id wins", hp, two, [(0, 1, [0, 1, 2, 3, 4, 10, 11, 12, 13, 14])]),
           event_case("same tie, tables in the other order", [9] * 10 + [5] * 10, two[::-1], [(0, 1, [*R(5), *R(10, 15)])]),
           event_case("9 of 10 hits, pure: tight", hp, two, [(3, 1, R(9))]),
           event_case("8 of 10 hits, pure: 0.75 but not tight", hp, two, [(3, 1, R(8))]),
           event_case("purity 10 of 11, completeness 1", hp, two, [(3, 1, R(11))]),
           event_case("purity 10 of 12", hp, two, [(3, 1, R(12))]),
           event_case("completeness exactly 1/2 (7 of 14)", [5] * 14, [part(5)], [(0, 1, R(7))]),
           event_case("completeness 7 of 15: fake", [5] * 15, [part(5)], [(0, 1, R(7))]),
           event_case("purity exactly 1/2 (7 of 14)", [5] * 7 + [1, 2, 3, 4, 6, 7, 8],
                      [part(i) for i in (1, 2, 3, 4, 5, 6, 7, 8)], [(0, 1, R(14))]),
           event_case("completeness exactly 3/4 (9 of 12)", [5] * 12, [part(5)], [(0, 1, R(9))]),
           event_case("completeness exactly 9/10 (18 of 20)", [5] * 20, [part(5)], [(0, 1, R(18))])]
    out += [event_case("hits of a particle that is not in the table: 7 of 14, loose", [5] * 7 + [77] * 7, [part(5)], [(0, 1, R(14))]),
            event_case("the unknown particle has more hits, but is never the majority particle", [5] * 7 + [77] * 7, [part(5)],
                       [(0, 1, R(13))]),
            event_case("more unknown hits: purity 7 of 15, fake", [5] * 7 + [77] * 8, [part(5)], [(0, 1, R(15))]),
            event_case("a track of unknown hits only is a fake", [5] * 7 + [77] * 8, [part(5)], [(0, 1, R(7)), (1, 2, R(7, 15))])]
    low = dict(part(5), px=0.5)                                      # in no selection
    out += [event_case("tie between particle ids 5 and 2^63 + 1, compared as uint64", [5] * 7 + [2 ** 63 + 1] * 7,
                       [low, part(2 ** 63 + 1)], [(0, 1, R(14))]),
            event_case("a particle id occurs twice in the table: the program stops", [5] * 7, [part(5), part(5)], [(0, 1, R(7))]),
            event_case("a hit on two kept tracks counts for both", [5] * 14, [part(5)], [(0, 1, R(10)), (1, 2, R(6, 14))]),
            event_case("without clean-up the 7-hit cut still holds", hp, two, [(0, 1, R(6)), (1, 2, R(10, 20)), (2, 3, R(10, 18))], False)]
    long = [5] * 20
    one = [part(5)]
    out += [event_case("shares exactly half with a better track: kept, a duplicate", long, one,
                       [(0, 1, R(14)), (1, 2, [*R(5), *R(14, 19)])]),
            event_case("shares more than half: removed", long, one, [(0, 1, R(14)), (1, 2, [*R(6), *R(14, 19)])]),
            event_case("the same tracks, ranks swapped", long, one, [(0, 2, R(14)), (1, 1, [*R(6), *R(14, 19)])]),
            event_case("the same tracks without clean-up", long, one, [(0, 1, R(14)), (1, 2, [*R(6), *R(14, 19)])], False),
            event_case("shares 8 of 10 with two better tracks, 4 each: kept", [5] * 40, one,
                       [(0, 1, R(10)), (1, 2, R(10, 20)), (2, 3, [*R(4), *R(10, 14), 30, 31])]),
            event_case("a removed track does not remove others", [5] * 40, one,
                       [(0, 1, R(10)), (1, 2, [*R(4, 10), *R(10, 14)]), (2, 3, [*R(6, 9), *R(9, 14), *R(20, 22)])]),
            event_case("a dropped 6-hit track does not remove others", long, one, [(0, 1, R(6)), (1, 2, R(8))]),
            event_case("a short track inside a long one with a worse rank: both kept", long, one, [(0, 1, R(7)), (1, 2, R(20))]),
            event_case("large labels and ranks with gaps", hp, two, [(2 ** 62, 10 ** 12, R(10)), (7, 3, R(9))]),
            event_case("large particle ids", [2 ** 64 - 1] * 7 + [2 ** 63] * 7, [part(2 ** 63), part(2 ** 64 - 1)],
                       [(0, 1, R(14))])]
    for k in range(30):
        n_part = rng.randint(1, 8)
        ids = rng.sample(range(100), n_part)
        ps = [dict(charge=float(rng.choice([-1, 1, 1, 0])), vx=O.f32(rng.choice([0, 0, 1, 2, 15, 150])), vy=0.0,
                   vz=O.f32(rng.choice([0, 100, 250])), px=O.f32(math.exp(rng.uniform(-0.5, 5))), py=0.0,
                   pz=0.0, vertex_primary=rng.randint(1, 3), primary=rng.random() < 0.8, particle_id=i) for i in ids]
        for p in ps:
            p["pz"] = O.f32(p["px"] * math.sinh(rng.uniform(-3.3, 3.3)))
        hp = [rng.choice(ids) for _ in range(rng.randint(20, 70))]
        tracks = []
        for t in range(rng.randint(0, 12)):
            own = [h for h, i in enumerate(hp) if i == rng.choice(ids) or i == ids[t % n_part]]
            hits = {h for h in own if rng.random() < 0.85} | {rng.randrange(len(hp)) for _ in range(rng.randint(0, 3))}
            if hits:
                tracks.append((t, 0, sorted(hits)))
        ranks = rng.sample(range(1, 50), len(tracks))
        out.append(event_case(f"random event {k}", hp, ps, [(t, r, h) for (t, _, h), r in zip(tracks, ranks)]))
    return out


def rows_cases():
    ok = [(0, 4, 1), (1, 4, 1), (2, -1, None)]
    cases = [("valid", ok), ("valid, hit on two tracks", ok + [(0, 5, 2)]), ("valid, other row order", ok[::-1]),
             ("valid, rank given on a -1 row", [(0, 4, 1), (1, 4, 1), (2, -1, 77)]),
             ("missing hit", ok[:2]), ("unknown hit", ok + [(3, -1, None)]), ("negative hit", ok + [(-1, -1, None)]),
             ("repeated triple", ok + [(0, 4, 1)]), ("repeated -1 row", ok + [(2, -1, None)]),
             ("track with two ranks", [(0, 4, 1), (1, 4, 2), (2, -1, None)]),
             ("two tracks share a rank", [(0, 4, 1), (1, 5, 1), (2, -1, None)]),
             ("hit with a -1 row and a track row", ok + [(0, -1, None)]), ("label -2", [(0, 4, 1), (1, 4, 1), (2, -2, 2)]),
             ("rank 0", [(0, 4, 0), (1, 4, 0), (2, -1, None)]), ("rank missing", [(0, 4, None), (1, 4, None), (2, -1, None)])]
    return [{"note": n, "n_hits": 3, "rows": r, "valid": O.valid(3, r)} for n, r in cases]


def files():
    """Whole prediction files with several events."""
    ev = {"3": 2, "8": 1, str(2 ** 63 - 1): 1}
    big = 2 ** 63 - 1
    ok = [(3, 0, 4, 1), (3, 1, -1, None), (8, 0, 4, 2), (big, 0, 7, 1)]
    cases = [("valid: label 4 has rank 1 in one event and 2 in another; rank 1 occurs in two events", ok),
             ("valid: rows of the events mixed", [ok[2], ok[0], ok[3], ok[1]]),
             ("event without rows", ok[:3]), ("unknown event", ok + [(9, 0, 1, 1)]),
             ("missing and unknown event", ok[:3] + [(9, 0, 1, 1)]),
             ("event label 2^63", ok[:3] + [(2 ** 63, 0, 1, 1)]),
             ("null event label", ok + [(None, 0, 1, 1)]), ("null hit", ok + [(3, None, 1, 2)]), ("null track label", ok + [(3, 0, None, 2)]),
             ("null track label only", ok[:1] + [(3, 1, None, None)] + ok[2:]),
             ("rank 2^63 on a track", [(3, 0, 4, 2 ** 63)] + ok[1:]), ("rank 2^63 on a -1 row", ok[:1] + [(3, 1, -1, 2 ** 63)] + ok[2:]),
             ("valid: rank 0 on a -1 row", ok[:1] + [(3, 1, -1, 0)] + ok[2:]),
             ("track label 2^63", ok[:2] + [(8, 0, 2 ** 63, 2)] + ok[3:]), ("valid: largest label and rank", ok[:2] + [(8, 0, big, big)] + ok[3:]),
             ("hit of another event's range", ok + [(8, 1, 4, 2)]), ("no rows", [])]
    out = [{"note": n, "n_hits": ev, "rows": r, "valid": O.valid_file({int(k): v for k, v in ev.items()}, r)} for n, r in cases]
    empty = {"3": 2, "8": 0}
    rows = [(3, 0, 4, 1), (3, 1, 4, 1)]
    return out + [{"note": "an event with 0 hits cannot have a row, so no file is valid", "n_hits": empty, "rows": rows,
                   "valid": O.valid_file({int(k): v for k, v in empty.items()}, rows)}]


def metrics():
    out = []

    def add(note, A, B, scale=1):
        q = O.metric(A, B)
        c = {"note": note, "A": A, "B": B, "scale": scale}
        if q is None:
            out.append(dict(c, null=True, decisions=[{"side": s, "on": on, "limit": x, "holds": O.holds(q, s, x, scale, on == "mean")}
                                                     for s, x in ((">=", "-1"), ("<=", "101")) for on in ("bound", "mean")]))
            return
        lims = []
        if q["b2"] is None:
            c.update(null=False, mean=num(q["mean"] * scale), mean_fraction=str(q["mean"]),
                     s=num(O.dec(q["s2"]).sqrt() * scale), b=None, lower=None, upper=None)
            for on in ("bound", "mean"):
                lims.append({"side": ">=", "on": on, "limit": "0", "holds": O.holds(q, ">=", "0", scale, on == "mean")})
            out.append(dict(c, decisions=lims))
            return
        lo, hi = O.bounds(q, scale)
        c.update(null=False, mean=num(q["mean"] * scale), mean_fraction=str(q["mean"]),
                 s=num(O.dec(q["s2"]).sqrt() * scale), b=num(O.dec(q["b2"]).sqrt() * scale), lower=num(lo), upper=num(hi))
        for side, x in ((">=", lo), ("<=", hi)):
            for d in ("-1e-9", "0", "1e-9"):          # x itself is rounded to 12 decimals
                lim = format(round(x, 12) + O.Decimal(d), "f")
                lims.append({"side": side, "on": "bound", "limit": lim, "holds": O.holds(q, side, lim, scale)})
        x = O.dec(q["mean"] * scale)
        for side in (">=", "<="):
            for d in ("-1e-9", "0", "1e-9"):
                lim = format(round(x, 12) + O.Decimal(d), "f")
                lims.append({"side": side, "on": "mean", "limit": lim, "holds": O.holds(q, side, lim, scale, True)})
        out.append(dict(c, decisions=lims))

    add("no spread, one run: the bound is the mean", [[9, 9]], [[10, 10]], 100)
    add("one run", [[9, 7, 8, 10]], [[10, 10, 10, 10]], 100)
    add("one run, one event empty", [[9, 0, 8, 10]], [[10, 0, 11, 12]], 100)
    add("three runs", [[9, 7, 8], [8, 7, 9], [9, 9, 9]], [[10, 9, 11]] * 3, 100)
    add("three runs, events agree but runs differ", [[9, 9], [8, 8], [7, 7]], [[10, 10]] * 3, 100)
    add("per event", [[3, 4, 5, 0], [3, 3, 5, 1], [2, 4, 6, 0]], [[1] * 4] * 3)
    add("all numerators zero", [[0, 0, 0]] * 3, [[5, 6, 7]] * 3, 100)
    add("one run with denominator zero", [[1, 1], [0, 0], [1, 1]], [[2, 2], [0, 0], [2, 2]], 100)
    add("the lower bound is below zero", [[1, 0, 2]], [[100, 120, 90]], 100)
    for n in (2, 5, 10, 31, 32):
        N = 6
        B = [rng.randint(800, 900) for _ in range(N)]
        add(f"{n} runs, random", [[b - rng.randint(20, 80) for b in B] for _ in range(n)], [B] * n, 100)
    add("limit met exactly without any spread (57 of 100 in both events)", [[57, 57]], [[100, 100]], 100)
    add("one event: no event error, no bound", [[9], [8], [7]], [[10], [10], [10]], 100)
    add("one event, one run", [[9]], [[10]], 100)
    add("all runs have denominator zero", [[0, 0]], [[0, 0]], 100)
    # exact ties: gap^2 = q^2 * variance, with q = 1.645
    add("exact tie possible: b = 1/10", [[5, 7]], [[10, 10]], 1)
    tie = out[-1]
    q = O.metric(tie["A"], tie["B"])
    lim = q["mean"] - O.Fraction("1.645") * O.Fraction(1, 10)
    assert q["b2"] == O.Fraction(1, 100)
    tie["decisions"].append({"side": ">=", "on": "bound", "limit": str(float(lim)), "holds": O.holds(q, ">=", str(float(lim)))})
    assert tie["decisions"][-1]["holds"]
    return out


def base_counts(small):
    """One event in which every level is met with room to spare."""
    f = 1 if small else 1000
    c = {"events": 1, "tracks": 300 * f, "fakes": 0, "N_T": 300 * f, "M_T_90": 299 * f, "M_T_50": 300 * f, "L_T": 300 * f,
         "N_hi": 100 * f, "M_hi_90": 99 * f, "M_hi_50": 100 * f, "L_hi": 100 * f}
    for k in range(5):
        c[f"N_eta{k}"], c[f"M90_eta{k}"] = 60 * f, 60 * f
    return c


CHANGE = {"eff_T_90": {"M_T_90": -1}, "eff_high_pT_90": {"M_hi_90": -1}, "eff_T_50": {"M_T_50": -1, "L_T": -1},
          "fake_rate": {"fakes": 1}, "fakes_per_event": {"fakes": 1}, "duplicate_rate_T": {"L_T": 1},
          "duplicates_per_event_T": {"L_T": 1}, "duplicate_rate_high_pT": {"L_hi": 1}}


def levels():
    """For every line of every level: the last value that passes and the next one, which fails."""
    N, runs, out = 40, 3, []
    bases = {"small": base_counts(True), "large": base_counts(False)}
    fast = [10 ** 8 + 1000 * k for k in range(10)]                     # about 10,000 events per second

    def build(base, name, x):
        """x steps of the change, spread over the events; run 2 gets one step less if x > 0"""
        change = CHANGE.get(name) or {f"M90_eta{name[7]}": -1}
        res = []
        for k in range(runs):
            y = max(0, x - (k == 2))
            r = []
            for i in range(N):
                e = dict(bases[base])
                for c, s in change.items():
                    e[c] += s * (y // N + (i < y % N))
                r.append(e)
            res.append(r)
        return res

    for track, lines in O.LINES.items():
        for name, _, lims in lines:
            base = "large" if name.endswith("per_event") or name.endswith("per_event_T") else "small"
            for i, lim in enumerate(lims):
                if lim is None:
                    continue
                lev = f"L{i + 1}"
                lo, hi = 0, 60 * N * (1000 if base == "large" else 1)
                assert O.line_holds(track, lev, name, build(base, name, 0))
                assert not O.line_holds(track, lev, name, build(base, name, hi))
                while hi - lo > 1:
                    mid = (lo + hi) // 2
                    lo, hi = (mid, hi) if O.line_holds(track, lev, name, build(base, name, mid)) else (lo, mid)
                for x in (lo, hi):
                    r = build(base, name, x)
                    rate = O.throughput(fast, 1000) if track == "speed" else None
                    out.append({"track": track, "line": f"{lev} {name}", "base": base, "steps": x,
                                "line_holds": x == lo,
                                "levels": {v: O.level_holds(track, v, r, rate) for v in ("L1", "L2", "L3", "L4")}})
    return {"events": N, "runs": runs, "bases": bases, "change_per_step": CHANGE,
            "eta_change": "M90_eta<k>: -1", "speed_pass_ns": fast, "cases": out,
            "construction": "every event of every run starts as the base; run k gets y = steps (k = 0, 1) or max(0, "
                            "steps - 1) (k = 2) steps, and event i gets floor(y/40) + (1 if i < y mod 40 else 0) of them"}


def verdicts():
    """Achieved level and improves_record. counts[k][i]: the counts of event i in run k."""
    out = []
    base = base_counts(True)

    def run(**kw):
        return dict(base, **kw)

    def add(note, track, runs, public=False, pass_ns=None, record=None):
        rate = O.throughput(pass_ns, 1000) if pass_ns else None
        runs = [r if isinstance(r, list) else [r] * 4 for r in runs]
        level, better = O.verdict(track, runs, public, rate, record)
        out.append({"note": note, "track": track, "counts": runs, "public_weights": public, "pass_ns": pass_ns,
                    "record": record, "level": level, "improves_record": better})

    eff = lambda m: run(M_T_90=m)                                    # m of 300
    add("no record", "accuracy", [eff(294)])
    add("public weights reach L1 only", "accuracy", [eff(294)], True)
    add("public weights do not matter on the Speed track", "speed", [eff(294)], True, [10 ** 8] * 10)
    add("L2 holds on the mean although L1 fails on the bound", "accuracy", [eff(300), eff(300), eff(246)])
    add("L4 fails only at high pT", "accuracy", [run(M_hi_90=90)])
    add("L1 reached, never a record", "accuracy", [eff(252)])
    add("nothing reached", "accuracy", [eff(200)])
    add("no tracks at all: null metrics fail", "accuracy", [dict(base, tracks=0, M_T_90=0, M_T_50=0, L_T=0, M_hi_90=0, M_hi_50=0, L_hi=0)])
    add("an empty eta bin is null: L1 only", "accuracy", [run(N_eta2=0, M90_eta2=0)])
    for mean, note in (("98", "bound equal to the record's mean: no"), ("97.999999999999", "bound just above the record's mean"),
                       ("98.000000000001", "bound just below the record's mean")):
        add(note, "accuracy", [eff(294)], record={"mean": mean, "level": "L4"})
    for mean, note in (("96.355", "bound equal to the record's mean, with an event error: no"), ("96.354999999999", "bound just above, with an event error")):
        add(note, "accuracy", [[eff(291), eff(297)]], record={"mean": mean, "level": "L2"})
    add("the bound counts, not the mean", "accuracy", [eff(297), eff(294), eff(291)], record={"mean": "97", "level": "L3"})
    add("a higher level alone is no record on the Accuracy track", "accuracy", [eff(294)], record={"mean": "99", "level": "L2"})
    ten = [10 ** 11] * 10
    for R, lev, note in (("8.333333333333", "L2", "1.2 times the record, and a little more"), ("8.333333333334", "L2", "just below 1.2 times the record"),
                         ("9.9", "L1", "a higher level is enough"), ("5", "L3", "a lower level with 1.2 times the rate is a record"), ("9", "L3", "lower level, below 1.2 times"),
                         ("8.9", "L2", "above the record, but below 1.2 times")):
        add(note, "speed", [eff(294)], False, ten, {"R": R, "level": lev})
    # rates 40 and 10, five passes each: the bound is 25 - 15 q/3 = 15.834435 = 1.2 * 13.1953625 exactly
    mixed = [25 * 10 ** 9] * 5 + [10 ** 11] * 5
    for R, note in (("13.1953625", "bound equal to 1.2 times the record: yes"), ("13.1953625000001", "bound just below 1.2 times the record")):
        for lev in ("L2", "L3"):
            add(f"{note}, record at {lev}", "speed", [eff(294)], False, mixed, {"R": R, "level": lev})
    for mean, note in (("93.5", "L2 against a record at L4: the bound is above its mean, so yes"), ("94", "L2 against a record at L4, bound equal to its mean: no")):
        add(note, "accuracy", [eff(282)], record={"mean": mean, "level": "L4"})
    return out


def agreements():
    out = []
    for note, p, q in (("equal", (900, 1000), (900, 1000)), ("0.1 points exactly", (900, 1000), (899, 1000)), ("0.1 points exactly, other sign", (4495, 5000), (900, 1000)),
                       ("a little more than 0.1", (9000001, 10 ** 7), (8990000, 10 ** 7)), ("a little less than 0.1", (8999999, 10 ** 7), (8990000, 10 ** 7)),
                       ("different denominators", (1, 3), (333, 1000)), ("both null", (0, 0), (0, 0)), ("one null", (0, 0), (0, 5)), ("other one null", (5, 5), (0, 0))):
        out.append({"note": note, "timed": p, "submitted": q, "agree": O.agree(p, q)})
    return out


def quantiles():
    lists = [list(range(1, 101)), list(range(1, 1001)), [7], [5, 1, 3], [10, 20, 30, 40, 50, 60, 70], [4, 4, 4, 9]]
    return [{"values": v, "quantiles": {str(q): O.nearest_rank(v, q) for q in (16, 50, 84, 99, 100)}} for v in lists]


def throughputs():
    out = []
    for lev, r in O.RATE.items():
        base = int(1000 * 10 ** 9 / O.Fraction(r))
        span = 10 ** 9 if lev == "L2" else base // 100          # L2: as in scoring version 1.1, so that the other cases keep their random numbers
        noise = [rng.randint(-span, span) for _ in range(10)]
        lo, hi = 0, base // 2                                   # smallest speed-up in ns that reaches the level
        f = lambda d: O.throughput([base + z - d for z in noise], 1000)
        while hi - lo > 1:
            mid = (lo + hi) // 2
            lo, hi = (lo, mid) if O.holds(f(mid), ">=", r) else (mid, hi)
        for d in (lo, hi):
            q = f(d)
            out.append({"note": f"{lev} {'reached' if d == hi else 'missed by one nanosecond per pass'}", "events": 1000,
                        "pass_ns": [base + z - d for z in noise], "R": num(q["mean"]), "lower": num(O.bounds(q)[0]),
                        "holds": {v: O.holds(q, ">=", x) for v, x in O.RATE.items()}})
    q = O.throughput([125 * 10 ** 9] * 10, 1000)
    out.append({"note": "exactly 8 events per second", "events": 1000, "pass_ns": [125 * 10 ** 9] * 10, "R": num(q["mean"]),
                "lower": num(O.bounds(q)[0]), "holds": {v: O.holds(q, ">=", x) for v, x in O.RATE.items()}})
    return out


def documents():
    """Rules 8 to 15. Each case changes one text of `base`, a valid Speed submission of a trained method, and breaks at most one rule."""
    with open(os.path.join(os.path.dirname(HERE), "split.json"), encoding="utf-8") as f:
        split = json.load(f)
    test, val = split["test"]["event_ids"], split["validation"]
    base = {
        "submission.json": '{"track": "speed", "trained": true, "public_weights": [], "public_module_map": false, "runs": [{"seed": 1, "predictions": "a.parquet"}, '
                           '{"seed": 2, "predictions": "b.parquet"}, {"seed": 3, "predictions": "c.parquet"}], "test_evaluations": 1}',
        "statement.json": '{"what_was_tried": "one network", "artefact_checks": "hits shuffled: no change", "no_forbidden_shortcut_was_used": true, "signed_by": "A. Person", "date": "2026-12-23"}',
        "compute.json": '{"models_trained": 5, "models_used": 1, "hardware": "one GPU", "gpu_hours_final": 1.5, "gpu_hours_development": 20}',
        "training_manifest.json": '{"samples": [{"sample": "ttbar_pu200", "use": "fit", "events": [0, [1, 3]]}, {"sample": "ttbar_pu200", "use": "choose", "events": [90000]}]}',
        "timing.json": '{"events": 1000, "pass_ns": [100000000, 100000001, 100000002, 100000003, 100000004, 100000005, 100000006, 100000007, 100000008, 100000009], '
                       '"run": 0, "card": "NVIDIA H100 NVL", "predictions": "timed.parquet"}'}
    cases = []

    def add(rule, note, name=None, old=None, new=None, more=None, forbidden=None, pipeline=False, equal=()):
        """rule: the expected broken rule or None. The text of file `name` is changed from old to new; old None: the whole text; both None: missing."""
        change = dict(more or {})
        if name:
            name += ".json"
            text = change.get(name, base[name])
            assert old is None or text.count(old) == 1, note
            change[name] = new if old is None else text.replace(old, new)
        broken = O.broken_rules({**base, **change}, test, val, forbidden, pipeline, equal)
        assert broken == ([rule] if rule else []), (note, broken)
        cases.append({"note": note, "change": change, "pipeline_test": pipeline, "overlap_forbidden": forbidden, "equal_runs": list(equal),
                      "valid": rule is None, "rule": rule})

    s, st, c, m, t = "submission", "statement", "compute", "training_manifest", "timing"
    untrained = {"submission.json": '{"track": "accuracy", "trained": false, "public_weights": ["a name"], "public_module_map": true, "runs": [{"predictions": "a.parquet"}], "test_evaluations": 0}',
                 "training_manifest.json": '{"samples": []}', "timing.json": None}
    two = {"submission.json": '{"track": "accuracy", "trained": false, "public_weights": [], "public_module_map": false, "runs": [{"predictions": "a.parquet"}, {"predictions": "a.parquet"}], "test_evaluations": 0}'}
    add(None, "trained, Speed")
    add(None, "not trained, Accuracy: one run without a seed, empty manifest, no timing.json", more=untrained)
    add(None, "fields that are not in the tables are ignored", s, '"track"', '"extra": 1.5, "track"')
    for name in (s, st, c, m):
        add(8, f"{name}.json is missing", name)
    for text, note in (("{", "not complete"), ("[]", "a list"), ("", "empty"), ("null", "null")):
        add(8, f"compute.json is {note}", c, None, text)
    add(8, "a key twice in one object", s, '"trained": true', '"trained": false, "trained": true')
    add(8, "NaN is not JSON", c, "1.5", "NaN")
    add(8, "NaN in a field that is not in the tables", c, '"models_trained"', '"extra": NaN, "models_trained"')
    add(8, "a comma at the end", st, '"2026-12-23"}', '"2026-12-23",}')

    add(9, "unknown track", s, '"speed"', '"both"')
    add(9, "track in capitals", s, '"speed"', '"Speed"')
    for bad in ("1", '"true"', "null"):
        add(9, f"trained is {bad}", s, '"trained": true', f'"trained": {bad}')
    add(9, "public_module_map is 0", s, '"public_module_map": false', '"public_module_map": 0')
    add(9, "public_weights is a text", s, '"public_weights": []', '"public_weights": ""')
    add(9, "public_weights is missing", s, '"public_weights": [], ', "")
    add(9, "no runs", more=untrained, name=s, old='[{"predictions": "a.parquet"}]', new="[]")
    add(9, "a run without predictions", more=untrained, name=s, old='{"predictions": "a.parquet"}', new='{"seed": 1}')
    add(9, "predictions is a number", more=untrained, name=s, old='"a.parquet"', new="1")
    for bad in ("1.0", "1e0", "true", "-1", '"1"', "null"):
        add(9, f"test_evaluations is {bad}", s, '"test_evaluations": 1', f'"test_evaluations": {bad}')

    add(10, "two runs", s, ', {"seed": 3, "predictions": "c.parquet"}', "")
    add(10, "equal seeds", s, '"seed": 3', '"seed": 2')
    for bad in ("3.0", "3e0", "true", '"3"', "null"):
        add(10, f"a seed is {bad}", s, '"seed": 3', f'"seed": {bad}')
    add(10, "a run without a seed", s, '"seed": 3, ', "")
    add(None, "a seed may be negative", s, '"seed": 3', '"seed": -3')
    add(None, "seeds above 2^53 that differ by 1", s, '"seed": 2, "predictions": "b.parquet"}, {"seed": 3', '"seed": 9007199254740992, "predictions": "b.parquet"}, {"seed": 9007199254740993')
    add(10, "trained, empty manifest", m, None, '{"samples": []}')
    add(None, "trained, events only for choosing: a grid search on validation events", m, None, '{"samples": [{"sample": "ttbar_pu200", "use": "choose", "events": [90000, [90001, 90005]]}]}')
    add(None, "trained, events only for choosing: training events", m, '"use": "fit"', '"use": "choose"')
    add(10, "trained, an entry for choosing with an empty list", m, None, '{"samples": [{"sample": "ttbar_pu200", "use": "choose", "events": []}]}')
    add(None, "trained, one entry with an empty list, one with events", m, "[0, [1, 3]]", "[]")
    why = '"equal_runs_explained": "The fit has no random step.", "track"'
    add(10, "equal runs, not explained", equal=[[0, 1]])
    for bad in ('""', '" \\n\\t"', "null", "true", '["text"]'):
        add(10, f"equal runs, equal_runs_explained is {bad}", s, '"track"', f'"equal_runs_explained": {bad}, "track"', equal=[[0, 1]])
    add(None, "equal runs, explained", s, '"track"', why, equal=[[0, 1], [0, 2], [1, 2]])
    add(None, "an explanation without equal runs", s, '"track"', why)
    add(10, "an explanation does not replace the third run", s, None, base["submission.json"].replace('"track"', why).replace(', {"seed": 3, "predictions": "c.parquet"}', ""), equal=[[0, 1]])
    add(10, "an explanation does not replace different seeds", s, None, base["submission.json"].replace('"track"', why).replace('"seed": 3', '"seed": 2'), equal=[[1, 2]])
    add(None, "equal runs of a method that was not trained", more={**untrained, **two}, equal=[[0, 1]])

    for k, old in (("what_was_tried", '"one network"'), ("artefact_checks", '"hits shuffled: no change"'), ("signed_by", '"A. Person"'), ("date", '"2026-12-23"')):
        add(11, f"{k} is blank", st, old, '"  "')
        add(11, f"{k} is not a text", st, old, "20261223")
    add(11, "signed_by is missing", st, '"signed_by": "A. Person", ', "")
    for bad in ("false", "1", '"true"'):
        add(11, f"no_forbidden_shortcut_was_used is {bad}", st, "true", bad)

    for k, old in (("models_trained", "5"), ("models_used", "1")):
        for bad in ("3.0", "1e3", "true", "false", "-1"):
            add(12, f"{k} is {bad}", c, f'"{k}": {old}', f'"{k}": {bad}')
    for k, old in (("gpu_hours_final", "1.5"), ("gpu_hours_development", "20")):
        for bad in ("-0.5", "true", '"1"', "null", "1e400"):
            add(12, f"{k} is {bad}", c, f'"{k}": {old}', f'"{k}": {bad}')
    add(None, "GPU-hours may be written 1e1 and 0", c, '1.5, "gpu_hours_development": 20', '1e1, "gpu_hours_development": 0')
    add(12, "hardware is blank", c, '"one GPU"', '""')
    add(12, "hardware is missing", c, '"hardware": "one GPU", ', "")

    add(13, "template text alone", st, '"one network"', '"EXAMPLE TEXT"')
    add(13, "template text inside a longer text", st, "one network", "one network; EXAMPLE TEXT, replace it: windows")
    add(13, "template name", st, "A. Person", "EXAMPLE NAME, replace it")
    add(13, "template text in compute.json", c, "one GPU", "see EXAMPLE TEXT")
    add(13, "template text in submission.json, in a list", s, '"public_weights": []', '"public_weights": ["EXAMPLE TEXT"]')
    add(13, "template text in training_manifest.json, in a field that is not in the tables", m, '{"samples"', '{"note": "EXAMPLE TEXT", "samples"')
    add(None, "other spelling is not the template text", st, "one network", "an example text")
    add(None, "template text in a pipeline test", st, "one network", "EXAMPLE TEXT", pipeline=True)

    add(14, "samples is missing", m, None, "{}")
    add(14, "samples is an object", m, None, '{"samples": {}}')
    add(14, "an entry is not an object", m, '{"samples": [', '{"samples": [1, ')
    add(14, "unknown use", m, '"choose"', '"test"')
    add(14, "sample that is not allowed", m, '"ttbar_pu200", "use": "choose"', '"pileup_only_pu0", "use": "choose"')
    add(14, "sample is missing", m, '"sample": "ttbar_pu200", "use": "choose"', '"use": "choose"')
    add(14, "events is missing", m, ', "events": [90000]', "")
    for bad in ("5.0", "1e1", "true", '"5"', "-1", "null", "[4, 4.0]", "[4]", "[4, 5, 6]", "[5, 4]", "[-1, 3]", "[]", "[[4, 5]]"):
        add(14, f"an event is {bad}", m, "[0, [1, 3]]", f"[0, {bad}]")
    add(None, "a pair with first = last", m, "[1, 3]", "[3, 3]")
    add(14, "test event for fitting", m, "[1, 3]", "35")
    add(14, "test event for choosing", m, "[90000]", "[35]")
    add(14, "test event inside a pair", m, "[1, 3]", "[1, 35]")
    add(14, "a test event that is not scored is still a test event", m, "[1, 3]", "31298")
    add(14, "validation event for fitting", m, "[1, 3]", "90000")
    add(None, "last event of ttbar_pu200", m, "[1, 3]", "99999")
    add(14, "event 100000 of ttbar_pu200", m, "[1, 3]", "100000")
    pu0 = {"training_manifest.json": base["training_manifest.json"].replace('"ttbar_pu200", "use": "fit"', '"ttbar_pu0", "use": "fit"')}
    add(14, "ttbar_pu0 without overlap_forbidden.json", more=pu0)
    closed = {"ttbar_pu0": [2, 500000], "ttbar_pu200": [77]}
    add(14, "ttbar_pu0, an event of its list", more=pu0, forbidden=closed)
    for events, rule, note in (("[0, 1, 3]", None, "ttbar_pu0, no event of its list"), ("[77]", None, "ttbar_pu0, an event of the list of ttbar_pu200 only"),
                               ("[35, 90000]", None, "ttbar_pu0: the numbers of test and validation events of ttbar_pu200 mean other events"),
                               ("[100000]", None, "event 100000 of ttbar_pu0"), ("[9999999]", None, "the largest number"), ("[10000000]", 14, "10^7"),
                               ("[[9999999, 10000000]]", 14, "a pair up to 10^7"), ("[-1]", 14, "ttbar_pu0, a negative number")):
        add(rule, note, m, "[0, [1, 3]]", events, more=pu0, forbidden=closed)
    add(None, "ttbar_pu0 has no list in overlap_forbidden.json", more=pu0, forbidden={"ttbar_pu200": [2]})
    add(14, "ttbar_pu200, an event of its list", m, "[1, 3]", "77", forbidden=closed)
    add(None, "ttbar_pu200, an event of the list of ttbar_pu0 only", m, "[1, 3]", "[2, 2]", forbidden=closed)

    add(15, "timing.json is missing", t)
    add(15, "timing.json is a list", t, None, "[]")
    for bad in ("999", "1000.0", "1e3", "null"):
        add(15, f"events is {bad}", t, '"events": 1000', f'"events": {bad}')
    add(None, "a pipeline test with 5 timed events", t, '"events": 1000', '"events": 5', pipeline=True)
    for bad in ("0", "5.0", "true"):
        add(15, f"a pipeline test with events = {bad}", t, '"events": 1000', f'"events": {bad}', pipeline=True)
    add(15, "nine passes", t, "100000000, ", "")
    add(15, "eleven passes", t, "[100000000", "[1, 100000000")
    for bad in ("0", "-1", "1.5", "100000000.0", "1e8", "true", '"1"'):
        add(15, f"a pass time is {bad}", t, "[100000000,", f"[{bad},")
    add(None, "run is the last index", t, '"run": 0', '"run": 2')
    for bad in ("3", "-1", "0.0", "0e0", "false", '"0"', "null"):
        add(15, f"run is {bad}", t, '"run": 0', f'"run": {bad}')
    add(15, "run is missing", t, '"run": 0, ', "")
    add(15, "card is not a text", t, '"NVIDIA H100 NVL"', "1")
    add(None, "another card is no refusal", t, "NVIDIA H100 NVL", "other")
    add(15, "predictions is missing", t, ', "predictions": "timed.parquet"', "")
    add(None, "on the Accuracy track timing.json is not read", s, '"speed"', '"accuracy"', more={"timing.json": "{"})
    return {"base": base, "cases": cases}


def generator():
    out = []
    for seed, ev in (("public", 90000), ("public", 0), ("other", 90000)):
        s = O.seed64("hits", seed, ev)
        out.append({"seed": seed, "event_id": ev, "hits_state": str(s), "label": str(O.seed64("label", seed, ev) >> 1),
                    "first_outputs": [str(x) for x in O.splitmix(s, 5)], "order_of_12_hits": O.hit_order(seed, ev, 12)})
    hashes = [[["float32", [1.0, -2.5]], ["uint8", [7, 255]], ["uint32", []]], [["bool", [True, False, True]]],
              [["uint32", [90000]], ["list of uint32", [[4, 5], [], [6]]], ["uint16", [1, 65535]]], [["list of uint32", []]],
              [["uint64", [2 ** 64 - 1]], ["int64", [-1]]]]
    short = next(e for e in range(100000) if (x := O.seed64("label", "public", e) >> 1) < 10 ** 18 and str(x)[0] == "9")
    pairs = [[str(O.seed64("label", "public", e) >> 1), O.array_hash([["uint32", [e]]])] for e in (90000, 90001, 5, short)]
    assert sorted(pairs) != sorted(pairs, key=lambda p: int(p[0]))      # fewer digits: the order as text is another one
    text = "".join(f"{a}:{b}\n" for a, b in sorted(pairs, key=lambda p: int(p[0])))
    return {"events": out, "splitmix64_from_0": [str(x) for x in O.splitmix(0, 3)],
            "file_order": [{"seed": s, "files": f, "order": sorted(f, key=lambda k: O.seed64("file", s, k))}
                           for s, f in (("public", list(range(12))), ("other", list(range(12))), ("public", [999, 900, 0]))],
            "value_hash": [{"arrays": a, "sha256": O.array_hash(a)} for a in hashes],
            "inputs_sha256": {"label_hash": pairs, "sha256": O.hashlib.sha256(text.encode()).hexdigest()}}


def main():
    v = {"scoring_version": "1.1.2", "constants": constants(), "limits": limits(), "selection": selection(), "rows": rows_cases(),
         "files": files(), "events": events(), "metrics": metrics(), "levels": levels(), "verdicts": verdicts(),
         "throughput": throughputs(), "agreement": agreements(), "quantiles": quantiles(), "documents": documents(), "generator": generator()}
    with open(os.path.join(HERE, "vectors.json"), "w", encoding="utf-8") as f:
        f.write("{\n" + ",\n".join(
            f"{json.dumps(k)}: " + ("[\n" + ",\n".join(" " + json.dumps(x) for x in w) + "\n]" if isinstance(w, list) else json.dumps(w))
            for k, w in v.items()) + "\n}\n")
    print({k: len(w) for k, w in v.items() if isinstance(w, list)}, len(v["levels"]["cases"]), "level cases,", len(v["documents"]["cases"]), "document cases")


if __name__ == "__main__":
    main()
