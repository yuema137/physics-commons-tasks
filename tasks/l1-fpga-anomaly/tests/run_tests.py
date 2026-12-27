"""End-to-end tests on a small synthetic data set (no download).  python -I tests/run_tests.py"""
import hashlib
import io
import contextlib
import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
for d in (ROOT, os.path.join(ROOT, "hardware"), os.path.join(ROOT, "conformance"), HERE):
    sys.path.insert(0, d)
import numpy as np
import brute
import check
import clean_rtl
import parse_reports
import rerun
import split_check
import vectors
import l1data
from l1data import write_column, read_array
from l1data import COUNTED, FAMILIES, INDEX, N_COL, OBJECTS, RUNS, SIM, SUMS

FIX = os.path.join(HERE, "fixtures", "pass")
CORE_TEXT = "module l1_core;\nendmodule\n"
CORE = {"l1_core.v": hashlib.sha256(CORE_TEXT.encode()).hexdigest()}
PACKAGE = {f: l1data.file_sha256(os.path.join(ROOT, "hardware", f)) for f in parse_reports.PACKAGE}


def evidence(folder, scores_sha256="SHA", **change):
    """The hand-written fixture without its mark, with the hashes of this package and of a small core file."""
    os.makedirs(os.path.join(folder, "core"))
    open(os.path.join(folder, "core", "l1_core.v"), "w").write(CORE_TEXT)
    for f in parse_reports.FILES:
        t = "".join(x for x in open(os.path.join(FIX, f), encoding="utf-8").read().splitlines(True) if parse_reports.MARK not in x)
        if f == "build.json":
            t = json.dumps(dict(json.loads(t), package=PACKAGE, core=CORE))
        if f == "simulation.json":
            t = json.dumps({**json.loads(t), "core": CORE, "scores_sha256": scores_sha256, **change})
        open(os.path.join(folder, f), "w", encoding="utf-8").write(t)
    return folder


def netlist(folder, scores_sha256="SHA", events=0, **change):
    """What the evaluator adds: a netlist and the result of its simulation."""
    p = os.path.join(folder, parse_reports.NETLIST)
    open(p, "w").write("// netlist\n")
    sha = l1data.file_sha256(p)
    b = json.load(open(os.path.join(folder, "build.json")))
    json.dump(dict(b, netlist=sha), open(os.path.join(folder, "build.json"), "w"))
    s = json.load(open(os.path.join(folder, "simulation.json")))
    json.dump(dict(s, draw_seed=5), open(os.path.join(folder, "simulation.json"), "w"))
    json.dump({"events": min(events, 5000), "mismatches": 0, "latency_edges": 10, "ii": 5, "latency_errors": 0, "draw_seed": 5, "scores_sha256": scores_sha256, "netlist_sha256": sha, **change}, open(os.path.join(folder, "netlist.json"), "w"))
    return folder


HLS = {   # small sources with the lines that HLS tools write
    "top.v": """`timescale 1 ns / 1 ps
module l1_core(input clk, input [3:0] a, output reg [3:0] q);
wire [3:0] w;
sub #(.F("rom/t.mem")) u(.a(a), .w(w));
`ifndef SYNTHESIS
initial $random;
`elsif SYNTHESIS
  `ifdef OTHER
  wrong
  `else
  always @(posedge clk) q <= w;   // "kept"
  `endif
`else
  wrong
`endif
// synthesis translate_off
`include "monitor.vh"
initial begin $fopen("x"); end
// synthesis translate_on
/* synopsys off */ wrong // synopsys on
always @(posedge clk) if (a) $display("a;) %d", a[1]); else $finish;
//verilator lint_off UNUSEDSIGNAL,
endmodule
""",
    "rtl/sub.v": """`include "defs.vh"
module sub #(parameter F = "") (input [3:0] a, output [3:0] w);
reg [`W-1:0] m [0:15]; initial $readmemh(F, m);
`ifdef W
assign w = m[a];
`endif
endmodule
""",
    "defs.vh": "`ifndef DEFS\n`define DEFS\n`define W 4\n`endif\n",
    "unused.sv": "module unused; initial $fopen(1); endmodule\n",
    "rom/t.mem": "0\n",
    "run.tcl": "open_project x\n",
}
CLEAN = {
    "top.v": """`timescale 1 ns / 1 ps
module l1_core(input clk, input [3:0] a, output reg [3:0] q);
wire [3:0] w;
sub #(.F("t.mem")) u(.a(a), .w(w));
always @(posedge clk) q <= w; // "kept"
always @(posedge clk) if (a) begin end else begin end
endmodule
""",
    "sub.v": """`define DEFS
`define W 4
module sub #(parameter F = "") (input [3:0] a, output [3:0] w);
reg [`W-1:0] m [0:15]; initial $readmemh(F, m);
assign w = m[a];
endmodule
""",
    "t.mem": "0\n",
}
TOP = "module l1_core;\n%s\nendmodule\n"
STOPS = [   # what the program must not decide by itself: name, files, start of the message
    ("a header that is missing", {"a.v": TOP % '`include "no.vh"'}, "a.v:2: `include: file not found"),
    ("a macro of another source file", {"a.v": TOP % "`ifdef M\n`endif", "b.v": "`define M\n"}, "a.v:2: macro M is defined in b.v"),
    ("a macro of a removed region", {"a.v": TOP % "// synthesis translate_off\n`define M\n// synthesis translate_on\n`ifdef M\n`endif"}, "a.v:5: macro M"),
    ("$random in a module in use", {"a.v": TOP % "wire a = $random;"}, "a.v:2: $random"),
    ("$display inside a macro", {"a.v": TOP % "`define P $display(1);"}, "a.v:2: system task inside a macro"),
    ("a comment that is only off", {"a.v": TOP % "// off"}, "a.v:2: a comment that is only"),
    ("synthesis off with more words", {"a.v": TOP % "// synthesis off for tests"}, "a.v:2: cannot tell"),
    ("`ifdef without an end", {"a.v": TOP % "`ifdef X"}, "a.v:2: `ifdef without an end"),
    ("translate_off without an end", {"a.v": TOP % "// pragma translate_off"}, "a.v:2: translate_off without an end"),
    ("`endif without a beginning", {"a.v": TOP % "`endif"}, "a.v:2: `endif without"),
    ("a region that ends inside of `ifdef", {"a.v": TOP % "// synthesis translate_off\n`ifdef X\n// synthesis translate_on\n`endif"}, "a.v:4: `ifdef inside a translate_off"),
    ("a region that begins inside of `ifdef", {"a.v": TOP % "`ifdef SYNTHESIS\n// synthesis translate_off\n`endif"}, "a.v:4: `endif of a block"),
    ("an IP core", {"a.v": TOP % "fadd_ip u();", "ip.tcl": "create_ip -name floating_point -module_name fadd_ip\n"}, "ip.tcl: fadd_ip is an IP core"),
    ("a macro of a header that another file includes", {"a.v": '`include "d.vh"\n' + TOP % "s u();", "b.v": "module s;\n`ifdef FAST\n`endif\nendmodule\n", "d.vh": "`define FAST 1\n"}, "b.v:2: macro FAST is defined in d.vh"),
    ("a macro of a header included in a removed region", {"a.v": TOP % '// synthesis translate_off\n`include "d.vh"\n// synthesis translate_on\n`ifdef FAST\n`endif', "d.vh": '`include "e.vh"\n', "e.vh": "`define FAST 1\n"}, "a.v:5: macro FAST"),
    ("a missing header in a removed region", {"a.v": TOP % '// synthesis translate_off\n`include "d.vh"\n// synthesis translate_on\n`ifdef FAST\n`endif'}, "a.v:5: macro FAST could come from a header"),
    ("a file that cannot be kept defines a macro in use", {"a.v": TOP % "assign y = `SEL;", "d.v": "`define SEL b\n`define NOTE $display(1)\nmodule unused; endmodule\n"}, "d.v:1: defines macro SEL, which a.v uses"),
    ("a data path that does not exist", {"a.v": TOP % 'initial $readmemh("rom/w.mem", m);', "other/w.mem": "1\n"}, "a.v:2: no file rom/w.mem in IN_DIR; a file of the same name"),
    ("a data path in a parameter that does not exist", {"a.v": TOP % 'parameter F = "/x/w.mem";', "w.mem": "1\n"}, "a.v:2: no file /x/w.mem"),
    ("two files of one name", {"a.v": TOP % "", "x/a.v": "module b; endmodule\n"}, "two files are named a.v"),
    ("no l1_core", {"a.v": "module top; endmodule\n"}, "no module l1_core"),
]


