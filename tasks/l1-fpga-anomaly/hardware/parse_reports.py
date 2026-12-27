"""Reads the evidence of the hardware part and applies the limits of SCORING.md section 7.   python -I parse_reports.py DIR

The layouts were compared with published reports of Vivado 2019.1 to 2025.2 (tests/fixtures/real) and with
those of this task's own module (example/hardware_seed3).
  python -I parse_reports.py --core CORE_DIR      only the text rules for the source files
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from l1data import file_sha256, strict_json

PART = "xcu250-figd2104-2-e"
LIMITS = {"LUT": 20000, "FF": 20000, "LATCH": 0, "DSP": 64, "BRAM18": 32, "URAM": 0}
STATES = ("Routed", "Physopt postRoute")          # after route_design; after a phys_opt_design that follows it
FILES = ["utilization.rpt", "timing.rpt", "route_status.rpt", "clocks.rpt", "simulation.json", "build.json"]
ROWS = {"CLB LUTs": "LUT", "LUT as Memory": "LUTRAM", "Register as Flip Flop": "FF", "Register as Latch": "LATCH", "DSPs": "DSP",
        "Block RAM Tile": "BRAM36EQ", "URAM": "URAM"}
COUNTS = ["latency_edges", "ii", "latency_errors", "events", "mismatches_released", "mismatches_canonical", "mismatches_shuffled", "icarus_events", "mismatches_icarus"]


PACKAGE = ["l1_top.v", "build.tcl", "clock.xdc"]
SOURCES = (".v", ".sv", ".mem", ".dat")      # the only files that a core folder may hold
NETLIST = "l1_top_funcsim.v"
NETLIST_EVENTS = 5000                      # also simulated with Icarus
CHECKS = ["no_clock", "unconstrained_internal_endpoints", "loops"]        # of check_timing; each must be 0
FUNCTIONS = {"signed", "unsigned", "clog2", "bits", "size", "high", "low", "left", "right", "rtoi", "itor", "ceil", "floor", "readmemh", "readmemb"}
# comments that switch Vivado synthesis off and on; UG901 allows them without the key word
SWITCH = re.compile(r"(?://|/\*)\s*(?:(?P<key>synthesis|synopsys|synopsy|pragma|xilinx)\s+)?(?:(?P<long>translate|synthesis)_)?(?:off|on)\s*(?:\*/)?", re.I)
SWITCH_KEY = re.compile(r"(?://|/\*)\s*(?:synthesis|synopsys|synopsy|pragma|xilinx)\s+(?:off|on)\b", re.I)
MARK = "HAND-WRITTEN"                               # in the fixtures of this package
NUMBER = re.compile(r"-?[0-9]+(\.[0-9]+)?")


def number(x, what):
    if not NUMBER.fullmatch(x):
        raise ValueError("%s: '%s' is not a number" % (what, x))
    return float(x)


def rows(text):
    """Lines without the blanks at both ends."""
    return [line.strip() for line in text.split("\n")]


def same(values, what):
    """The single value of a line; several lines must agree."""
    if len(set(values)) != 1:
        raise ValueError("%s: %s" % (what, "contradictory lines" if values else "not found"))
    return values[0]


def head(text, key, name):
    v = [line[1:].split(":", 1) for line in rows(text) if line.startswith("|") and ":" in line]
    return same([b.strip() for a, b in v if a.strip() == key], name + ", " + key)


def version(x, what):
    if not re.fullmatch(r"2025\.1(\.[0-9]+)?", x):
        raise ValueError(what + " is not from Vivado 2025.1")
    return x


def header(text, name):
    """Checks tool version and design state in the head of a report; returns the version."""
    v = head(text, "Tool Version", name).split()
    if len(v) < 2 or v[0] != "Vivado" or not v[1].startswith("v."):
        raise ValueError(name + ": tool version not readable")
    if head(text, "Design State", name) not in STATES:
        raise ValueError(name + " is not from a routed design")
    return version(v[1][2:], name)


def parse_utilization(text):
    if (head(text, "Device", "utilization.rpt").split() or [""])[0].replace("-", "") != PART.replace("-", ""):
        raise ValueError("utilization.rpt is not for " + PART)
    found, col = {}, None
    for line in rows(text):
        if not line.startswith("|"):
            if not line.startswith("+"):
                col = None
            continue
        cell = [c.strip() for c in line.strip("|").split("|")]
        label = cell[0].rstrip("*").strip()
        if "Used" in cell:
            col = cell.index("Used")                 # tables without this column, such as the one for each die, are not read
        elif col is not None and label in ROWS:      # other labels may repeat with different values
            found.setdefault(ROWS[label], []).append(number(cell[col] if col < len(cell) else "", "utilization.rpt, " + label))
    u = {key: same(found.get(key, []), "utilization.rpt, row '%s'" % label) for label, key in ROWS.items()}
    if any(v < 0 for v in u.values()):
        raise ValueError("utilization.rpt: negative value")
    u["BRAM18"] = 2 * u.pop("BRAM36EQ")
    return {k: int(v) if v == int(v) else v for k, v in u.items()}


def parse_timing(text):
    """Worst setup (WNS), hold (WHS) and pulse-width (WPWS) slack in ns: the row under the first header that starts with WNS(ns)."""
    r = rows(text)
    n = [i for i, line in enumerate(r) if line.startswith("WNS(ns)")]
    if not n or len(r) < n[0] + 3 or not re.fullmatch("[- ]*-[- ]*", r[n[0] + 1]):
        raise ValueError("no Design Timing Summary in timing.rpt")
    v = r[n[0] + 2].split()
    if len(v) != 12:
        raise ValueError("Design Timing Summary row has %d entries, expected 12" % len(v))
    return {k: number(v[i], "timing.rpt, " + k) for k, i in (("WNS", 0), ("WHS", 4), ("WPWS", 8))}


def parse_route(text):
    out = {}
    for line in rows(text):
        p = line.split(":")
        if line.startswith("# of "):
            if len(p) != 3 or p[2] or not re.fullmatch("[0-9]+", p[1].strip()):
                raise ValueError("route_status.rpt: damaged line: " + line[:80])
            out.setdefault(p[0][5:].rstrip(". "), []).append(p[1].strip())
    r = {k: same(out.get(k, []), "route_status.rpt, " + k) for k in ("routable nets", "fully routed nets", "nets with routing errors")}
    for name, v in out.items():
        if re.search("unrouted|unplaced|partially|errors", name) and set(v) != {"0"}:
            raise ValueError("route_status.rpt: %s is not 0" % name)
    return {k: int(v) for k, v in r.items()}


def timing_clocks(text):
    """(name, period) of every row in the Clock Summary of report_timing_summary."""
    out, inside = [], False
    for line in rows(text):
        w = line.split()
        if w[:3] == ["Clock", "Waveform(ns)", "Period(ns)"]:
            inside = True
        elif not w:
            inside = False
        elif inside and set(line) - set("- "):
            out.append((w[0], number((line.partition("}")[2].split() or [""])[0], "timing.rpt, Clock Summary")))
    return out


def parse_clocks(text):
    """(name, period) of every row in the tables of report_clocks: from a header to the next empty line."""
    out, inside, seen = [], False, False
    for line in rows(text):
        w = line.split()
        if w[:2] == ["Clock", "Period(ns)"]:
            inside = seen = True
        elif not w:
            inside = False
        elif inside and set(line) - set("- "):
            out.append((w[0], number(w[1] if len(w) > 1 else "", "clocks.rpt")))
    if not seen:
        raise ValueError("no clock table in clocks.rpt")
    return out


def timing_checks(text):
    """{name: number of findings} for CHECKS, from the lines 'n. checking name (number)' of the check_timing part of timing.rpt."""
    v = {}
    for line in rows(text):
        w = re.search(r"checking\s+(%s)(?![A-Za-z0-9_])" % "|".join(CHECKS), line)
        if w:
            m = re.fullmatch(r"[0-9]+\. checking \S+ \(([0-9]+)\)", line)
            if not m:
                raise ValueError("timing.rpt: damaged line: " + line[:80])
            v.setdefault(w.group(1), []).append(int(m.group(1)))
    return {k: same(v.get(k, []), "timing.rpt, checking " + k) for k in CHECKS}


def core_fault(files, single=False):
    """files: {name: text} of the .v and .sv files, plus the names of the .mem and .dat files. Returns the first broken text rule of SCORING.md section 7 with file and line, or None.
    The rules keep simulation and synthesis on the same circuit; a text scan is not a proof. single: one file alone, without the rules on module names."""
    modules = []
    for name, raw in sorted(files.items()):
        if not name.endswith((".v", ".sv")):
            continue
        strings, switch = [], []

        def plain(m):                      # comments out, strings replaced by their number, escaped names and all line ends kept
            if m.group(2) is not None:
                strings.append(m.group(2))
                return '"%d"' % (len(strings) - 1)
            if m.group(1):
                return m.group(1)
            if SWITCH.fullmatch(m.group(0)) or SWITCH_KEY.match(m.group(0)):
                switch.append(raw.count("\n", 0, m.start()) + 1)
            return " " + "\n" * m.group(0).count("\n")
        t = re.sub(r"(\\\S+)|\"((?:\\.|[^\"\\\n])*)(?:\"|(?=\n)|\Z)|//[^\n]*|/\*.*?\*/", plain, raw, flags=re.S)
        m = re.search(r"(translate|synthesis)_(off|on)\b", raw, re.I)
        if m:
            switch.append(raw.count("\n", 0, m.start()) + 1)
        if switch:
            return "%s:%d: switches synthesis off or on" % (name, min(switch))
        place = lambda m: "%s:%d: " % (name, t.count("\n", 0, m.start()) + 1)
        m = re.search(r"`(ifdef|ifndef|elsif|else|endif|include)\b", t)
        if m:
            return place(m) + "directive `" + m.group(1)
        m = re.search("``", t)
        if m:
            return place(m) + "double backtick, which joins names inside a macro"
        for m in re.finditer(r"(?<![\w$\\])\$([A-Za-z_][\w$]*)", t):
            if m.group(1) not in FUNCTIONS:
                return place(m) + "system task or function $" + m.group(1)
            if m.group(1).startswith("readmem"):
                a = re.match(r"\s*\(\s*\"([0-9]+)\"", t[m.end():m.end() + 200])
                f = re.sub(r"^\./", "", strings[int(a.group(1))]) if a else None      # None: a parameter holds the name
                if a and (f not in files or not f.endswith((".mem", ".dat"))):
                    return place(m) + "$%s names no .mem or .dat file of the folder core" % m.group(1)
        m = re.search(r"(?<![\w$])\\?(tb|dut|l1_top|glbl)\s*\.|(?<![\w$\\])bind\b", t)
        if m:
            return place(m) + ("reference to " + m.group(1) if m.group(1) else "bind")
        modules += re.findall(r"(?<![\w$\\])(?:macro)?module\s+(?:automatic\s+|static\s+)?\\?([\w$]+)", t)
    if single:
        return None
    for m in modules:
        if m in ("tb", "l1_top", "glbl"):
            return "module name %s is used by the package" % m
        if modules.count(m) > 1:
            return "module %s is defined twice" % m
    return None if "l1_core" in modules else "no module l1_core"


def read_core(folder):
    out = {}
    for f in os.listdir(folder):
        with open(os.path.join(folder, f), encoding="latin-1") as h:
            out[f] = h.read() if f.endswith((".v", ".sv")) else ""
    return out


def netlist_fault(q, build, events, scores_sha256, netlist, first):
    """q: netlist.json; build: build.json; netlist: SHA-256 of the netlist file or None; first: simulation.json. None or what is wrong."""
    if type(q) is not dict or any(type(q.get(k)) is not int for k in ("events", "mismatches", "latency_edges", "ii", "latency_errors")):
        return "netlist.json: integers are missing"
    if netlist is None or q.get("netlist_sha256") != netlist or build.get("netlist") != netlist:
        return "%s, build.json and netlist.json do not belong together" % NETLIST
    if type(q.get("draw_seed")) is not int or not 0 <= q["draw_seed"] <= 2147483647 or first.get("draw_seed") != q["draw_seed"]:
        return "netlist.json and simulation.json must name the same draw_seed: the evaluator draws the events after the submission"
    if q["events"] != min(events, NETLIST_EVENTS):
        return "netlist simulated with %d events, expected %d" % (q["events"], min(events, NETLIST_EVENTS))
    if q["mismatches"] or q["latency_errors"] or any(q[k] != first[k] for k in ("latency_edges", "ii")):
        return "the netlist behaves differently from the RTL: %s" % {k: q[k] for k in ("mismatches", "latency_errors", "latency_edges", "ii")}
    if q.get("scores_sha256") != scores_sha256:
        return "the netlist was compared with other score files"
    return None


def check_netlist(status, folder, events, scores_sha256):
    """Evaluator's evidence only: adds the simulation of the routed netlist."""
    try:
        with open(os.path.join(folder, "netlist.json"), encoding="utf-8") as h:
            q = strict_json(h.read())
        p = os.path.join(folder, NETLIST)
        why = netlist_fault(q, status["build"], events, scores_sha256, file_sha256(p) if os.path.isfile(p) else None, status["simulation"])
    except (OSError, ValueError, RecursionError) as e:
        why = "netlist.json: %s" % e
    if why:
        status["reasons"].append(why)
        status["status"] = "failed: " + "; ".join(status["reasons"])


