"""Change one scoring rule at a time and confirm that the vectors notice. Every line is (file, text, replacement).

  python conformance/mutate.py [first [last]]

Takes 10 to 30 minutes for all changes."""
import concurrent.futures as cf
import os
import shutil
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S, E, C = "scoring.py", "evaluate.py", "check.py"
MUTATIONS = [
    # scores and bins
    (S, "+ 7.0 * p[:, 2]", "+ 6.99 * p[:, 2]"), (S, "(2.0 * p[:, 1] + p[:, 3])", "(2.0 * p[:, 1] + 2.0 * p[:, 3])"), (S, "69.0 * p[:, 2]", "70.0 * p[:, 2]"),
    (S, "((2.0 * p[:, 1] + p[:, 3]) + 7.0 * p[:, 2])", "(2.0 * p[:, 1] + (p[:, 3] + 7.0 * p[:, 2]))"), (S, "((30.0 * p[:, 0] + p[:, 3]) + 69.0 * p[:, 2])", "(30.0 * p[:, 0] + (p[:, 3] + 69.0 * p[:, 2]))"),
    (S, "return np.where(np.isnan(s), 0.0, s)\n\n\ndef score_c", "return np.where(np.isfinite(s), s, 0.0)\n\n\ndef score_c"), (S, "return np.where(np.isnan(s), 0.0, s)\n\n\ndef score_c", "return np.where(np.isnan(s), np.inf, s)\n\n\ndef score_c"),
    (S, "return np.where(np.isnan(s), 0.0, s)\n\n\ndef bits", "return np.where(np.isnan(s), np.inf, s)\n\n\ndef bits"),
    (S, "p = np.asarray(p).astype(np.float64)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        s = p[:, 0]", "p = np.asarray(p)\n    with np.errstate(divide=\"ignore\", invalid=\"ignore\"):\n        s = p[:, 0]"),
    (S, "> 0.01).any()", "> 0.02).any()"), (S, "> 0.01).any()", "> 0.0100001).any()"), (S, "((q[:, 0] + q[:, 1]) + q[:, 2]) + q[:, 3]", "(q[:, 0] + q[:, 1]) + (q[:, 2] + q[:, 3])"), (S, "(q < 0).any()", "(q < -1).any()"),
    (S, "m = ok & (pt >= a)\n            if b", "m = ok & (pt > a)\n            if b"), (S, "m &= pt < b", "m &= pt <= b"), (S, "(eta < 2.5)", "(eta <= 2.5)"),
    (S, "side=\"right\")\n            spec", "side=\"left\")\n            spec"), (S, "np.floor(2.0 * eta[m])", "np.round(2.0 * eta[m])"),
    (S, "(event // 10) % NG", "event % NG"), (S, "half = group % 2", "half = group // 50"), (S, "601237: 2", "601237: 2, 601589: 2"), (S, "601230: 2, ", ""), (S, "410471: 1, ", ""),
    # weights, counts, E
    (S, "min(WCAP, ", "min(2 * WCAP, "), (S, "nj // (nl * j)", "nj // (nl * j) + 1"), (S, "WONE = 1 << 20", "WONE = 1 << 21"),
    (S, "(q * w + 99) // 100", "(q * w) // 100"), (S, "[77], weighted)", "[76], weighted)"), (S, "+ 1\n        cut = cnt.largest_cut(f", "\n        cut = cnt.largest_cut(f"),
    (S, "np.where(free, 0, cut + 1)", "np.where(free, 0, cut)"), (S, "np.where(free, 0, cut + 1)", "cut + 1"), (S, "side=\"left\")\n                    out[g]", "side=\"right\")\n                    out[g]"), (S, "t[1:] -= c", "t[1:] -= 0 * c"),
    # calibration
    (S, "FLOOR = 2.0 ** -126", "FLOOR = 1e-6"), (S, "class_logp(x, th[1]), class_logp(x, th[0]))", "class_logp(x, th[0]), class_logp(x, th[1]))"), (S, "BETA = (0.01, 100.0)", "BETA = (0.1, 100.0)"), (S, "BETA = (0.01, 100.0)", "BETA = (0.01, 10.0)"),
    (S, "BETA = (0.01, 100.0)", "BETA = (-100.0, 100.0)"), (S, "-np.linalg.solve(h[1:, 1:], g[1:] + b * h[1:, 0])", "d[1:]"), (S, "KAPPA = 1e-6 ", "KAPPA = 1e-7 "), (S, "START = np.array([1.0,", "START = np.array([0.0,"), (S, "KAPPA / 2 * (d * d).sum(1), gr + KAPPA * d", "KAPPA / 2 * (d[:, 0] ** 2), gr + KAPPA * d * [1, 0, 0, 0]"), (S, "np.floor(20.0 * q[:, k])", "np.floor(10.0 * q[:, k])"),
    (S, "    if (n == 0).any():\n        return None", "    if (n.sum(0) == 0).any():\n        return None"),
    # errors and bounds
    (S, "math.sqrt((len(v) - 1) / len(v) * ", "math.sqrt(1.0 * "), (S, "for a in v) / (len(v) - 1))", "for a in v) / len(v))"), (S, "special.stdtrit(nu, 0.95)", "special.stdtrit(nu, 0.975)"), (S, "0.05 / m", "0.10 / m"),
    (S, "sig2 * sig2 * (n - 1) / (var * var)\n    return", "sig2 * sig2 * n / (var * var)\n    return"), (S, "var = s * s / n\n", "var = s * s\n"), (S, "    if nu is None:\n", "    if nu is None or s == 0:\n"),
    (S, "MIN_SIG, MIN_BG = 100_000, 10_000", "MIN_SIG, MIN_BG = 100_001, 10_000"), (S, "MIN_SIG, MIN_BG = 100_000, 10_000", "MIN_SIG, MIN_BG = 100_000, 10_001"), (S, "for b in reversed(bins)", "for b in bins"),
    (S, "        if good(cur):\n            out.insert(0, cur)\n            cur = []\n    return out", "        if good(cur):\n            out.insert(0, cur)\n        cur = []\n    return out"),
    (S, "else d >= -mp.mpf(10) ** -45", "else d > mp.mpf(10) ** -45"), (S, "else d >= -mp.mpf(10) ** -45", "else d >= -mp.mpf(10) ** -20"), (S, "d > mp.mpf(10) ** -45 if strict", "d >= -mp.mpf(10) ** -45 if strict"), (S, "BAND = 1e-10 ", "BAND = 0 "),
    # verdict: E and levels
    (C, "math.fsum(c) / n for c in zip(*v)", "max(c) for c in zip(*v)"), (C, "min(e[\"mean\"] for e in eM)", "max(e[\"mean\"] for e in eM)"), (C, "min(e[\"lower_bound\"] for e in eM)", "eM[0][\"lower_bound\"]"),
    (C, "200 * sum(A[sp]) >= 153", "200 * sum(A[sp]) > 153"), (C, "l1 = sum(A[\"nat\"]) >=", "l1 = sum(A[\"nat\"]) >"), (C, "networks == 1),", "True),"), (C, "None if outside else level", "level"),
    (C, "\"seeds\" if n >= 3 else", "\"seeds\" if n >= 2 else"), (C, "if len(small) >= 3 else \"too few runs\"", "if len(small) >= 2 else \"too few runs\""),
    (C, "sm = [e_values(x, \"M\", sp) for x in small]", "sm = [e_values(x, r, sp) for x in small]"),
    (C, "lambda e: S.H4 * max(e[\"TN25\"], e[\"GN3\"])", "lambda e: S.H4 * e[\"TN25\"]"), (C, "lambda e: S.H4 * max(e[\"TN25\"], e[\"GN3\"])", "lambda e: S.H4 * e[\"GN3\"]"),
    (C, "        for sp in (\"nat\", \"com\"):\n            e = out[\"E\"].get", "        for sp in (\"nat\",):\n            e = out[\"E\"].get"), (C, "        for sp in (\"nat\", \"com\"):\n            e = out[\"E\"].get", "        for sp in (\"com\",):\n            e = out[\"E\"].get"),
    (C, "    for r in (\"Z1\", \"Z2\"):\n", "    for r in (\"Z1\",):\n"), (C, "    for r in (\"Z1\", \"Z2\"):\n", "    for r in (\"Z2\",):\n"),
    (C, "record is None or reaches(", "record is None or out[\"score\"] > record or reaches("), (C, "/ record.denominator, True)", "/ record.denominator)"),
    # guards
    (C, "(\"L3\", 0.95, g[\"better\"])", "(\"L3\", 0.95, \"TN25\")"), (C, "(\"L2\", 0.90, \"TN25\")", "(\"L2\", 0.90, g[\"better\"])"), (C, "(\"L2\", 0.90, \"TN25\")", "(\"L2\", 0.91, \"TN25\")"), (C, "m = len(ref[\"guards\"]) + 1", "m = len(ref[\"guards\"])"),
    (C, "[Fraction(n * k, sum(c)) for", "[sum(Fraction(k, v) for v in c) / n for"), (C, "[Fraction(n * k, sum(c)) for", "[Fraction(k, min(c)) for"), (C, "max(int(k), 1) for k in x", "max(int(k), 2) for k in x"),
    (C, "        sig = S.jackknife(r)\n", "        sig = math.hypot(S.jackknife(r), S.spread(runs) / math.sqrt(n) if n > 1 else 0)\n"), (C, "        sig = S.jackknife(r)\n", "        sig = 0.0\n"),
    (C, " and exact[0] >= lim - Fraction(1, 20)", ""), (C, "lim - Fraction(1, 20)", "lim - Fraction(1, 10)"), (C, "exact[0] >= lim - Fraction(1, 20)", "exact[0] > lim - Fraction(1, 20)"),
    (C, " and r[0] <= limit + 0.02 + S.BAND", ""), (C, "limit + 0.02 + S.BAND", "limit + 0.02"), (C, "z * sig <= limit + S.BAND", "z * sig <= limit"), (C, "\"calibration\", level, 1.02", "\"calibration\", level, 1.03"),
    # manifest
    (C, "if s in PLACEHOLDERS or", "if"), (C, "s.startswith((\"todo\", \"fill in\")) or", ""), (C, " or re.search(r\"<[a-z][^<>]*>\", s)", ""), (C, "not x.strip(BLANKS)", "not x.strip()"), (C, "if \"A\" <= c <= \"Z\" else c for c in x)", "if \"A\" <= c <= \"Z\" else c.lower() for c in x)"),
    (C, "== \"package example\" and not sample", "== \"package example\" and False"), (C, "lower(st[\"signed_by\"].strip(BLANKS))", "lower(st[\"signed_by\"])"), (C, "== \"package example\" and not sample", "== \"package example\""),
    (C, "        datetime.date.fromisoformat(x)\n", ""), (C, "if not real_date(st[\"date\"]):", "if not real_date(st[\"date\"].strip()):"),
    (C, "if not m[\"training_files\"]:", "if False:"), (C, "text(f, \"11.3\", \"an entry of training_files\")", "f.strip"), (C, "if not m[\"training_residues\"] or", "if"), (C, "and not isinstance(x, bool) and x >= low", "and x >= low"), (C, "if 9 in m[\"training_residues\"]", "if 10 in m[\"training_residues\"]"),
    (C, "not any(m[\"input_fields\"].values())", "False"), (C, "if obj not in wl:", "if False:"), (C, "bad = [f for f in fields if f not in wl[obj]]", "bad = [f for f in fields if isinstance(f, str) and f not in wl[obj]]"), (C, "(?![0-9a-z_])", "(?![0-9])"), (C, "(?![0-9a-z_])", ""), (C, "[0-9a-f]{64}", "[0-9a-fA-F]{64}"),
    (C, "\"output_test\" in s or ", ""), (C, "(^|/)test/", "/test/"), (C, "name.replace(\"\\\\\", \"/\")\n    last", "name\n    last"), (C, "or re.fullmatch(r\"(test_)?\"", "or None and re.fullmatch(r\"(test_)?\""),
    (C, "text(x, \"11.8\", \"an entry of outside_material\")", "pass"), (C, "text(m[\"equal_runs_explained\"], \"11.11\", \"equal_runs_explained\")", "pass"), (C, "parse_constant=no_constant", ""), (C, "\"11.4\", f\"a test file", "\"11.3\", f\"a test file"),
    # submission directory
    (C, "if odd:\n        raise Refused(\"2.2\", f\"{min(odd)} is a link or a special file; links are not followed\")\n    test", "test"), (C, "if files != set(man[\"files\"])", "if set(man[\"files\"]) - files"), (C, "if h != man[\"files\"][f]", "if False"),
    (C, "if not rest or rest not in test", "if rest and rest.endswith(\".h5\") and rest not in test"), (C, "if not rest or rest not in test", "if not rest.startswith(\".\") and not f.startswith(\".\") and rest not in test"), (C, "_[1-9][0-9]*\"", "_[0-9]*\""), (C, "_[1-9][0-9]*\"", "_(0|[1-9][0-9]*)\""),
    (C, "if lo and min(lo) == max(hi)", "if False"), (C, "if not same:", "if True:"), (C, "if \"equal_runs_explained\" not in man:", "if True:"), (C, "\"\".join(d.hexdigest() for d in dig)", "dig[0].hexdigest()"),
    (C, "f[k].dtype != np.dtype(\"<f4\")", "f[k].dtype.kind != \"f\""), (C, "if f[k].shape != (rows,):", "if f[k].shape[0] < rows:"), (C, "(OSError, RuntimeError, KeyError, ValueError, TypeError)", "ZeroDivisionError"), (C, "h5py.h5z.FILTER_FLETCHER32}", "h5py.h5z.FILTER_FLETCHER32, h5py.h5z.FILTER_LZF}"),
    (C, "(kind == \"seed\" or p == \"ttbar\") and", ""),
    (C, "if raw[:3] == b\"\\xef\\xbb\\xbf\":", "raw = raw.removeprefix(b\"\\xef\\xbb\\xbf\")\n        if False:"), (C, "os.path.islink(path) or ", ""), (C, "PROCESS_NAMES + \"_[0-9]+\"", "PROCESS_NAMES + \"_[0-9]*\""),
    (C, "e_values(x, \"M\", sp) for x in small", "e_values(x, \"M\", \"nat\") for x in small"), (C, "[max(int(k), 1) for k in x", "[int(k) + (int(k) == 0) * 1e-9 for k in x"),
    ("whitelist.json", "\"eta_btagJes\", ", ""), ("whitelist.json", "\"dphi\", \"isCharged\"", "\"isCharged\""),
    # regions
    (E, "w[inside] = weights[r]", "w[inside] = 0 * weights[r] + S.WONE + 0 * weights[r]"), (E, "S.score_c(p), m", "S.score_b(p), m"), (E, "M_PCT = (65, 70, 77, 85, 90)", "M_PCT = (65, 70, 77, 86, 90)"),
] + [(C, x, y) for x, y in [(f"\"{w}\", ", "") for w in ("tbd", "tba", "fixme", "xxx", "?", "-", "--", "...", "n/a", "na", "placeholder", "your name")]
     + [("\"text\", \"name\"", "\"name\""), ("\"text\", \"name\"", "\"text\""), ("\"name\", \"date\"", "\"name\""), (", \"yyyy-mm-dd\"}", "}")]]