def clean(tmp, files):
    """Runs clean_rtl.py on {path: text}; returns exit code, output and the files written."""
    a, b = tempfile.mkdtemp(dir=tmp), tempfile.mkdtemp(dir=tmp)
    for p, t in files.items():
        os.makedirs(os.path.dirname(os.path.join(a, p)), exist_ok=True)
        open(os.path.join(a, p), "w").write(t)
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        code = clean_rtl.main(a, b)
    return code, out.getvalue(), {f: open(os.path.join(b, f)).read() for f in sorted(os.listdir(b))}


def clean_tests(tmp):
    words = lambda files: {f: t.split() for f, t in files.items()}
    code, out, got = clean(tmp, HLS)
    test("clean_rtl: HLS lines", code == 0 and words(got) == words(CLEAN), out + str(got))
    test("clean_rtl: line numbers stay", [i for i, x in enumerate(HLS["top.v"].split("\n")) if "endmodule" in x] == [i for i, x in enumerate(got["top.v"].split("\n")) if "endmodule" in x])
    test("clean_rtl: says what it left out", "unused.sv left out" in out and "top.v:16: region" in out, out)
    test("clean_rtl: a clean folder stays as it is", clean(tmp, got)[2] == got)
    for name, files, why in STOPS:
        code, out, got = clean(tmp, files)
        test("clean_rtl stops: " + name, code == 1 and not got and out.startswith("STOPPED, nothing written: " + why), out)
    G = "`ifndef D_VH\n`define D_VH\n`define W 4\n`endif\n"
    for name, files, want in (("a print statement without blanks around it", {"a.v": TOP % 'always @(posedge c) begin $display("x");y<=a; end\nalways @(posedge c) if(a)y<=b;else $display;\nalways @(posedge c) begin $display(1,\n2);y<=a; end'}, TOP % "always @(posedge c) begin begin end y<=a; end\nalways @(posedge c) if(a)y<=b;else begin end\nalways @(posedge c) begin begin end\ny<=a; end"),
                              ("a header with a guard, included in a removed region and again", {"a.v": '// synthesis translate_off\n`include "d.vh"\n// synthesis translate_on\n`include "d.vh"\n' + TOP % "wire [`W:0] x;", "b.v": '`include "d.vh"\nmodule b; endmodule\n', "d.vh": G}, "\n\n\n\n`define D_VH\n`define W 4\n\n\n" + TOP % "wire [`W:0] x;"),
                              ("a header tests a macro of a header before it", {"a.v": '`include "d.vh"\n`include "e.vh"\n' + TOP % "wire x = `Y;", "d.vh": G, "e.vh": "`ifdef W\n`define Y 1\n`endif\n"}, "\n`define D_VH\n`define W 4\n\n\n\n`define Y 1\n\n\n" + TOP % "wire x = `Y;"),
                              ("a data path seen from the source file", {"src/a.v": TOP % 'initial $readmemh("../rom/w.mem", m);', "rom/w.mem": "1\n"}, TOP % 'initial $readmemh("w.mem", m);')):
        code, out, got = clean(tmp, files)
        test("clean_rtl: " + name, code == 0 and [x.split() for x in got["a.v"].split("\n") if x.strip()] == [x.split() for x in want.split("\n") if x.strip()], out + str(got))
    g = [clean_rtl.GUARD.match(t) for t in ("/" * 5000 + "\nmodule a;", "/*" + "*" * 5000 + "/\n" + "/" * 5000 + "\n`timescale 1 ns / 1 ps\n" + G)]      # must not take long
    test("clean_rtl: include guard below long comment lines", g[0] is None and g[1].group(1) == "D_VH", g)
    d = tempfile.mkdtemp(dir=tmp)
    open(os.path.join(d, "old"), "w").close()
    try:
        clean_rtl.main(os.path.join(ROOT, "hardware"), d)
        test("clean_rtl stops: target not empty", False)
    except SystemExit:
        test("clean_rtl stops: target not empty", os.listdir(d) == ["old"])


fails = []


def test(name, ok, info=""):
    print("%-6s %s %s" % ("ok" if ok else "FAILED", name, info if not ok else ""))
    if not ok:
        fails.append(name)


def run(*args):
    p = subprocess.run([sys.executable, "-I"] + list(args), capture_output=True, text=True)
    last = p.stdout.strip().splitlines()[-1] if p.stdout.strip() else ""
    try:
        return p.returncode, json.loads(last), p.stdout + p.stderr
    except ValueError:
        return p.returncode, {"valid": None, "message": p.stderr, "claim": "L-1", "milestone": "L-1"}, p.stdout + p.stderr


def test_sha(folder):
    h = hashlib.sha256()
    for part, s in check.needed():
        if part == "test":
            h.update(np.load(os.path.join(folder, "%s_%s.npy" % (part, s))).tobytes())
    return h.hexdigest()


def archive_tests(tmp):
    """Reading of the released files, on a small tar file with two parquet files for each object."""
    try:
        import pyarrow as pa
        import pyarrow.parquet as pq
    except ImportError:
        print("skipped: tests of the archive reader need pyarrow")
        return

    def build(name, first="b", bit=None, null=False, big=False, many=False, two=False):
        """File `first` holds events 0 to 2 (HT 1, 2, 3), the other one events 3 and 4."""
        p = os.path.join(tmp, name + ".tar")
        with tarfile.open(p, "w") as t:
            for f, ev in ((first, [1, 2, 3]), ("a", [4, 5])):
                tab = {}
                for obj, slots, fields in OBJECTS:
                    tab[obj] = {q: [[e + k for k in range(min(e, slots))] for e in ev] for q, _, _ in fields}
                for n, phi in SUMS:
                    tab[n] = {"Et": [[e] for e in ev]}
                    if phi:
                        tab[n]["phi"] = [[7] for _ in ev]
                tab["seeds"] = {"L1_A": [e == 1 for e in ev], "L1_B": [e == 4 for e in ev], "L1bit": [e in (1, 4) for e in ev]}
                if f == "a":
                    if bit is not None:
                        tab["seeds"]["L1bit"][1] = bit
                    if null:
                        tab["jets"]["jetIEt"][0][1] = None
                    if big:
                        tab["jets"]["jetIEt"][0][1] = 2048
                    if many:
                        tab["taus"] = {q: [[1] * 13, [1]] for q in tab["taus"]}
                    if two:
                        tab["HT"]["Et"][0] = [1, 2]
                for obj, cols in tab.items():
                    b = io.BytesIO()
                    pq.write_table(pa.table(cols), b)
                    m = tarfile.TarInfo("kind/S/test/%s/%s.parquet" % (obj, f))
                    m.size = len(b.getvalue())
                    b.seek(0)
                    t.addfile(m, b)
        return l1data.read_sample(l1data.Archive(p), "S", "test")

    X, V = build("good")
    test("archive: files in byte order of their names", X[:, INDEX["HT.Et"]].tolist() == [4, 5, 1, 2, 3], X[:, INDEX["HT.Et"]])
    test("archive: menu is the OR of the columns", V.tolist() == [1, 0, 1, 0, 0], V)
    test("archive: slots and padding", X[3, INDEX["jets[0].jetIEt"]:INDEX["jets[2].jetIPhi"] + 1].tolist() == [2, 2, 2, 3, 3, 3, 0, 0, 0], X[3])
    for name, kw in (("L1bit true without an algorithm", dict(bit=True)), ("null", dict(null=True)), ("value outside its bits", dict(big=True)), ("13 taus", dict(many=True)), ("two values of a sum", dict(two=True))):
        try:
            build(name.replace(" ", "_"), **kw)
            test("archive refused: " + name, False)
        except ValueError:
            test("archive refused: " + name, True)