def core_hashes(folder):
    """{file name: SHA-256} of a core folder; None if it does not exist or holds anything but source files."""
    if not os.path.isdir(folder):
        return None
    names = sorted(os.listdir(folder))
    if any(not os.path.isfile(os.path.join(folder, f)) or not f.endswith(SOURCES) for f in names):
        return None
    return {f: file_sha256(os.path.join(folder, f)) for f in names}


def same_design(again, first):
    """Marks the evaluator's evidence as failed if it is for another design than the submitted evidence."""
    if again["build"]["core"] != first["build"]["core"]:
        again["reasons"].append("built from other source files than the submission")
    if any(again["simulation"][k] != first["simulation"][k] for k in ("latency_edges", "ii")):
        again["reasons"].append("latency or initiation interval differs from the submission")
    if again["reasons"]:
        again["status"] = "failed: " + "; ".join(again["reasons"])


def check_texts(t, n_events=None, scores_sha256=None, package=None, core=None):
    """t: {file name: text}. n_events, scores_sha256: rows and SHA-256 of the seed's 11 test score files; None skips the comparison.
    package: {file name: SHA-256} of PACKAGE as in this package; None skips the comparison of source files. core: core_hashes() of the submission."""
    out, why = {}, []
    if t is None:
        return {"status": "not supplied"}
    try:
        for f in FILES:
            if f not in t:
                raise ValueError(f + " is missing or unreadable")
            if MARK in t[f]:
                raise ValueError(f + " is a hand-written example of this package")
        versions = {header(t[f], f) for f in ("utilization.rpt", "timing.rpt")}
        u = out["resources"] = parse_utilization(t["utilization.rpt"])
        why += ["%s = %s > %d" % (k, u[k], v) for k, v in LIMITS.items() if u[k] > v]
        s = out["slack_ns"] = parse_timing(t["timing.rpt"])
        device = (head(t["timing.rpt"], "Device", "timing.rpt").split() or [""])[0].replace("-", "")
        if device not in (PART.replace("-", ""), PART.replace("-", "")[:-2]):     # some versions write the part without speed grade
            raise ValueError("timing.rpt is not for " + PART)
        grade = [x[1:].split(":", 1)[1].split() for x in rows(t["timing.rpt"]) if x.startswith("|") and ":" in x and x[1:].split(":", 1)[0].strip() == "Speed File"]
        if any(not g or not g[0].startswith("-2") for g in grade):
            raise ValueError("timing.rpt: speed grade is not -2")
        why += ["%s = %g < 0" % x for x in s.items() if x[1] < 0]
        r = parse_route(t["route_status.rpt"])
        if r["nets with routing errors"] or r["routable nets"] != r["fully routed nets"] or not r["routable nets"]:
            why.append("routing not complete")
        clk = parse_clocks(t["clocks.rpt"])
        if len(clk) != 1 or clk[0][1] != 5.0:
            why.append("clocks.rpt must list exactly one clock of 5.000 ns, found %s" % clk)
        c = out["check_timing"] = timing_checks(t["timing.rpt"])
        why += ["check_timing, %s = %d" % x for x in c.items() if x[1]]
        summary = timing_clocks(t["timing.rpt"])
        if summary != clk:
            why.append("the Clock Summary of timing.rpt must list the clock of clocks.rpt, found %s" % summary)
        b = out["build"] = strict_json(t["build.json"])
        q = out["simulation"] = strict_json(t["simulation.json"])
        if type(b) is not dict or type(q) is not dict:
            raise ValueError("build.json and simulation.json must be objects")
        if type(b.get("vivado")) is not str or b.get("part") != PART:
            why.append("built for another part, or no tool version")
        elif len(versions | {version(b["vivado"], "build.json")}) != 1:
            why.append("the reports and build.json come from different tool versions")
        if package is not None:
            if b.get("package") != package:
                why.append("build.json: l1_top.v, build.tcl or clock.xdc is not the file of this package")
            if not core:
                why.append("the folder core is missing, empty or holds other files than " + " ".join(SOURCES))
            elif b.get("core") != core or q.get("core") != core:
                why.append("build.json and simulation.json must list the SHA-256 of the files in the folder core")
        for k in COUNTS:
            if type(q.get(k)) is not int:
                raise ValueError("simulation.json: %s must be an integer" % k)
        if type(q.get("scores_sha256")) is not str:
            raise ValueError("simulation.json: scores_sha256 must be a string")
        if not 1 <= q["latency_edges"] <= 10:
            why.append("latency %d edges" % q["latency_edges"])
        if not 1 <= q["ii"] <= 5:
            why.append("initiation interval %d" % q["ii"])
        why += ["%s = %d" % (k, q[k]) for k in COUNTS if (k.startswith("mismatches") or k == "latency_errors") and q[k] != 0]
        if n_events is not None and q["events"] != n_events:
            why.append("simulated %d events, expected %d" % (q["events"], n_events))
        if n_events is not None and q["icarus_events"] != min(n_events, NETLIST_EVENTS):
            why.append("simulated %d events with Icarus, expected %d" % (q["icarus_events"], min(n_events, NETLIST_EVENTS)))
        if scores_sha256 is not None and q["scores_sha256"] != scores_sha256:
            why.append("the simulation was compared with other score files")
        out["fmax_mhz"] = 1000.0 / (5.0 - s["WNS"]) if s["WNS"] < 5 else None
    except (ValueError, RecursionError) as e:
        why.append(str(e))
    out["reasons"] = why
    out["status"] = "failed: " + "; ".join(why) if why else "passed"
    return out


def check(folder, n_events=None, scores_sha256=None):
    if not os.path.isdir(folder):
        return {"status": "not supplied"}
    t = {}
    for f in FILES:
        try:
            with open(os.path.join(folder, f), encoding="utf-8") as h:
                t[f] = h.read()
        except (OSError, ValueError):
            pass
    here, core = os.path.dirname(os.path.abspath(__file__)), os.path.join(folder, "core")
    names = core_hashes(core)
    out = check_texts(t, n_events, scores_sha256, {f: file_sha256(os.path.join(here, f)) for f in PACKAGE}, names)
    fault = core_fault(read_core(core)) if names else None
    if fault:
        out["reasons"].append("core: " + fault)
        out["status"] = "failed: " + "; ".join(out["reasons"])
    return out


if __name__ == "__main__":
    if sys.argv[1] == "--core":
        fault = core_fault(read_core(sys.argv[2])) if core_hashes(sys.argv[2]) else "the folder is missing, empty or holds other files than " + " ".join(SOURCES)
        print("core:", fault or "text rules met")
        sys.exit(bool(fault))
    r = check(sys.argv[1])
    print(json.dumps(r, indent=1))
    sys.exit(r["status"] != "passed")
