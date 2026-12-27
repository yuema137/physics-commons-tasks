"""Oracle: second implementation of the verdict in plain Python, one event at a time, from the text of SCORING.md.

It computes the expected values of conformance/cases.json and does not import check.py. It was written by the author of check.py, so it is
a cross-check and not the independent implementation that the standard asks for.
"""
import hashlib
import struct
from fractions import Fraction as F
from math import isqrt

SIMPLE = ("HT", "leading_eg", "second_muon")


def root(x):
    """Square root of a fraction to about 40 digits."""
    k = 10 ** 40
    return F(isqrt(x.numerator * k * k // x.denominator), k)


def threshold_case(score, V, alpha):
    out = {"N": [], "menu": [], "allowed": [], "t": [], "new": []}
    for g in list(range(20)) + [None]:
        ev = [(x, v) for i, (x, v) in enumerate(zip(score, V)) if g is None or i % 20 != g]
        m = (len(ev) * alpha[0]) // alpha[1]
        new = sorted((x for x, v in ev if v == 0), reverse=True)
        t = 0 if len(new) <= m else new[m]      # the (m+1)-th largest score; everything above it is at most m events
        for key, val in (("N", len(ev)), ("menu", sum(v for _, v in ev)), ("allowed", m), ("t", t), ("new", sum(x > t for x in new))):
            out[key].append(val)
    return out


def lower(vals):
    """vals: twenty leave-one-group-out values, then the full value. Lower bound as a fraction (root truncated at 1e-40)."""
    full, p = vals[-1], vals[:-1]
    mean = sum(p, F(0)) / 20
    return full - F(17291, 10000) * root(F(19, 20) * sum(((x - mean) ** 2 for x in p), F(0)))


def reaches(vals, limit):
    b = lower(vals)
    if abs(b - limit) > F(1, 10 ** 30):
        return b > limit
    mean = sum(vals[:-1], F(0)) / 20
    return vals[-1] >= limit and (vals[-1] - limit) ** 2 >= F(17291, 10000) ** 2 * F(19, 20) * sum((x - mean) ** 2 for x in vals[:-1])


def judge_case(seeds, ref, families, declared):
    passed = {"L1": [], "L2": [], "L3": [], "L4": []}
    for fam, members in families:
        ok = {k: [] for k in passed}
        for b in ("recorded", "simulated"):
            def pick(names, s):
                top = max(ref["K"][r][b][s][20] for r in names)
                return [r for r in names if ref["K"][r][b][s][20] == top][0]
            for lev, names in (("L1", [r for r in ref["names"] if r in SIMPLE]), ("L2", ref["names"])):
                for group in (seeds, [seeds[declared]]):          # the mean over the seeds, then the hardware seed alone
                    x = F(1)
                    for s in members:
                        menu = ref["menu"][s][20]
                        mean = sum(F(q[b]["K"][s][20] - menu) for q in group) / len(group)
                        x *= mean / max(1, ref["K"][pick(names, s)][b][s][20] - menu)
                    ok[lev].append(x >= F(9, 10) ** len(members))
            for q in seeds:
                ratio = [F(1)] * 21
                gains = True
                for s in members:
                    kr = ref["K"][pick(ref["names"], s)][b][s]
                    ratio = [r * F(q[b]["K"][s][i], max(kr[i], 1)) for i, r in enumerate(ratio)]
                    gains = gains and reaches([F(q[b]["K"][s][i] - kr[i], ref["N"][s][i]) for i in range(21)], F(1, 100))
                ok["L3"].append(gains and reaches(ratio, F(11, 10) ** len(members)))
                ok["L4"].append(gains and reaches(ratio, F(13, 10) ** len(members)))
        for k in ok:
            if all(ok[k]) and not (k == "L4" and members == ["WtoTauto3Mu"]):
                passed[k].append(fam)
    level = 0
    while level < 4 and len(passed["L%d" % (level + 1)]) >= 4:
        level += 1
    return {"physics_level": level, "passed": passed}


FIELDS = [("muons", 8, (("muonIEt", 9), ("muonIEtaAtVtx", 9), ("muonIPhiAtVtx", 10), ("muonQual", 4))),
          ("jets", 12, (("jetIEt", 11), ("jetIEta", 8), ("jetIPhi", 8))), ("egammas", 12, (("egIEt", 9), ("egIEta", 8), ("egIPhi", 8))),
          ("taus", 12, (("tauIEt", 9), ("tauIEta", 8), ("tauIPhi", 8)))]


def evaluate_case(files, pileup):
    P = 2147483647
    runs, sim = ("ZB_run396102", "ZB_run398183"), "SingleNeutrino_E-10-gun"
    ev = {}
    for name, f in files.items():
        ev[name] = [(f["low"] + (i * f["a"] % P) % f["span"], int((i * f["b"] % P) % 100 < f["menu_percent"])) for i in range(1, f["n"] + 1)]
    pv = [pileup["low"] + (i * pileup["a"] % P) % pileup["span"] for i in range(1, pileup["n"] + 1)]
    signals = [n[5:] for n in files if n.startswith("test/") and n[5:] not in runs + (sim,)]
    zb = ev["test/" + runs[0]] + ev["test/" + runs[1]]
    out = {"alpha": {}, "sizes": {}, "menu": {}, "auc": {}}
    for a, al in (("2.5e-5", (1, 40000)), ("1e-4", (1, 10000)), ("3e-4", (3, 10000))):
        out["alpha"][a] = {}
        for b, x in (("recorded", zb), ("simulated", ev["test/" + sim])):
            r = threshold_case([e[0] for e in x], [e[1] for e in x], al)
            K = {s: [sum(v == 1 or y > r["t"][g] for i, (y, v) in enumerate(ev["test/" + s]) if g == 20 or i % 20 != g) for g in range(21)] for s in signals}
            out["alpha"][a][b] = {"t": r["t"], "new": r["new"], "K": K}
            out.setdefault("bkg_sizes", {})[b] = r["N"]
    for s in signals:
        x = ev["test/" + s]
        out["sizes"][s] = [sum(g == 20 or i % 20 != g for i in range(len(x))) for g in range(21)]
        out["menu"][s] = [sum(v for i, (_, v) in enumerate(x) if g == 20 or i % 20 != g) for g in range(21)]
        order = sorted(e[0] for e in zb)
        import bisect
        out["auc"][s] = float(F(sum(bisect.bisect_left(order, y) + bisect.bisect_right(order, y) for y, _ in x), 2 * len(x) * len(zb)))
    t = out["alpha"]["1e-4"]["recorded"]["t"][20]
    tv = lambda names: threshold_case(*zip(*[e for r in names for e in ev["valid/" + r]]), (1, 10000))["t"][20]
    new = lambda name, th: sum(y > th and v == 0 for y, v in ev["test/" + name])
    out["n_run"] = [len(ev["test/" + r]) for r in runs]
    out["n_test"] = len(zb)
    both = tv(runs)
    out["guard"] = [new(runs[0], both) + new(runs[1], both), [new(r, t) for r in runs]]
    out["run_transfer"] = {"threshold from %s, rate in %s, over alpha" % (x, y): 10000 * new(y, tv([x])) / len(ev["test/" + y]) for x in runs for y in runs}
    out["total_rate"] = sum(y > t for y, _ in zb) / len(zb)
    out["sim_over_recorded"] = 10000 * new(sim, t) / len(pv)
    s = ev["test/" + sim]
    t3 = threshold_case([e[0] for e in s], [e[1] for e in s], (1, 1000))["t"][20]
    q = [0 if p < 57 else 1 if p < 65 else 2 if p < 72 else 3 for p in pv]
    out["pileup_rate_over_1e-3"] = [1000 * sum(y > t3 and v == 0 for (y, v), z in zip(s, q) if z == k) / q.count(k) for k in range(4)]
    return out


def verdict_case(k):
    j, g = k["judgement"], k["guards"]
    phys = j["physics_level"] if g["rate_transfer_ok"] and g["run_ratio_ok"] and (k["deterministic"] or k["n_seeds"] >= 3) else 0
    fam = []
    for rows in j["families"].values():
        v = []
        for b in ("recorded", "simulated"):
            v += [s["ratio_product"] for s in rows[b]["seeds"]]
        fam.append(min(v) ** (1 / len(rows["recorded"]["seeds"][0]["gain"])))
    return {"physics_level": phys, "level": phys if k["hardware"] == "passed" else 0, "score": sorted(fam, reverse=True)[3]}


def json_value(text):
    """Strict JSON (sections 3 and 7); AssertionError or ValueError if it is refused."""
    import json

    def pairs(p):
        assert len(set(k for k, _ in p)) == len(p)
        return dict(p)

    def word(x):
        raise AssertionError
    return json.loads(text, object_pairs_hook=pairs, parse_constant=word)


def manifest_text_case(k):
    try:
        m = json_value(k["text"] if "text" in k else str(bytes.fromhex(k["hex"]), "utf-8"))
    except (AssertionError, ValueError):
        return {"accepted": False, "hardware_seed": None}
    return manifest_case(m)


def npy(raw, n):
    """Scores of a .npy file (section 3); AssertionError if it is not in the required form."""
    assert raw[:8] == bytes([147, 78, 85, 77, 80, 89, 1, 0])
    size = struct.unpack("<H", raw[8:10])[0]
    text = "".join(chr(c) for c in raw[10:10 + size]).strip(" \n")
    token, q = [], 0
    while q < len(text):                       # strings, words and single characters
        c = text[q]
        if c in "'\"":
            e = text.index(c, q + 1)
            token.append("S" + text[q + 1:e])
            q = e + 1
        elif c.isalnum() or c == "_":
            e = q
            while e < len(text) and (text[e].isalnum() or text[e] == "_"):
                e += 1
            token.append("W" + text[q:e])
            q = e
        else:
            if c != " ":
                token.append(c)
            q += 1
    assert token[0] == "{" and token[-1] == "}"
    body = token[1:-1]
    if body[-1:] == [","]:
        body = body[:-1]
    want = {"Sdescr": ["S<u2"], "Sfortran_order": ["WFalse"], "Sshape": ["(", "W%d" % n, ",", ")"]}
    while True:
        value = want.pop(body[0])              # KeyError: unknown or repeated key
        assert body[1] == ":" and body[2:2 + len(value)] == value
        body = body[2 + len(value):]
        if not body:
            break
        assert body[0] == ","
        body = body[1:]
    assert not want
    data = raw[10 + size:]
    assert len(data) == 2 * n
    return list(struct.unpack("<%dH" % n, data))


def score_files_case(k):
    order = list(k["rows"])
    seen, tests = [], []
    no = {"accepted": False, "test_sha256": None, "nearly_identical": None, "counted": None}
    for files in k["seeds"]:
        try:
            values = {f: npy(bytes.fromhex(files[f]), k["rows"][f]) for f in order}
        except (AssertionError, KeyError, IndexError, ValueError, struct.error):
            return no
        if len({v for x in values.values() for v in x}) < 2:
            return no
        test = [v for f in order if f[:5] == "test_" for v in values[f]]
        seen.append(test)
        tests.append(hashlib.sha256(struct.pack("<%dH" % len(test), *test)).hexdigest())
    near = [[i, j] for j in range(len(seen)) for i in range(j) if 100 * sum(a == b for a, b in zip(seen[i], seen[j])) > 99 * len(seen[i])]
    if near and not k["equal_runs_explained"]:
        return no
    late = [j for j in range(len(seen)) if any(j == b for _, b in near)]
    return {"accepted": True, "test_sha256": tests, "nearly_identical": near, "counted": len(seen) - len(late)}


def statement_case(k):
    if k["hex"] is None:
        return {"accepted": False}
    try:
        text = str(bytes.fromhex(k["hex"]), "utf-8")
    except ValueError:
        return {"accepted": False}
    white = " \t\r\n"
    found = {}
    for part in ("\n" + text).split("\n## ")[1:]:
        title, _, body = part.partition("\n")
        found.setdefault(title.rstrip(white), []).append(body)
    need = ("Method", "Hardware seed", "What was tried", "Artefact checks and results", "Public material", "Evaluations of the test part", "Signature")
    good = "[FILL IN" not in text and all(len(found.get(h, [])) == 1 and found[h][0].strip(white) for h in need)
    return {"accepted": bool(good and k["method"].strip(white) in found["Method"][0])}


def menu_case(columns):
    n = len(columns["L1bit"])
    V = [int(any(v[i] for c, v in columns.items() if c != "L1bit")) for i in range(n)]
    return {"V": V if V == [int(x) for x in columns["L1bit"]] else None}


def hardware_case(k):
    """Section 7, by string operations and without regular expressions."""
    t = k["files"]
    if t is None:
        return {"status": "not supplied"}

    def trimmed(text):
        return [ln.strip() for ln in text.split("\n")]

    def field(text, name):
        v = {ln[ln.index(":") + 1:].strip() for ln in trimmed(text) if ln[:1] == "|" and ":" in ln and ln[1:ln.index(":")].strip() == name}
        assert len(v) == 1
        return v.pop()

    def tool(word):
        a = word.split(".")
        assert a[:2] == ["2025", "1"] and (len(a) == 2 or len(a) == 3 and a[2] and set(a[2]) <= set("0123456789"))
        return word

    def num(w):
        a = w[1:] if w[:1] == "-" else w
        p = a.split(".")
        assert len(p) in (1, 2) and all(q and set(q) <= set("0123456789") for q in p)
        return F(w)

    def head(text):
        w = field(text, "Tool Version").split()
        assert w[0] == "Vivado" and w[1][:2] == "v."
        assert field(text, "Design State") in ("Routed", "Physopt postRoute")
        return tool(w[1][2:])
    try:
        u = t["utilization.rpt"]
        assert all("HAND-WRITTEN" not in t[f] for f in ("utilization.rpt", "timing.rpt", "route_status.rpt", "clocks.rpt", "build.json", "simulation.json"))
        tools = {head(u), head(t["timing.rpt"])}
        assert field(t["timing.rpt"], "Device").split()[0].replace("-", "") in ("xcu250figd21042e", "xcu250figd2104")
        for ln in trimmed(t["timing.rpt"]):
            if ln[:1] == "|" and ":" in ln and ln[1:ln.index(":")].strip() == "Speed File":
                assert ln[ln.index(":") + 1:].strip()[:2] == "-2"
        assert field(u, "Device").split()[0].replace("-", "") == "xcu250figd21042e"
        limit = {"CLB LUTs": 20000, "Register as Flip Flop": 20000, "Register as Latch": 0, "DSPs": 64, "Block RAM Tile": 16, "URAM": 0, "LUT as Memory": 10 ** 99}
        seen, pos = {}, None
        for ln in trimmed(u):
            if ln[:1] not in ("|", "+"):
                pos = None
            if ln[:1] != "|":
                continue
            c = [x.strip() for x in ln.split("|")[1:-1]]
            name = c[0] if c else ""
            while name[-1:] == "*":
                name = name[:-1].strip()
            if "Used" in c:
                pos = c.index("Used")
            elif pos is not None and name in limit:
                seen.setdefault(name, set()).add(num(c[pos]))
        assert set(seen) == set(limit)
        for name, v in seen.items():
            assert len(v) == 1 and 0 <= min(v) <= limit[name]
        r = trimmed(t["timing.rpt"])
        i = [n for n, ln in enumerate(r) if ln.startswith("WNS(ns)")][0]
        assert r[i + 1] and set(r[i + 1]) <= set("- ")
        v = r[i + 2].split()
        assert len(v) == 12 and all(num(v[j]) >= 0 for j in (0, 4, 8))

        for ln in trimmed(t["route_status.rpt"]):
            if ln[:5] == "# of ":
                q = ln.split(":")
                assert len(q) == 3 and q[2] == "" and q[1].strip() and set(q[1].strip()) <= set("0123456789")

        def nets(what):
            x = {ln.split(":")[1].strip() for ln in trimmed(t["route_status.rpt"]) if ln.startswith("# of ") and ln.count(":") == 2
                 and ln[5:ln.index(":")].replace(".", " ").strip() == what}
            assert len(x) == 1
            x = x.pop()
            assert x and set(x) <= set("0123456789")
            return int(x)
        assert nets("routable nets") == nets("fully routed nets") > 0 and nets("nets with routing errors") == 0
        for ln in trimmed(t["route_status.rpt"]):
            if ln.startswith("# of ") and ln.count(":") == 2 and any(w in ln.split(":")[0] for w in ("unrouted", "unplaced", "partially", "errors")):
                assert ln.split(":")[1].strip() == "0"
        periods, names, on = [], [], False
        for ln in trimmed(t["clocks.rpt"]):
            if ln.split()[:2] == ["Clock", "Period(ns)"]:
                on = True
            elif not ln:
                on = False
            elif on and set(ln) - set("- "):
                periods.append(num(ln.split()[1]))
                names.append(ln.split()[0])
        assert periods == [5]
        for what in ("no_clock", "unconstrained_internal_endpoints", "loops"):
            v = set()
            for ln in r:
                w = ln.split(" ")
                for q in range(len(ln)):
                    x = ln[q + 8:].lstrip()
                    if ln.startswith("checking", q) and x != ln[q + 8:] and x.startswith(what) and not ((x + " ")[len(what)].isalnum() or (x + " ")[len(what)] == "_"):
                        assert len(w) == 4 and w[0][-1:] == "." and w[0][:-1].isdigit() and w[1:3] == ["checking", what] and w[3][:1] + w[3][-1:] == "()" and w[3][1:-1].isdigit()
                if len(w) == 4 and w[0][-1:] == "." and w[0][:-1].isdigit() and w[1:3] == ["checking", what] and w[3][:1] + w[3][-1:] == "()" and w[3][1:-1].isdigit():
                    v.add(int(w[3][1:-1]))
            assert v == {0}
        summary, on = [], False
        for ln in r:
            if ln.split()[:3] == ["Clock", "Waveform(ns)", "Period(ns)"]:
                on = True
            elif not ln:
                on = False
            elif on and set(ln) - set("- "):
                summary.append((ln.split()[0], num(ln[ln.index("}") + 1:].split()[0])))
        assert summary == [(names[0], 5)]
        b, s = json_value(t["build.json"]), json_value(t["simulation.json"])
        assert tools == {tool(b["vivado"])}
        assert k["core"] and b["core"] == s["core"] == k["core"] and b["package"] == k["package"]
        assert b["part"] == "xcu250-figd2104-2-e"
        assert all(type(s[x]) is int for x in ("latency_edges", "ii", "latency_errors", "events", "mismatches_released", "mismatches_canonical", "mismatches_shuffled", "icarus_events", "mismatches_icarus"))
        assert 1 <= s["latency_edges"] <= 10 and 1 <= s["ii"] <= 5 and s["latency_errors"] == 0 and s["events"] == k["events"]
        assert s["mismatches_released"] == s["mismatches_canonical"] == s["mismatches_shuffled"] == s["mismatches_icarus"] == 0 and s["icarus_events"] == min(5000, k["events"]) and s["scores_sha256"] == k["scores_sha256"]
    except (AssertionError, KeyError, IndexError, ValueError, TypeError, AttributeError):
        return {"status": "failed"}
    return {"status": "passed"}


def core_text_case(k):
    """Section 7, text rules of the source files, one character at a time."""
    files, modules = k["files"], []
    no = {"accepted": False}
    letter = lambda c: c.isalnum() and c.isascii() or c == "_"
    for name in files:
        if name[-2:] != ".v" and name[-3:] != ".sv":
            continue
        text = files[name]
        low = text.lower()
        for a in ("translate", "synthesis"):
            for b in ("_on", "_off"):
                for q in range(len(low)):
                    if low.startswith(a + b, q) and not letter((low + " ")[q + len(a + b)]):
                        return no
        t, q, comments = [], 0, []         # tokens without comments and blanks; a string keeps its first quote
        while q < len(text):
            c = text[q]
            if text.startswith("//", q):
                e = q + 2
                while q < len(text) and text[q] != "\n":
                    q += 1
                comments.append(text[e:q])
            elif text.startswith("/*", q) and "*/" in text[q + 2:]:
                e = q + 2
                q = text.index("*/", q + 2) + 2
                comments.append(text[e:q - 2])
            elif c == '"':
                e = q + 1
                while e < len(text) and text[e] not in '"\n':
                    e += 2 if text[e] == "\\" else 1
                t.append(text[q:e])
                q = e + 1
            elif c == "\\":                # escaped name: up to the next blank
                e = q
                while e < len(text) and not text[e].isspace():
                    e += 1
                t.append(text[q:e])
                q = e
            elif letter(c) or c == "$" or c == "`":
                e = q + 1
                while e < len(text) and (letter(text[e]) or text[e] == "$"):
                    e += 1
                t.append(text[q:e])
                q = e
            else:
                if not c.isspace():
                    t.append(c)
                q += 1
        for c in comments:                 # does the comment switch synthesis off or on?
            w = c.lower().split()
            if w in (["on"], ["off"]):
                return no
            if len(w) > 1 and w[0] in ("synthesis", "synopsys", "synopsy", "pragma", "xilinx"):
                if any(w[1].startswith(x) and not letter((w[1] + " ")[len(x)]) for x in ("on", "off")):
                    return no
        t += [""] * 4
        for q, w in enumerate(t):
            if w == "`" and t[q + 1][:1] == "`" or w in ("`ifdef", "`ifndef", "`elsif", "`else", "`endif", "`include", "bind"):
                return no
            if w[:1] == "$" and w[1:] not in ("signed", "unsigned", "clog2", "bits", "size", "high", "low", "left", "right", "rtoi", "itor", "ceil", "floor", "readmemh", "readmemb"):
                return no
            if w in ("$readmemh", "$readmemb"):
                f = t[q + 2][1:] if t[q + 1] == "(" and t[q + 2][:1] == '"' else None
                f = f[2:] if f and f[:2] == "./" else f
                if f is not None and (f not in files or f[-4:] not in (".mem", ".dat")):
                    return no
            plain = w[1:] if w[:1] == "\\" else w
            if plain in ("tb", "dut", "l1_top", "glbl") and t[q + 1] == ".":
                return no
            if w in ("module", "macromodule"):
                m = t[q + 2] if t[q + 1] in ("automatic", "static") else t[q + 1]
                modules.append(m[1:] if m[:1] == "\\" else m)
    return {"accepted": "l1_core" in modules and len(set(modules)) == len(modules) and not set(modules) & {"tb", "l1_top", "glbl"}}


def netlist_case(k):
    q, one = k["netlist_json"], k["simulation"]
    whole = lambda x: type(q.get(x)) is int
    good = type(q) is dict and all(map(whole, ("events", "mismatches", "latency_edges", "ii", "latency_errors")))
    good = good and k["netlist_sha256"] is not None and k["netlist_sha256"] == k["build"].get("netlist") == q.get("netlist_sha256")
    good = good and type(q.get("draw_seed")) is int and 0 <= q["draw_seed"] < 2 ** 31 and one.get("draw_seed") == q["draw_seed"]
    good = good and q["events"] == (5000 if k["events"] > 5000 else k["events"]) and q["mismatches"] == q["latency_errors"] == 0
    return {"accepted": bool(good and q["latency_edges"] == one["latency_edges"] and q["ii"] == one["ii"] and q.get("scores_sha256") == k["scores_sha256"])}


def network_case(k):
    """Section 8 from its text, on sparse rows."""
    m, out = k["model"], []
    for row in range(k["rows"]):
        d = {n: v for r, n, v in k["nonzero"] if r == row}
        g = lambda n: d.get(n, 0)
        cap = lambda n, s: min(g(n) // 2 ** s, 255)

        def fold(o, f, i, turn, et):
            if g("%s[%d].%s" % (o, i, et)) == 0:
                return 0
            x = abs(g("%s[%d].%s" % (o, i, f)) - g("%s[0].%s" % (o, f)))
            return min(x, abs(turn - x))
        x = []
        for o, p, n, s in (("jets", "jetI", 6, 2), ("egammas", "egI", 3, 1), ("taus", "tauI", 4, 1)):
            for i in range(n):
                x += [cap("%s[%d].%sEt" % (o, i, p), s), g("%s[%d].%sEta" % (o, i, p))]
        for i in range(3):
            x += [cap("muons[%d].muonIEt" % i, 0), g("muons[%d].muonIEtaAtVtx" % i) // 2, 8 * g("muons[%d].muonQual" % i)]
        x += [cap("HT.Et", 3), cap("MHT.Et", 2), cap("MET.Et", 2)]
        x += [fold("jets", "jetIPhi", i, 144, "jetIEt") for i in (1, 2, 3)]
        x += [fold("muons", "muonIPhiAtVtx", i, 576, "muonIEt") // 2 for i in (1, 2)] + [fold("taus", "tauIPhi", 1, 144, "tauIEt")]
        x += [abs(g("jets[0].jetIEta") - g("jets[1].jetIEta")), abs(g("taus[0].tauIEta") - g("taus[1].tauIEta"))]
        for n, top in (("1", 255), ("2", 255), ("3", 65535)):
            x = [min(max((sum(w * v for w, v in zip(r, x)) + b) // 2 ** m["s" + n], 0), top) for r, b in zip(m["W" + n], m["b" + n])]
        out += x
    return {"scores": out}


def manifest_case(m):
    want = {"method": str, "deterministic": bool, "seeds": list, "test_evaluations": int, "models_trained": int, "compute": str, "public_material": str, "architecture": str}
    text = ("method", "compute", "public_material", "architecture")
    refused = {"accepted": False, "hardware_seed": None}
    if type(m) is not dict or any(type(m.get(f)) is not t for f, t in want.items()):
        return refused
    if any(not m[f].strip(" \t\r\n") for f in text) or type(m.get("equal_runs_explained", "")) is not str:
        return refused
    s = m["seeds"]
    if not (len(s) > 0 and all(type(x) is int and 0 <= x < 2 ** 31 for x in s) and len(set(s)) == len(s) and not (m["deterministic"] and len(s) > 1)
            and 1 <= m["test_evaluations"] < 2 ** 31 and 0 <= m["models_trained"] < 2 ** 31):
        return refused
    if m["models_trained"] < len(s) and not m["deterministic"]:
        return refused
    if "hardware_seed" not in m:
        return {"accepted": True, "hardware_seed": None}
    h = m["hardware_seed"]
    return {"accepted": True, "hardware_seed": h} if type(h) is int and h in s else refused


def formula(f):
    return [(f["low"] + (i * f["a"] % 2147483647) % f["span"], int((i * f["b"] % 2147483647) % 100 < f["menu_percent"])) for i in range(1, f["n"] + 1)]


def declared_seed_case(k):
    """Section 7: the seed is fixed by its scores on the choice part."""
    out = {"t": [], "value": []}
    for files in k["files"]:
        ev = {name[6:]: formula(f) for name, f in files.items()}
        zb = [e for r in ("ZB_run396102", "ZB_run398183") for e in ev[r]]
        t = threshold_case([x for x, _ in zb], [v for _, v in zb], (1, 10000))["t"][20]
        mean = F(0)
        for _, members in k["families"]:
            part = F(0)
            for s in members:
                rows = [e for i, e in enumerate(ev[s]) if i % 5 == 4]
                part += F(len([1 for x, v in rows if v or x > t]), len(rows))
            mean += part / len(members)
        mean /= len(k["families"])
        out["t"].append(t)
        out["value"].append([mean.numerator, mean.denominator])
    order = sorted(zip(k["seeds"], out["value"]), key=lambda x: (-F(*x[1]), x[0]))
    return dict(out, hardware_seed=order[0][0])


def drawn_rows_case(k):
    """Section 7: the events that the evaluator draws."""
    z = [x for x, _ in formula(k["scores"])]
    far = [min(abs(x - t) for t in k["thresholds"]) for x in z]
    d = 0
    count = {}
    for x in far:
        count[x] = count.get(x, 0) + 1
    seen = count.get(0, 0)
    while seen < min(20000, len(z)):
        d += 1
        seen += count.get(d, 0)
    chosen = []
    have = set()
    for name, pool, until in (("above", [i for i, x in enumerate(z) if x > min(k["thresholds"])], 1500), ("near", [i for i, x in enumerate(far) if x <= d], 3000), ("all", list(range(len(z))), 5000)):
        q = 0
        while len(chosen) < until and any(r not in have for r in pool):
            text = "%d %s %d" % (k["draw_seed"], name, q)
            r = pool[int(hashlib.sha256(text.encode("ascii")).hexdigest()[:16], 16) % len(pool)]
            q += 1
            if r not in have:
                have.add(r)
                chosen.append(r)
    return {"near_width": d, "rows": sorted(chosen)}


def canonical_case(k):
    """Clean-up of SCORING.md section 2 on sparse rows."""
    rows = [dict() for _ in range(k["rows"])]
    for r, name, v in k["nonzero"]:
        rows[r][name] = v
    for d in rows:
        for s in ("MET", "MHT", "FET", "FHT"):
            if not d.get(s + ".Et"):
                d.pop(s + ".phi", None)
        for o, n, fs in FIELDS:
            for i in range(n):
                if not d.get("%s[%d].%s" % (o, i, fs[0][0])):
                    for f, _ in fs:
                        d.pop("%s[%d].%s" % (o, i, f), None)
    return {"nonzero": sorted([r, n, v] for r, d in enumerate(rows) for n, v in d.items() if v)}


def solve(k):
    if k["kind"] == "evaluate":
        return evaluate_case(k["files"], k["pileup"])
    if k["kind"] == "verdict":
        return verdict_case(k)
    if k["kind"] == "manifest":
        return manifest_case(k["manifest"])
    if k["kind"] == "manifest_text":
        return manifest_text_case(k)
    if k["kind"] == "statement":
        return statement_case(k)
    if k["kind"] == "layout":
        return {"accepted": all(x[:4] != "seed" or x in ["seed" + str(s) for s in k["seeds"]] for x in k["names"])}
    if k["kind"] == "fixed_rows":
        n = k["rows"]
        return {"kept": list(range(n)) if n <= 2000 else [n * i // 2000 for i in range(2000)]}
    if k["kind"] == "score_files":
        return score_files_case(k)
    if k["kind"] == "menu":
        return menu_case(k["columns"])
    if k["kind"] == "sample":
        return {"kept": [i for i in range(k["rows"]) if i % 20 == 0]}
    if k["kind"] == "hardware":
        return hardware_case(k)
    if k["kind"] == "core_text":
        return core_text_case(k)
    if k["kind"] == "netlist":
        return netlist_case(k)
    if k["kind"] == "netlist_rows":
        return {"rows": list(range(k["rows"])) if k["rows"] <= 5000 else [i * k["rows"] // 5000 for i in range(5000)]}
    if k["kind"] == "network":
        return network_case(k)
    if k["kind"] == "declared_seed":
        return declared_seed_case(k)
    if k["kind"] == "drawn_rows":
        return drawn_rows_case(k)
    if k["kind"] == "output":
        ok = not k["refused"]
        lev = "L%d" % k["level"] if ok and not k["sample"] and k["level"] else None
        proof = 0 if not ok or k["sample"] or not k["scores_verified"] else 1 + int(k["hardware_verified"])
        return {"line": {"valid": ok, "level": None, "verification": proof, "claim": lev, "milestone": lev if proof == 2 else None,
                         "score": round(k["score"], 5) if ok else None, "test_evaluations": k["test_evaluations"] if ok else None, "improves_record": None}}
    if k["kind"] == "canonical":
        return canonical_case(k)
    if k["kind"] == "threshold":
        return threshold_case(k["score"], k["V"], k["alpha"])
    if k["kind"] == "bound":
        v = [F(*p) for p in k["parts"]] + [F(*k["full"])]
        return {"holds": reaches(v, F(*k["limit"])), "bound": float(lower(v))}
    if k["kind"] == "judge":
        return judge_case(k["seeds"], k["reference"], k["families"], k["declared"])
    if k["kind"] == "guard":
        tr = [F(10000 * r[0], k["n_test"]) for r in k["rows"]]
        rr = [F(r[1][1] * k["n_run"][0], r[1][0] * k["n_run"][1]) if r[1][0] else None for r in k["rows"]]
        return {"rate_transfer": [float(x) for x in tr], "rate_transfer_ok": not any(x < F(4, 5) or x > F(5, 4) for x in tr), "run_ratio": [None if x is None else float(x) for x in rr],
                "run_ratio_ok": None not in rr and not any(x < F(67, 100) or x > F(3, 2) for x in rr)}
    names = [("%s[%d].%s" % (o, i, f), b) for o, n, fs in FIELDS for i in range(n) for f, b in fs]
    names += [("ET.Et", 12), ("HT.Et", 12)] + [(s + x, b) for s in ("MET", "MHT", "FET", "FHT") for x, b in ((".Et", 12), (".phi", 8))]
    rows = [dict() for _ in range(k["rows"])]
    for r, name, v in k["nonzero"]:
        rows[r][name] = v
    words, h = [], hashlib.sha256()
    for d in rows:
        w = lo = 0
        for name, b in names:
            v = d.get(name, 0)
            h.update(struct.pack("<h", v))
            w |= (v % (1 << b)) << lo
            lo += b
        words.append("%0321x" % w)
    h.update(bytes([0, 1, 0]))
    return {"hex": words, "value_hash_with_V_0_1_0": h.hexdigest()}