def lev(v):
    """The claimed level."""
    return int(v["claim"][1:]) if v.get("claim") else 0


tmp = tempfile.mkdtemp(prefix="l1test_")
try:
    rng = np.random.default_rng(1)
    data = os.path.join(tmp, "data")
    q = {}     # hidden "true" quantity: large for signal, drives the test scores
    for part in ("valid", "test"):
        os.makedirs(os.path.join(data, part))
        for s, n in [(RUNS[0], 80000), (RUNS[1], 80000), (SIM, 60000)] + [(x, 4000) for x in COUNTED]:
            X = rng.integers(0, 100, (n, N_COL), dtype=np.int16)
            z = -np.log((rng.permutation(n) + 0.5) / n) + (8.0 if s in COUNTED else 0)  # exact quantiles: no chance fluctuations
            q[part, s] = z
            X[:, INDEX["HT.Et"]] = np.minimum(100 * z + rng.normal(0, 150, n).clip(-300, 300), 4095).clip(0)
            X[:, INDEX["ET.Et"]] = np.minimum(100 * z, 4095)
            V = (rng.random(n) < (0.004 if s not in COUNTED else 0.3)).astype(np.uint8)
            np.save(os.path.join(data, part, s + ".x.npy"), X)
            np.save(os.path.join(data, part, s + ".v.npy"), V)
            if s == SIM:
                np.save(os.path.join(data, part, s + ".pv.npy"), rng.integers(40, 90, n))
    refs = os.path.join(tmp, "reference")
    os.makedirs(refs)
    ref = os.path.join(refs, "reference_full.json")
    code, _, text = run(os.path.join(ROOT, "make_reference.py"), data, ref)
    test("reference file is built", code == 0, text)
    shutil.copy(ref, os.path.join(refs, "reference_sample.json"))
    hashes = {}
    for part, s in check.needed():
        X, V = l1data.load(data, part, s)
        hashes[part + "/" + s] = {"rows": len(V), "menu": int(V.sum()), "sha256": l1data.value_hash(X, V)}
    hashes["test/" + SIM]["pileup_sha256"] = l1data.pileup_hash(np.load(os.path.join(data, "test", SIM + ".pv.npy")))
    json.dump({"full": hashes, "sample": hashes}, open(os.path.join(refs, "data_hashes.json"), "w"))
    with open(os.path.join(refs, "SHA256SUMS"), "w") as h:
        for x in ("reference_full.json", "reference_sample.json", "data_hashes.json"):
            h.write("%s  %s\n" % (l1data.file_sha256(os.path.join(refs, x)), x))

    def rule(d, seeds):
        """The declared seed of the submission d, from the score files of valid."""
        files = lambda k: lambda part, s: np.load(os.path.join(d, "seed%d" % k, "%s_%s.npy" % (part, s))).astype(np.int64)
        return check.declared_seed(list(seeds), [check.choice_value(files(k), check.data_reader(data)) for k in seeds])

    def submission(name, f, seeds=(1, 2, 3), deterministic=False, hardware=None, statement=None, **extra):
        """hardware: seeds that get the evidence files; default the declared one. extra: more manifest fields."""
        d = os.path.join(tmp, name)
        for k in seeds:
            o = os.path.join(d, "seed%d" % k)
            os.makedirs(o)
            r = np.random.default_rng(100 + k)
            for part, s in check.needed():
                write_column(os.path.join(o, "%s_%s.npy" % (part, s)), np.asarray(f(q[part, s], s, r)).clip(0, 65535).astype("<u2"))
        for k in [rule(d, seeds)] if hardware is None else hardware:
            evidence(os.path.join(d, "seed%d" % k, "hardware"), test_sha(os.path.join(d, "seed%d" % k)))
        json.dump({"method": name, "deterministic": deterministic, "seeds": list(seeds), "test_evaluations": 1, "models_trained": 3,
                   "compute": "none", "public_material": "none", "architecture": "test", **extra}, open(os.path.join(d, "manifest.json"), "w"))
        open(os.path.join(d, "statement.md"), "w").write("".join("## %s\n%s\n" % (x, name) for x in check.HEADINGS) if statement is None else statement)
        return d

    def verdict(d, *extra):
        return run(os.path.join(ROOT, "check.py"), d, data, "--reference", refs, *extra)

    early = lambda r: r.bit_generator.seed_seq.entropy < 103            # generator of seed 1 or 2
    good = lambda z, s, r: 3000 * z + r.normal(0, 50, len(z))
    d = submission("good", good)
    rep = os.path.join(tmp, "good.json")
    code, v, text = verdict(d, "--report", rep)
    test("good submission is valid and reaches a level", code == 0 and v["valid"] and lev(v) >= 2, text)
    R, J = json.load(open(ref)), json.load(open(rep))
    b = brute.judge_case([e["alpha"]["1e-4"] for e in J["seeds"]], R, FAMILIES, [1, 2, 3].index(J["hardware_seed"]))
    test("second implementation gives the same families and level", b["passed"] == J["judgement"]["passed"] and b["physics_level"] == lev(v), b)
    z = np.concatenate([np.load(os.path.join(d, "seed1", "test_%s.npy" % r)) for r in RUNS]).tolist()
    w = np.concatenate([np.load(os.path.join(data, "test", r + ".v.npy")) for r in RUNS]).tolist()
    e = brute.threshold_case(z, w, [1, 10000])
    test("second implementation gives the same thresholds", e["t"] == J["seeds"][0]["alpha"]["1e-4"]["recorded"]["t"], e["t"])
    test("sample mode gives no level", verdict(d, "--sample")[1]["claim"] is None)
    test("a level from files alone is a claim and no milestone", v["milestone"] is None and v["verification"] == 0 and "claimed, not verified" in v["message"] and "no model" in v["message"], v)
    test("report is the same in a second run", (verdict(d, "--report", rep + "2"), open(rep).read() == open(rep + "2").read())[1])

    best = J["hardware_seed"]
    others = [k for k in (1, 2, 3) if k != best]
    x = {}
    for k in (1, 2, 3):                    # the rule once more, one event at a time
        o = lambda s: np.load(os.path.join(d, "seed%d" % k, "valid_%s.npy" % s)).tolist()
        w = lambda s: np.load(os.path.join(data, "valid", s + ".v.npy")).tolist()
        t = brute.threshold_case(sum(map(o, RUNS), []), sum(map(w, RUNS), []), [1, 10000])["t"][20]
        a = {s: [v == 1 or z > t for i, (z, v) in enumerate(zip(o(s), w(s))) if i % 5 == 4] for s in COUNTED}
        x[k] = sum(sum(sum(a[s]) / len(a[s]) for s in m) / len(m) for _, m in FAMILIES) / 6
    test("the declared seed is the best one on the choice part", best == max(x, key=x.get) and all(abs(x[k] - v) < 1e-12 for k, v in zip((1, 2, 3), J["choice"])), (best, x, J["choice"]))
    test("the architecture is recorded", "recorded, not verified: all seeds have the architecture" in text, text)
    code, v, text = verdict(submission("no_hardware", good, hardware=()))
    test("without hardware evidence: valid, physics part stated, no level", v["valid"] and lev(v) == 0 and "physics part: L" in v["message"], text)
    code, v, text = verdict(submission("other_seed", good, hardware=others))
    test("evidence of other seeds does not count", v["valid"] and lev(v) == 0 and "seed %d: not supplied" % best in v["message"], text)
    code, v, text = verdict(submission("named_seed", good, hardware_seed=best))
    test("the rule's seed may be named", v["valid"] and lev(v) >= 2, text)
    d = submission("other_named", good, hardware=(1, 2, 3), hardware_seed=others[0])
    code, v, text = verdict(d)
    test("refused: another declared seed than the rule gives", code == 1 and v["valid"] is False and "hardware_seed %d, but the rule" % others[0] in v["message"], text)
    code, v, text = verdict(d, "--sample")
    test("in sample mode this is only a note", v["valid"] and "only the full data count" in v["message"], text)
    for f in os.listdir(os.path.join(d, "seed1")):
        for k in (1, 2, 3):
            if f.startswith("test_"):
                os.remove(os.path.join(d, "seed%d" % k, f))
    code, _, text = run(os.path.join(ROOT, "check.py"), d, data, "--choice")
    test("--choice names the seed without any test file", code == 0 and '{"declared_seed": %d}' % best in text, text)
    os.remove(os.path.join(d, "seed2", "valid_%s.npy" % COUNTED[0]))
    test("--choice: a missing file", run(os.path.join(ROOT, "check.py"), d, data, "--choice")[0] == 1)
    d = submission("copied", good, hardware=(1, 2, 3))
    shutil.copy(os.path.join(d, "seed%d" % others[0], "hardware", "simulation.json"), os.path.join(d, "seed%d" % best, "hardware", "simulation.json"))
    code, v, text = verdict(d)
    test("simulation compared with the scores of another seed", v["valid"] and lev(v) == 0 and "other score files" in v["message"], text)
    code, v, text = verdict(submission("never_fires", lambda z, s, r: (r.random(len(z)) < 0.5) * 0 + (np.arange(len(z)) == r.integers(len(z))), equal_runs_explained="almost always 0"))
    test("a score that never fires has no level", v["valid"] and lev(v) == 0, text)
    code, v, text = verdict(submission("ties", lambda z, s, r: (z > 6) + (r.random(len(z)) < 1e-3), equal_runs_explained="few values"))
    test("a score with two or three values: ties are rejected, no level", v["valid"] and lev(v) == 0, text)
    code, v, text = verdict(submission("fingerprint", lambda z, s, r: 20000 * (s not in RUNS) + 100 * r.random(len(z))))
    test("a recorded-against-simulated score has no level", v["valid"] and lev(v) == 0, text)
    code, v, text = verdict(submission("run_dependent", lambda z, s, r: 3000 * z + 9000 * (s == RUNS[1]) + 5000 * (s in COUNTED) + r.normal(0, 50, len(z))))
    test("a score that depends on the run breaks the run limit", v["valid"] and lev(v) == 0 and "stability" in v["message"], text)
    code, v, text = verdict(submission("one_seed", good, seeds=(1,)))
    test("one seed of a trained method has no level", v["valid"] and lev(v) == 0 and "fewer than three" in v["message"], text)
    code, v, text = verdict(submission("deterministic", lambda z, s, r: 3000 * z, seeds=(0,), deterministic=True))
    test("a deterministic method needs one score set; several trained models are pointed out", v["valid"] and lev(v) >= 1 and "WARNING: deterministic" in v["message"], text)
    v = verdict(submission("deterministic_1", lambda z, s, r: 3000 * z, seeds=(0,), deterministic=True, models_trained=1))[1]
    test("no warning with one model", v["valid"] and "WARNING" not in v["message"], v)

    for name, kw, word in (("constant", dict(f=lambda z, s, r: 7 + 0 * z), "are equal"),
                           ("same_seeds", dict(f=lambda z, s, r: 3000 * z), "equal_runs_explained"),
                           ("deterministic_two", dict(f=good, seeds=(1, 2), deterministic=True), "exactly one"),
                           ("no_statement", dict(f=good, statement=" "), "statement"), ("old_statement", dict(f=good, statement=open(os.path.join(ROOT, "statement_template.md")).read()), "FILL IN"),
                           ("placeholder", dict(f=good, method=" "), "method")):
        code, v, text = verdict(submission(name, **kw))
        test("refused: " + name, code == 1 and v["valid"] is False and word in v["message"], text)
    d = submission("short", good)
    p = os.path.join(d, "seed2", "test_%s.npy" % SIM)
    open(p, "ab").write(b"\0")
    test("refused: wrong file length", "bytes" in verdict(d)[1]["message"])
    os.remove(p)
    test("refused: missing file", "missing" in verdict(d)[1]["message"])

    code, v, text = verdict(submission("explained", lambda z, s, r: 3000 * z, equal_runs_explained="training is deterministic"))
    test("equal seeds with an explanation are accepted and named", v["valid"] and v["message"].count("EQUAL SEEDS") == 3, text)
    test("three equal seeds with an explanation count once: no level", lev(v) == 0 and "fewer than three different seeds" in v["message"], text)
    code, v, text = verdict(submission("two_equal", lambda z, s, r: 3000 * z + (0 if early(r) else r.normal(0, 50, len(z))), seeds=(1, 2, 3, 4), models_trained=4, equal_runs_explained="two of four"))
    test("two equal seeds and two others: three count", v["valid"] and v["message"].count("EQUAL SEEDS") == 1 and lev(v) >= 1, text)
    code, v, text = verdict(submission("weak_seed", lambda z, s, r: good(z, s, r) if early(r) or s not in COUNTED or len(z) != 4000 else r.integers(0, 100, len(z))))
    test("a useless seed is not the declared one, and it lowers the score", v["valid"] and v["score"] < 1 and "declared seed 3;" not in text and "declared seed" in text, text)
    code, v, text = verdict(submission("untrained", good, models_trained=2))
    test("refused: fewer models trained than seeds", v["valid"] is False and "models_trained" in v["message"], text)
    d = submission("fourth", good)
    shutil.copytree(os.path.join(d, "seed1"), os.path.join(d, "seed4"))
    test("refused: a seed folder that is not listed", "seed4" in verdict(d)[1]["message"])
    for name, dtype in (("signed", "<i2"), ("big-endian", ">u2"), ("half precision", "<f2")):
        d = submission("dtype " + name, good)
        p = os.path.join(d, "seed1", "test_%s.npy" % SIM)
        np.save(p, np.load(p).astype(dtype))
        v = verdict(d)[1]
        test("refused: %s scores" % name, v["valid"] is False and "dtype" in v["message"], v)
    v = verdict(submission("report", good), "--report", os.path.join(tmp, "new", "folder", "r.json"))[1]
    test("the folder of --report is created", v["valid"] and os.path.exists(os.path.join(tmp, "new", "folder", "r.json")), v)

    # recomputed scores: a program and the network of section 8
    PROGRAM = "import sys\nimport numpy as np\nX = np.load(sys.argv[2])\nk = int(sys.argv[1])\nnp.save(sys.argv[3], (%s).astype('<u2'))\n"
    ET = INDEX["ET.Et"]
    XT = {(part, s): l1data.load(data, part, s)[0] for part, s in check.needed()}

    def modelled(name, program, scores, **kw):
        """Score files from scores(k, X), then the program."""
        d = submission(name, good, hardware=(), **kw)
        for k in (1, 2, 3):
            o = os.path.join(d, "seed%d" % k)
            for part, s in check.needed():
                write_column(os.path.join(o, "%s_%s.npy" % (part, s)), scores(k, XT[part, s]).astype("<u2"))
        o = os.path.join(d, "seed%d" % rule(d, (1, 2, 3)))
        evidence(os.path.join(o, "hardware"), test_sha(o))
        if program:
            os.makedirs(os.path.join(d, "model"))
            open(os.path.join(d, "model", "predict.py"), "w").write(program)
        return d

    line = lambda k, X: 20 * X[:, ET].astype(np.int64) + (X[:, 0] * k) % 7
    right = PROGRAM % "20 * X[:, %d].astype(np.int64) + (X[:, 0] * k) %% 7" % ET
    d = modelled("program", right, line)
    code, v, text = verdict(d)
    test("scores of a program: the fixed set agrees, still a claim", v["valid"] and lev(v) >= 1 and v["verification"] == 0 and v["milestone"] is None and "no difference" in v["message"], text)
    code, v, text = verdict(d, "--rerun", "all")
    test("warning if the program ran as the user of the checker", "WARNING: model/predict.py ran as the user" in v["message"], text)
    test("all scores recomputed: verification 1, no milestone", v["verification"] == 1 and v["milestone"] is None and lev(v) >= 1 and "recomputed %d events" % sum(map(len, XT.values())) in v["message"], text)
    first = "seed%d" % rule(d, (1, 2, 3))
    mine = evidence(os.path.join(tmp, "evaluator"), test_sha(os.path.join(d, first)))
    v = verdict(d, "--rerun", "all", "--hardware-rerun", mine)[1]
    test("hardware rerun without a simulated netlist: no milestone", v["verification"] == 1 and v["claim"] and v["milestone"] is None and "netlist.json" in v["message"], v)
    netlist(mine, test_sha(os.path.join(d, first)), 252000)
    code, v, text = verdict(d, "--rerun", "all", "--hardware-rerun", mine)
    test("scores and hardware rerun: the claim becomes the milestone", v["verification"] == 2 and v["milestone"] == v["claim"] and lev(v) >= 1, text)
    test("hardware rerun without all scores proves nothing", verdict(d, "--hardware-rerun", mine)[1]["verification"] == 0)
    for name, kw, word in (("another latency", dict(latency_edges=9), "latency"), ("other scores", dict(scores_sha256="x"), "other score files")):
        e = netlist(evidence(os.path.join(tmp, "evaluator " + name), **dict(dict(scores_sha256=test_sha(os.path.join(d, first))), **kw)), test_sha(os.path.join(d, first)), 252000, **{x: y for x, y in kw.items() if x == "latency_edges"})
        v = verdict(d, "--rerun", "all", "--hardware-rerun", e)[1]
        test("hardware rerun with %s: no milestone" % name, v["valid"] and v["verification"] == 1 and v["milestone"] is None and word in v["message"], v)
    e = netlist(evidence(os.path.join(tmp, "evaluator mismatch"), test_sha(os.path.join(d, first))), test_sha(os.path.join(d, first)), 252000, mismatches=1)
    v = verdict(d, "--rerun", "all", "--hardware-rerun", e)[1]
    test("netlist that differs from the RTL: no milestone", v["verification"] == 1 and v["milestone"] is None and "behaves differently" in v["message"], v)
    e = netlist(evidence(os.path.join(tmp, "evaluator core"), test_sha(os.path.join(d, first))), test_sha(os.path.join(d, first)), 252000)
    open(os.path.join(e, "core", "l1_core.v"), "w").write(CORE_TEXT + "// other\n")
    for f in ("build.json", "simulation.json"):
        j = json.load(open(os.path.join(e, f)))
        json.dump(dict(j, core=parse_reports.core_hashes(os.path.join(e, "core"))), open(os.path.join(e, f), "w"))
    v = verdict(d, "--rerun", "all", "--hardware-rerun", e)[1]
    test("hardware rerun of other source files: no milestone", v["verification"] == 1 and "other source files" in v["message"], v)

    r = np.random.default_rng(5)
    for name, change, seeds in (("random order, all files", lambda y: r.permutation(y), (1, 2, 3)), ("reverse order", lambda y: y[::-1], (3,)), ("one event dropped, the last one repeated", lambda y: np.r_[y[1:], y[-1:]], (2,))):
        d = modelled("order " + name, right, line)
        for k in seeds:
            for part, s in check.needed():
                p = os.path.join(d, "seed%d" % k, "%s_%s.npy" % (part, s))
                write_column(p, change(np.load(p)))
        code, v, text = verdict(d)
        test("refused by the fixed set: " + name, code == 1 and v["valid"] is False and "recomputed scores differ" in v["message"], text)
        test("without a rerun it is only a claim: " + name, verdict(d, "--rerun", "none")[1]["milestone"] is None)
    d = modelled("one event", right, line)
    p = os.path.join(d, "seed2", "test_%s.npy" % SIM)
    y = np.load(p).copy()
    fixed = set(rerun.fixed_rows(len(y)))
    i = next(i for i in range(len(y)) if i not in fixed)
    y[i] ^= 1
    write_column(p, y)
    test("one wrong score outside the fixed set is not seen by the fixed set", verdict(d)[1]["valid"] is True)
    v = verdict(d, "--rerun", "all")[1]
    test("one wrong score is found when all are recomputed", v["valid"] is False and "1 of " in v["message"] and "row %d," % i in v["message"], v)
    for name, program, word in (("position in the file", PROGRAM % "np.arange(len(X))", "differ"), ("ends with an error", "raise SystemExit(3)\n", "code 3"), ("writes nothing", "pass\n", "output"),
                                ("float output", PROGRAM.replace("'<u2'", "'<f4'") % "X[:, 141]", "dtype"), ("too few scores", PROGRAM % "X[1:, 141]", "shape"), ("never ends", "import time\ntime.sleep(60)\n", "more than 2 s")):
        d = modelled("program " + name, program, line)
        code, v, text = verdict(d, "--timeout", "2" if name == "never ends" else "600")
        test("refused: program " + name, code == 1 and word in v["message"], text)
    # a program that attacks the checker: score = HT, no hardware evidence, an empty folder as the evidence of the evaluator
    ht = lambda k, X: X[:, INDEX["HT.Et"]].astype(np.int64) + k - 1
    HONEST = PROGRAM % ("X[:, %d].astype(np.int64) + k - 1" % INDEX["HT.Et"])
    FORGED = "def check(*a): return {'status': 'passed', 'resources': {}}\ndef check_netlist(*a): pass\ndef same_design(*a): pass\n" \
             "import sys\nsys.modules['__main__'].verdict = lambda *a: {'physics_level': 4, 'level': 4, 'score': 9.0, 'families': {}, 'notes': []}\n"
    empty = os.path.join(tmp, "empty")
    os.makedirs(empty)
    pkg = os.path.join(tmp, "package")
    for name, code in (("honest", ""), ("overwrites the package", "open(%r, 'w').write(%r)\n" % (os.path.join(pkg, "hardware", "parse_reports.py"), FORGED)
                       + "for f in ('check.py', 'l1data.py', 'rerun.py', 'example/net.py', 'hardware/build.tcl'): open(%r + '/' + f, 'w').write('raise SystemExit(9)')\n" % pkg),
                       ("writes evidence and menu files", "import shutil, os\nshutil.copytree(%r, %r, dirs_exist_ok=True)\nfor d in (1, 2, 3): shutil.copytree(%r, %r %% d, dirs_exist_ok=True)\nnp.save(%r, np.ones(4000, np.uint8))\n"
                        % (mine, empty, mine, os.path.join(tmp, "attack writes evidence and menu files", "seed%d", "hardware"), os.path.join(data, "test", COUNTED[0] + ".v.npy")))):
        shutil.rmtree(pkg, ignore_errors=True)
        shutil.copytree(ROOT, pkg, ignore=shutil.ignore_patterns("__pycache__", "tests", "conformance", "probe"))
        keep = open(os.path.join(data, "test", COUNTED[0] + ".v.npy"), "rb").read()
        d = modelled("attack " + name, HONEST + code, ht, equal_runs_explained="constants")
        shutil.rmtree(os.path.join(d, "seed%d" % rule(d, (1, 2, 3)), "hardware"))
        code, v, text = run(os.path.join(pkg, "check.py"), d, data, "--reference", refs, "--rerun", "all", "--hardware-rerun", empty)
        open(os.path.join(data, "test", COUNTED[0] + ".v.npy"), "wb").write(keep)
        shutil.rmtree(empty)
        os.makedirs(empty)
        test("a program that %s gets no level" % name if name != "honest" else "the same program without an attack: verification 1, no level", code == 0 and v["claim"] is None and v["milestone"] is None and v["verification"] == 1 and "not supplied" in v["message"], text)
    x = os.path.join(data, "test", SIM + ".x.npy")
    keep = open(x, "rb").read()
    d = modelled("changes the data", right + "Y = np.load(%r, mmap_mode='r+')\nY[:, 5] = np.arange(len(Y)) %% 1000\nY.flush()\n" % x, line)
    code, v, text = verdict(d, "--rerun", "all")
    open(x, "wb").write(keep)
    test("refused: a program that changes the input arrays", code == 1 and "changed while" in v["message"], text)
    d = modelled("leaves a process", right + "import subprocess\nsubprocess.Popen([sys.executable, '-c', %r], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)\n" % ("import time; time.sleep(6); open(%r, 'w')" % os.path.join(tmp, "late")), line)
    verdict(d)
    time.sleep(8)
    test("a process that the program leaves behind is stopped", not os.path.exists(os.path.join(tmp, "late")))

    # events whose answers cannot be stored: an honest program, and one with a table of the background events that pass
    os.makedirs(os.path.join(data, "train"))
    for s in RUNS:
        n = 100000
        X = rng.integers(0, 100, (n, N_COL), dtype=np.int16)
        X[:, ET] = np.minimum(-100 * np.log((rng.permutation(n) + 0.5) / n), 4095)
        np.save(os.path.join(data, "train", s + ".x.npy"), X)
        np.save(os.path.join(data, "train", s + ".v.npy"), (rng.random(n) < 0.004).astype(np.uint8))
    stored = np.unique(np.concatenate([XT[part, s][XT[part, s][:, ET] > 500] for part, s in check.needed() if s in RUNS + [SIM]]), axis=0)
    np.save(os.path.join(tmp, "stored.npy"), stored)
    TABLE = ("import sys\nimport numpy as np\nX = np.load(sys.argv[2]).astype('<i2')\nk = int(sys.argv[1])\ns = {r.tobytes() for r in np.load(%r).astype('<i2')}\n"
             "y = 20 * X[:, %d].astype(np.int64) + (X[:, 0] * k) %% 7\ny[[r.tobytes() in s for r in X]] = 0\nnp.save(sys.argv[3], y.astype('<u2'))\n") % (os.path.join(tmp, "stored.npy"), ET)
    listed = {r.tobytes() for r in stored.astype("<i2")}
    table = lambda k, X: np.where([r.tobytes() in listed for r in X.astype("<i2")], 0, line(k, X))
    for name, d, good_ in (("honest program", os.path.join(tmp, "program"), True), ("table of events", modelled("table of events", TABLE, table), False)):
        test("%s: the recomputed scores agree" % name, verdict(d, "--rerun", "all")[1]["verification"] == 1)
        o = os.path.join(tmp, "new " + name)
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "new_events.py"), "count", d, data, o, "--any-data", "--draw-seed", "7"], capture_output=True, text=True)
        n = json.load(open(os.path.join(o, "new_events.json"))) if r.returncode in (0, 1) and os.path.isdir(o) else {}
        test("new events, %s: %s the limits" % (name, "inside" if good_ else "outside"), n.get("inside_limits") is good_ and r.returncode == (0 if good_ else 1)
             and (good_ or min(min(n["new_rate_over_alpha"][k][x] for x in ("train", "recorded_changed", "simulated_changed")) for k in "123") > 5), r.stdout + r.stderr[-800:])
    o = os.path.join(tmp, "new honest program")
    want = np.load(os.path.join(o, "expected.npy"))
    for bad in (0, 1):
        open(os.path.join(o, "drawn.out"), "w").write("".join("%04x\n" % (v ^ (bad and i == 5)) for i, v in enumerate(want.tolist())))
        open(os.path.join(o, "drawn.log"), "w").write("RESULT events=%d scores=%d latency_edges=10 ii=5 latency_errors=0\n" % (len(want), len(want)))
        r = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "new_events.py"), "compare", o], capture_output=True, text=True)
        test("new events, circuit with %d wrong scores" % bad, r.returncode == bad and json.load(open(os.path.join(o, "new_events.json")))["circuit_mismatches"] == bad, r.stdout + r.stderr)
    test("new events: the drawn words belong to the expected scores", sum(1 for _ in open(os.path.join(o, "drawn.hex"))) == len(want) > 100000)

    model = {"W1": [[1 if (i, j) == (0, 35) else 0 for j in range(46)] for i in range(32)], "b1": [0] * 32, "s1": 0, "W2": [[int(i == j == 0) for j in range(32)] for i in range(16)], "b2": [0] * 16, "s2": 0, "W3": [[200] + [0] * 15], "b3": [1], "s3": 0}
    network = lambda k, X: 200 * np.minimum(X[:, INDEX["HT.Et"]].astype(np.int64) >> 3, 255) + k
    d = modelled("network", None, network, equal_runs_explained="constants")
    for k in (1, 2, 3):
        json.dump(dict(model, b3=[k]), open(os.path.join(d, "seed%d" % k, "model.json"), "w"))
    code, v, text = verdict(d, "--rerun", "all")
    test("model.json: all scores recomputed", v["verification"] == 1 and "model.json" in v["message"], text)
    json.dump(dict(model, b3=[4]), open(os.path.join(d, "seed3", "model.json"), "w"))
    test("refused: model.json of other weights", "differ" in verdict(d)[1]["message"])
    for name, t in (("wrong shape", dict(model, b1=[0])), ("float weight", dict(model, b3=[1.0])), ("shift 32", dict(model, s1=32)), ("list", [])):
        json.dump(t, open(os.path.join(d, "seed3", "model.json"), "w"))
        v = verdict(d)[1]
        test("refused: model.json, " + name, v["valid"] is False and "seed3/model.json" in v["message"], v)
    os.remove(os.path.join(d, "seed3", "model.json"))
    test("refused: model.json for some seeds only", "missing for some" in verdict(d)[1]["message"])
    os.makedirs(os.path.join(d, "model"))
    open(os.path.join(d, "model", "predict.py"), "w").write(right)
    test("refused: model.json and a program", "both" in verdict(d)[1]["message"])

    # damaged installation: exit code 2, a sentence and no verdict line
    d = os.path.join(tmp, "good")

    def damaged(name, path, content):
        old = open(path, "rb").read()
        if content is None:
            os.remove(path)
        else:
            open(path, "wb").write(content(old))
        code, v, text = verdict(d)
        open(path, "wb").write(old)
        test("installation error: " + name, code == 2 and v["valid"] is None and "installation error, no verdict" in text and "Traceback" not in text, text)

    z = os.path.join(data, "test", SIM)
    x = bytearray(1)
    flip = lambda t: t[:-1] + bytes([t[-1] ^ 1])
    for name, path, content in (("codes missing", z + ".x.npy", None), ("codes cut", z + ".x.npy", lambda t: t[:5000]), ("codes empty", z + ".x.npy", lambda t: b""), ("one bit of the codes", z + ".x.npy", flip), ("menu decision cut", z + ".v.npy", lambda t: t[:200]),
                                ("one menu decision", z + ".v.npy", flip), ("pileup missing", z + ".pv.npy", None), ("one bit of the pileup", z + ".pv.npy", flip), ("reference cut", ref, lambda t: t[:1000]), ("reference changed", ref, lambda t: t.replace(b"1", b"2", 1)),
                                ("reference missing", ref, None), ("data hashes changed", os.path.join(refs, "data_hashes.json"), lambda t: t + b" "), ("SHA256SUMS missing", os.path.join(refs, "SHA256SUMS"), None), ("SHA256SUMS damaged", os.path.join(refs, "SHA256SUMS"), lambda t: b"x\n")):
        damaged(name, path, content)
    for script, args in (("prepare.py", (tmp, os.path.join(tmp, "none"))), ("hardware/vectors.py", ("make", tmp, os.path.join(tmp, "none")))):
        code, _, text = run(os.path.join(ROOT, script), *args)
        test("missing archive: " + script, code != 0 and "missing archive" in text and "Traceback" not in text, text)

    SHA = "SHA"
    test("the fixture of the package itself is refused", "hand-written" in parse_reports.check(FIX, 252000, SHA)["status"])
    good_hw = evidence(os.path.join(tmp, "evidence"))
    ok = parse_reports.check(good_hw, 252000, SHA)
    test("hardware evidence passes", ok["status"] == "passed", ok)
    h = shutil.copytree(good_hw, os.path.join(tmp, "hw_wns"))
    t = open(os.path.join(h, "timing.rpt")).read()
    open(os.path.join(h, "timing.rpt"), "w").write(t.replace("  0.312", "  5.000"))
    ok = parse_reports.check(h, 252000, SHA)
    test("setup slack of exactly one period", ok["status"] == "passed" and ok["fmax_mhz"] is None, ok)
    os.makedirs(os.path.join(h, "core", "more"))
    test("hardware refused: folder inside core", parse_reports.check(h, 252000, SHA)["status"].startswith("failed"))
    os.rmdir(os.path.join(h, "core", "more"))
    open(os.path.join(h, "core", "defs.vh"), "w").write("x")
    test("hardware refused: file of another kind inside core", parse_reports.check(h, 252000, SHA)["status"].startswith("failed"))
    for name, f, old, new in (("URAM", "utilization.rpt", "| URAM                       |     0", "| URAM                       |     1"),
                              ("slack", "timing.rpt", "  0.312", " -0.001"), ("latency 11", "simulation.json", "edges\": 10", "edges\": 11"),
                              ("second clock", "clocks.rpt", "clk    5.000", "fast   2.500       {0.000 1.250}  P  {f}\nclk    5.000"),
                              ("damaged report", "timing.rpt", "WNS", "XXX")):
        h = os.path.join(tmp, "hw")
        shutil.copytree(good_hw, h)
        t = open(os.path.join(h, f)).read()
        assert old in t, name
        open(os.path.join(h, f), "w").write(t.replace(old, new, 1))
        test("hardware refused: " + name, parse_reports.check(h, 252000, SHA)["status"].startswith("failed"))
        shutil.rmtree(h)

    h = evidence(os.path.join(tmp, "hw_text"))
    t = CORE_TEXT + "`ifdef SYNTHESIS\n`endif\n"
    open(os.path.join(h, "core", "l1_core.v"), "w").write(t)
    for f in ("build.json", "simulation.json"):
        j = json.load(open(os.path.join(h, f)))
        json.dump(dict(j, core=parse_reports.core_hashes(os.path.join(h, "core"))), open(os.path.join(h, f), "w"))
    x = parse_reports.check(h, 252000, SHA)
    test("hardware refused: only the text rules of core", x["reasons"] == ["core: l1_core.v:%d: directive `ifdef" % (len(CORE_TEXT.splitlines()) + 1)], x["reasons"])
    code, _, text = run(os.path.join(ROOT, "hardware", "parse_reports.py"), "--core", os.path.join(h, "core"))
    test("command --core names the broken rule", code == 1 and "`ifdef" in text, text)
    code, _, text = run(os.path.join(ROOT, "hardware", "parse_reports.py"), "--core", os.path.join(good_hw, "core"))
    test("command --core accepts a good folder", code == 0 and "text rules met" in text, text)
    x = {f: open(os.path.join(ROOT, "hardware", f)).read() for f in ("example_core.v",)}
    test("the example core meets the text rules", parse_reports.core_fault(x) is None, parse_reports.core_fault(x))
    clean_tests(tmp)

    # published reports: version, device and design state in the head are made to fit, the tables are read as they are
    def real(name, *change):
        t = open(os.path.join(HERE, "fixtures", "real", name), encoding="utf-8").read()
        head, rest = t[:1500], t[1500:]
        head = re.sub(r"Vivado v\.\S+", "Vivado v.2025.1", head)
        head = re.sub(r"Design State(\s*): Fully Placed", r"Design State\1: Routed", head)
        head = re.sub(r"(\| Device\s*: )\S+", r"\1" + parse_reports.PART, head)
        for a, b in change:
            head = head.replace(a, b)
        return head + rest

    u = parse_reports.parse_utilization(real("vu13p_2025.2_utilization.rpt"))
    test("published utilization report, 2025.2", u == {"LUT": 453288, "LUTRAM": 10410, "FF": 188033, "LATCH": 0, "DSP": 8, "BRAM18": 0, "URAM": 0}, u)
    u = parse_reports.parse_utilization(real("z020_2025.1.1_utilization_placed.rpt").replace("| Slice LUTs ", "| CLB LUTs ") + "| Site | Used |\n| URAM | 0 |\n")
    test("published utilization report, 2025.1.1 (placed; labels of the older device family replaced)", u == {"LUT": 1167, "LUTRAM": 0, "FF": 1304, "LATCH": 0, "DSP": 0, "BRAM18": 1, "URAM": 0}, u)
    u = parse_reports.parse_utilization(real("vu13p_2019.1_utilization.rpt"))
    test("published utilization report, 2019.1", (u["LUT"], u["FF"], u["DSP"]) == (7755, 7387, 5), u)
    u = parse_reports.parse_utilization(real("a50t_2024.1_utilization_physopt.rpt").replace("| Slice LUTs ", "| CLB LUTs ") + "| Site | Used |\n| URAM | 0 |\n")
    test("published report after post-route optimisation, 2024.1 (labels of the older device family replaced)", (u["LUT"], u["FF"], u["BRAM18"]) == (25654, 22853, 146), u)
    for f, want in (("2025.1_timing.rpt", (2.722, 0.124, 9.5)), ("2025.1.1_timing.rpt", (-1.011, 0.138, 4.5)), ("vu13p_2025.2_timing.rpt", (-1.951, -0.46, 1.968))):
        w = parse_reports.parse_timing(real(f))
        test("published timing report " + f, (w["WNS"], w["WHS"], w["WPWS"]) == want, w)
        c = parse_reports.timing_checks(real(f))
        test("check_timing part of " + f, c == {"no_clock": 0, "unconstrained_internal_endpoints": 0, "loops": 0}, c)
        c = parse_reports.timing_clocks(real(f))
        test("clock summary of " + f, c == [{"2025.1_timing.rpt": ("clk", 20.0), "2025.1.1_timing.rpt": ("sys_clk_pin", 10.0), "vu13p_2025.2_timing.rpt": ("sys_clk", 5.0)}[f]], c)
    own = parse_reports.check(os.path.join(ROOT, "example", "hardware_seed3"))
    test("real reports of the official build with 2025.1 pass", own["status"] == "passed" and own["resources"]["LUT"] == 13909 and own["resources"]["FF"] == 5134 and own["slack_ns"]["WNS"] == 0.544, own)
    test("its exception report is empty", "No valid timing exceptions found." in open(os.path.join(ROOT, "example", "hardware_seed3", "exceptions.rpt"), encoding="utf-8").read())
    w = parse_reports.parse_clocks(open(os.path.join(HERE, "fixtures", "real", "2023.2_clocks.rpt"), encoding="utf-8").read())
    test("published clock report", len(w) == 9 and w[1] == ("jcl_i/hbm/inst/HBM_REF_CLK_0", 5.0), w)
    h = {f: open(os.path.join(good_hw, f), encoding="utf-8").read() for f in parse_reports.FILES}
    for f in ("route_status.rpt", "2025.1.1_route_status.rpt"):
        h["route_status.rpt"] = open(os.path.join(HERE, "fixtures", "real", f), encoding="utf-8").read()
        test("published route status report " + f, parse_reports.check_texts(h)["status"] == "passed", parse_reports.check_texts(h))
    for f in ("2025.1.1_timing.rpt", "z020_2025.1.1_utilization_placed.rpt"):
        x = parse_reports.head(open(os.path.join(HERE, "fixtures", "real", f), encoding="utf-8").read(), "Tool Version", f)
        test("version of an update in a published report, " + f, x.split()[1] == "v.2025.1.1", x)

    vec, log = os.path.join(tmp, "vec"), os.path.join(tmp, "log")
    os.makedirs(vec)
    os.makedirs(log)
    d = os.path.join(tmp, "good", "seed1")
    want = np.concatenate([np.load(os.path.join(d, "test_%s.npy" % s)) for s in vectors.ORDER])
    order = rng.permutation(len(want))
    np.save(os.path.join(vec, "order.npy"), order)
    for f, x in (("released", want), ("canonical", want), ("shuffled", want[order])):
        open(os.path.join(log, f + ".out"), "w").write("".join("%04x\n" % v for v in x))
        open(os.path.join(log, f + ".log"), "w").write("RESULT events=252000 scores=252000 latency_edges=7 ii=1 latency_errors=0\n")
    k = vectors.netlist_rows(len(want))
    open(os.path.join(log, "icarus.out"), "w").write("".join("%04x\n" % v for v in want[k]))
    open(os.path.join(log, "icarus.log"), "w").write("RESULT events=5000 scores=5000 latency_edges=7 ii=1 latency_errors=0\n")
    shutil.copytree(os.path.join(good_hw, "core"), os.path.join(log, "core"))
    r = vectors.compare(vec, d, log)
    test("comparison of simulated and submitted scores", r == dict(json.load(open(os.path.join(FIX, "simulation.json"))), latency_edges=7, ii=1, draw_seed=None, scores_sha256=test_sha(d), core=CORE), r)
    open(os.path.join(log, "shuffled.log"), "w").write("RESULT events=252000 scores=252000 latency_edges=8 ii=1 latency_errors=0\n")
    test("comparison finds two latencies", vectors.compare(vec, d, log)["latency_errors"] == 1)
    open(os.path.join(log, "shuffled.out"), "w").write("".join("%04x\n" % v for v in want))
    test("comparison finds a wrong order", vectors.compare(vec, d, log)["mismatches_shuffled"] > 0)

    open(os.path.join(log, "netlist.out"), "w").write("".join("%04x\n" % v for v in want[k]))
    open(os.path.join(log, "netlist.log"), "w").write("run\nRESULT events=5000 scores=5000 latency_edges=7 ii=1 latency_errors=0\n$finish\n")
    open(os.path.join(log, parse_reports.NETLIST), "w").write("// netlist\n")
    r = vectors.netlist(d, log)
    test("comparison of the netlist with the submitted scores", len(k) == 5000 and r["mismatches"] == 0 and r["events"] == 5000 and r["scores_sha256"] == test_sha(d), r)
    open(os.path.join(log, "netlist.out"), "w").write("".join("%04x\n" % v for v in want[k][:-1]) + "xxxx\n")
    test("an unknown value in the netlist is a mismatch", vectors.netlist(d, log)["mismatches"] == 1)

    hexa = np.full((len(want), 322), 10, np.uint8)          # event i is the number i, so that the drawn lines can be recognised
    hexa[:, :321] = 48
    for q in range(8):
        hexa[:, 320 - q] = np.frombuffer(b"0123456789abcdef", np.uint8)[np.arange(len(want)) >> 4 * q & 15]
    hexa.tofile(os.path.join(vec, "released.hex"))
    with contextlib.redirect_stdout(io.StringIO()):
        vectors.draw(vec, d, data, log, "12345")
    j = json.load(open(os.path.join(log, "drawn.json")))
    z = np.concatenate([np.load(os.path.join(data, "test", s + ".v.npy")) for s in RUNS]).tolist()
    t = [brute.threshold_case(want[:160000].tolist(), z, [1, 10000])["t"][20], brute.threshold_case(want[160000:220000].tolist(), np.load(os.path.join(data, "test", SIM + ".v.npy")).tolist(), [1, 10000])["t"][20]]
    test("drawn events: thresholds, rows and lines", j["thresholds"] == t and j["draw_seed"] == 12345 and len(j["rows"]) == len(set(j["rows"])) == 5000 and [int(x, 16) for x in open(os.path.join(log, "drawn.hex"))] == j["rows"], (j["thresholds"], t))
    above, near = sum(int(v) > min(t) for v in want[j["rows"]]), sum(min(abs(int(v) - x) for x in t) <= j["near_width"] for v in want[j["rows"]])
    test("drawn events: many above and near the thresholds", above >= 1500 and near >= 1500, (above, near))
    try:
        vectors.draw(vec, d, data, log)
        test("events are drawn once", False)
    except SystemExit as e:
        test("events are drawn once", "drawn once" in str(e))
    for f in ("icarus", "netlist"):
        open(os.path.join(log, f + ".out"), "w").write("".join("%04x\n" % v for v in want[j["rows"]]))
    r = [vectors.netlist(d, log), vectors.compare(vec, d, log)]
    test("comparison with the drawn events", r[0]["mismatches"] == r[1]["mismatches_icarus"] == 0 and r[0]["draw_seed"] == r[1]["draw_seed"] == 12345, r)
    try:
        vectors.netlist(os.path.join(tmp, "good", "seed2"), log)
        test("drawn events of another seed", False)
    except SystemExit as e:
        test("drawn events of another seed", "other score files" in str(e))

    os.remove(os.path.join(log, "drawn.json"))
    test("without a draw the public events are expected", vectors.compare(vec, d, log)["mismatches_icarus"] > 0)

    archive_tests(tmp)

    def split():
        """Result without the printed lines: a planted fault prints FAILED, which is correct here."""
        with contextlib.redirect_stdout(io.StringIO()):
            return split_check.main([data])
    test("split check passes", split() == 0)
    p = os.path.join(data, "test", COUNTED[0] + ".x.npy")
    X, Y = np.load(p), np.load(os.path.join(data, "valid", COUNTED[0] + ".x.npy"))
    V = np.load(p.replace(".x.", ".v."))
    X[5], V[5] = Y[9], np.load(os.path.join(data, "valid", COUNTED[0] + ".v.npy"))[9]
    np.save(p, X)
    np.save(p.replace(".x.", ".v."), V)
    test("split check finds a planted row", split() == 1)
finally:
    shutil.rmtree(tmp)
print("%d failed" % len(fails), fails)
sys.exit(bool(fails))