def one(i):
    name, old, new = MUTATIONS[i]
    with tempfile.TemporaryDirectory() as d:
        for f in os.listdir(ROOT):
            if f.endswith((".py", ".json")) and f != "files.json":
                shutil.copy(os.path.join(ROOT, f), d)
        s = open(os.path.join(d, name)).read()
        if s.count(old) != 1:
            return i, f"text found {s.count(old)} times"
        open(os.path.join(d, name), "w").write(s.replace(old, new))
        r = subprocess.run([sys.executable, os.path.join(ROOT, "conformance", "run.py")], env={**os.environ, "JETSET2_PACKAGE": d}, capture_output=True, text=True)
        return i, None if r.returncode == 1 and "cases passed" in r.stdout and "FAIL" in r.stdout else "not noticed" if r.returncode == 0 else r.stderr[-300:]


if __name__ == "__main__":
    todo = range(len(MUTATIONS))[int(sys.argv[1]) if len(sys.argv) > 1 else 0:int(sys.argv[2]) if len(sys.argv) > 2 else None]
    bad = 0
    with cf.ThreadPoolExecutor(3) as ex:
        for i, why in ex.map(one, todo):
            if why:
                bad += 1
                print("MUTATION", MUTATIONS[i], "->", why)
    print(f"{len(todo) - bad} of {len(todo)} mutations noticed")
    sys.exit(1 if bad else 0)
