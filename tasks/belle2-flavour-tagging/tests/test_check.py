"""Tests of check.py and split_check.py on synthetic data.  Usage: python tests/test_check.py   (about a minute, no downloads)"""
import contextlib
import hashlib
import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import pyarrow as pa
import pyarrow.parquet as pq

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "conformance")]
import check  # noqa: E402
import run as conformance  # noqa: E402

class CommandLine(unittest.TestCase):
    """The program itself, on the small folders of conformance/. The rules are tested by the conformance files."""

    def call(self, name, *extra):
        base = os.path.join(ROOT, "conformance", "folders")
        cmd = [sys.executable, "-I", os.path.join(ROOT, "check.py"), os.path.join(base, name), "--truth", os.path.join(base, "truth.parquet"), *extra]
        p = subprocess.run(cmd, capture_output=True, text=True)
        self.assertEqual(p.stderr, "")
        return p.returncode, json.loads(p.stdout.strip().split("\n")[-1])

    def test_accepted(self):
        with tempfile.TemporaryDirectory() as d:
            rep = os.path.join(d, "report.json")
            code, out = self.call("good", "--report", rep)
            with open(rep) as f:
                self.assertEqual(json.load(f)["status"], "scored")
        self.assertEqual(code, 0)
        self.assertTrue(out["valid"])
        self.assertIsNone(out["score"])
        self.assertIn("pipeline test, no score", out["message"])

    def test_refused(self):
        for name, words in (("two_seeds", "at least 3"), ("manifest_utf16", "UTF-16"), ("changed_after_hashing", "SHA-256"), ("no_manifest", "manifest.json"),
                            ("outside_information_none_as_text", "use []"), ("float32_qr", "qr (float)"), ("two_seeds", "reference_seed1.parquet")):
            code, out = self.call(name)
            self.assertEqual((code, out["valid"], out["score"], out["milestone"]), (3, False, None, None))
            self.assertIn(words, out["message"])

    def test_warning(self):
        self.assertIn("WARNING", self.call("warning_sign_swapped")[1]["message"])

    def test_rerun(self):
        base = os.path.join(ROOT, "conformance", "folders")
        with tempfile.TemporaryDirectory() as d:
            rep = os.path.join(d, "report.json")
            for sub, again, code, verification, words in (("good", "rerun_good", 0, 1, "rerun agrees; pipeline test"), ("good", "rerun_reference_differs", 5, 0, "reference_seed2.parquet: RMS"),
                                                          ("level", "rerun_level", 5, 0, "the level is L4 candidate with the submitted files and L1 with the rerun files"),
                                                          ("good", "rerun_one_file_more", 3, 0, "predictions_seed4.parquet"), ("good", "changed_after_hashing", 3, 0, "SHA-256")):
                got, out = self.call(sub, "--rerun", os.path.join(base, again), "--report", rep)
                self.assertEqual((got, out["valid"], out["verification"]), (code, True, verification))
                self.assertIn(words, out["message"])
                with open(rep) as f:
                    self.assertIn("rerun.status", json.load(f))
            self.assertEqual(self.call("two_seeds", "--rerun", os.path.join(base, "good"))[0], 3)

    def test_rerun_score(self):
        """With the official file the lower of the two scores is given."""
        base = os.path.join(ROOT, "conformance", "folders")
        old = check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256, check.compare_rerun, sys.argv
        truth = os.path.join(base, "truth.parquet")
        check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256 = 40, check.truth_digest(*check.load_truth(truth))
        try:
            own = check.score_folder(os.path.join(base, "good"), truth)[0]["score"]
            for change in (-1e-4, 1e-4):
                check.compare_rerun = lambda *a: {"rerun.status": "agrees", "rerun.message": "", "rerun.score": own + change}
                sys.argv = ["check.py", os.path.join(base, "good"), "--truth", truth, "--rerun", "x"]
                text = io.StringIO()
                with contextlib.redirect_stdout(text):
                    self.assertEqual(check.main(), 0)
                self.assertEqual(json.loads(text.getvalue().strip().split("\n")[-1])["score"], own + min(change, 0))
        finally:
            check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256, check.compare_rerun, sys.argv = old

    def test_single_networks(self):
        """The seed of a single network comes from its file name; the message names the seed that lacks files, or the two files that are too similar."""
        base = os.path.join(ROOT, "conformance", "folders")
        with tempfile.TemporaryDirectory() as d:
            standard, other = os.path.join(d, "standard"), os.path.join(d, "other")
            os.mkdir(standard)
            os.mkdir(other)
            t = pq.read_table(os.path.join(base, "good", "reference_seed1.parquet"))
            for k in (1, 2, 3):
                # the first standard has files closer to each other than the single networks, the second has not
                pq.write_table(pa.table({"row": t["row"], "qr": t["qr"].to_numpy() * (1 - .01 * k)}), os.path.join(standard, f"predictions_seed{k}.parquet"))
                shutil.copy(os.path.join(base, "good", f"reference_seed{k}.parquet"), os.path.join(other, f"predictions_seed{k}.parquet"))
            truth = os.path.join(base, "truth.parquet")
            sub = shutil.copytree(os.path.join(base, "good_with_single_networks"), os.path.join(d, "x"))
            self.assertIn("refcheck.pass", check.score_folder(sub, truth, standard)[1])
            self.assertEqual(check.score_folder(sub, truth, standard)[1]["R2.average_difference"] < 1e-15, True)
            rep = check.score_folder(sub, truth, other)[1]
            self.assertNotIn("refcheck.pass", rep)
            nets = [pq.read_table(os.path.join(sub, f"single_seed{k}_net{m}.parquet"))["qr"].to_numpy() for k in (1, 2, 3) for m in (1, 2)]
            size, j, k = min((float(np.sqrt(np.mean((nets[j] - nets[k]) ** 2))), j, k) for k in range(6) for j in range(k))
            self.assertAlmostEqual(rep["singles.rms_min"], size, 14)
            self.assertIn(f"two single networks are too similar: U{j + 1} (seed {j // 2 + 1}) and U{k + 1} (seed {k // 2 + 1})", " ".join(rep["notes"]))

            def rewrite(name, change):
                path = os.path.join(sub, name + ".parquet")
                t = pq.read_table(path)
                row, qr = change(t["row"].to_numpy(), t["qr"].to_numpy().copy())
                pq.write_table(pa.table({"row": row, "qr": qr}), path)
                self.assertEqual(check.write_hashes(sub), 0)
                return check.score_folder(sub, truth, standard)[1]
            # events are matched by their row number, not by their place in the file
            self.assertIn("refcheck.pass", rewrite("single_seed2_net1", lambda row, qr: (row[::-1], qr[::-1])))
            rep = rewrite("reference_seed2", lambda row, qr: (row, np.where(row == 7, qr / 2, qr)))
            self.assertNotIn("refcheck.pass", rep)
            self.assertIn("reference seed 2 is not the average of its single networks: the largest difference in qr is", " ".join(rep["notes"]))
            for old, new, words in (("single_seed2_net1", None, "reference seed 2 has 1 single-network files, 2 are needed"),
                                    ("single_seed2_net2", "single_seed3_net7", "reference seed 3 has 3 single-network files, 2 are needed")):
                old = os.path.join(sub, old + ".parquet")
                os.rename(old, os.path.join(sub, new + ".parquet")) if new else os.remove(old)
                self.assertEqual(check.write_hashes(sub), 0)
                rep = check.score_folder(sub, truth, standard)[1]
                self.assertNotIn("refcheck.pass", rep)
                self.assertIn(words, " ".join(rep["notes"]))

    def test_folder_instead_of_file(self):
        with tempfile.TemporaryDirectory() as d:
            sub = shutil.copytree(os.path.join(ROOT, "conformance", "folders", "good"), os.path.join(d, "x"))
            os.remove(os.path.join(sub, "predictions_seed1.parquet"))
            os.mkdir(os.path.join(sub, "predictions_seed1.parquet"))
            code, out = self.call(sub)
        self.assertEqual(code, 3)
        self.assertIn("is a folder", out["message"])

    def test_no_folder(self):
        self.assertEqual(self.call("does_not_exist")[0], 3)

    def test_write_hashes(self):
        with tempfile.TemporaryDirectory() as d:
            sub = shutil.copytree(os.path.join(ROOT, "conformance", "folders", "changed_after_hashing"), os.path.join(d, "x"))
            self.assertEqual(self.call(sub)[0], 3)
            self.assertEqual(subprocess.run([sys.executable, "-I", os.path.join(ROOT, "check.py"), sub, "--write-hashes"], capture_output=True).returncode, 0)
            self.assertEqual(self.call(sub)[0], 0)


class Values(unittest.TestCase):
    def test_vector_of_section_7_2(self):
        truth, groups, _ = conformance.read_case(os.path.join(ROOT, "conformance", "cases", "task_vector"))
        run = check.Run(groups[0][0], *truth)
        self.assertAlmostEqual(run.value("eps"), 11 / 14, delta=1e-15)
        self.assertAlmostEqual(check.eps_public(groups[0][0], truth[0])[0], 9 / 14, delta=1e-15)


class Conformance(unittest.TestCase):
    def test_all(self):
        self.assertFalse(conformance.main())


class ThresholdOfL2(unittest.TestCase):
    """Three cases around mean eps = 0.97 of the standard, by hand. Every tag is right, so D = 1 in every bin and eps = (tagged events)/(all events).
    The standard has 1000 of 2000 events tagged: eps = 0.5, threshold 0.97 * 0.5 = 0.485 = 970/2000."""
    CASES = {"L2_exactly_at_the_threshold": ([970, 970, 970], 0.485, 0.0, "L2"),
             "L2_just_below_the_threshold": ([970, 970, 969], 2909 / 6000, -1 / 6000, "L1"),
             "L2_just_above_the_threshold": ([970, 970, 971], 2911 / 6000, 1 / 6000, "L2")}

    def test_by_hand(self):
        for name, (tagged, score, margin, level) in self.CASES.items():
            folder = os.path.join(ROOT, "conformance", "cases", name)
            with open(os.path.join(folder, "events.csv")) as f:
                head, *rows = [line.strip().split(",") for line in f]
            self.assertEqual(len(rows), 2000)
            for column, n in zip(("S1", "S2", "S3", "T1", "T2", "T3"), tagged + [1000] * 3):
                j = head.index(column)
                right = [(float.fromhex(r[j]) > 0) == (r[head.index("y")] == "1") for r in rows if float.fromhex(r[j]) != 0]
                self.assertEqual((len(right), all(right)), (n, True))
            with open(os.path.join(folder, "expected.json")) as f:
                expected = {k: v["dec"] if isinstance(v, dict) else v for k, v in json.load(f).items()}
            truth, groups, man = conformance.read_case(folder)
            for rep in (expected, conformance.evaluate(truth, groups, man)):
                for key, value in (("score", score), ("L2.threshold", 0.485), ("L2.margin", margin), ("L2.d", score - 0.5)):
                    self.assertAlmostEqual(float(rep[key]), value, delta=1e-14)
                self.assertEqual((rep["L2.pass"], rep["match.pass"], rep["milestone"]), (margin >= 0, True, level))

    def test_rerun_at_the_threshold(self):
        """An L2 result exactly at the threshold stays L2 if a rerun lowers eps within the limits of a rerun, and not if it lowers it more."""
        n = 20000
        y = np.arange(n) % 2
        zero = np.zeros(n)
        with tempfile.TemporaryDirectory() as d:
            truth = os.path.join(d, "truth.parquet")
            pq.write_table(pa.table({**{check.TRK.format(v, k): zero for k in range(1, 11) for v in ("electronID", "muonID", "kaonID")},
                                     check.COUNT: (1 + np.arange(n) // 2 % 9) / 6, "qrCombined": y.astype(np.int32)}), truth)

            def file(folder, k, size, lost=0):
                r = np.where(np.arange(n) < size, .95 + 1e-6 * k, 0.)
                r[:10] = .001
                r[:lost] = 0
                pq.write_table(pa.table({"row": np.arange(n), "qr": r * (2 * y - 1)}), os.path.join(d, folder, f"predictions_seed{k}.parquet"))
            for folder, size, lost in (("standard", 10000, 0), ("claim", 9700, 0), ("near", 9700, 3), ("far", 9700, 6)):
                os.mkdir(os.path.join(d, folder))
                for k in (1, 2, 3):
                    file(folder, k, size, lost)
                for name in ("manifest.json", "statement.txt"):
                    shutil.copy(os.path.join(ROOT, "conformance", "folders", "good", name), os.path.join(d, folder))
                self.assertEqual(check.write_hashes(os.path.join(d, folder)), 0)
            standard = os.path.join(d, "standard")
            self.assertEqual(check.score_folder(os.path.join(d, "claim"), truth, standard)[1]["milestone"], "L2")
            for again, status in (("near", "agrees"), ("far", "differs")):
                rep = check.compare_rerun(os.path.join(d, "claim"), os.path.join(d, again), truth, standard)
                self.assertEqual((rep["rerun.status"], rep["rerun.milestone"]), (status, "L1"))


class PublishedStandard(unittest.TestCase):
    """With the official test file a level above L1 needs the published standard reference, recognised by the SHA-256 of its files."""

    def test_hashes_in_the_program(self):
        folder = os.path.join(ROOT, "reference", "standard")
        files = [os.path.join(folder, f"predictions_seed{k}.parquet") for k in (1, 2, 3)]
        self.assertEqual({check.sha256(x) for x in files}, check.STANDARD_SHA256)
        with open(os.path.join(folder, "manifest.json")) as f:
            self.assertEqual(set(json.load(f)["sha256"].values()), check.STANDARD_SHA256)

    def test_other_standard(self):
        base = os.path.join(ROOT, "conformance", "folders")
        truth = os.path.join(base, "truth.parquet")
        old = check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256, check.STANDARD_SHA256
        with tempfile.TemporaryDirectory() as d:
            for folder, factor in (("published", 1.), ("other", .999), ("one_file_changed", 1.), ("one_file_more", 1.)):
                os.mkdir(os.path.join(d, folder))
                for k in (1, 2, 3):
                    t = pq.read_table(os.path.join(base, "level", f"reference_seed{k}.parquet"))
                    f = .999 if folder == "one_file_changed" and k == 2 else factor
                    pq.write_table(pa.table({"row": t["row"], "qr": t["qr"].to_numpy() * f}), os.path.join(d, folder, f"predictions_seed{k}.parquet"))
            shutil.copy(os.path.join(d, "published", "predictions_seed1.parquet"), os.path.join(d, "one_file_more", "predictions_seed4.parquet"))
            level = lambda folder: check.score_folder(os.path.join(base, "level"), truth, folder and os.path.join(d, folder))  # noqa: E731
            free = {x: level(x)[1]["milestone"] for x in ("published", "other", None)}   # another test file: every standard is accepted
            self.assertEqual(set(free.values()), {"L4 candidate"})
            try:
                check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256 = 40, check.truth_digest(*check.load_truth(truth))
                check.STANDARD_SHA256 = {check.sha256(os.path.join(d, "published", f"predictions_seed{k}.parquet")) for k in (1, 2, 3)}
                for folder, want, published, words in (("published", "L4 candidate", True, ""), ("other", "L1", False, "are not the published standard reference"),
                                                       ("one_file_changed", "L1", False, "are not the published"), ("one_file_more", "L1", False, "are not the published"),
                                                       (None, "L1", None, "was not given")):
                    out, rep = level(folder)
                    self.assertEqual((out["milestone"], rep["milestone"], rep["published_standard"]), (want, want, published), folder)
                    self.assertIn(words, out["message"])
                    self.assertEqual("no level above L1" in out["message"], want == "L1")
            finally:
                check.OFFICIAL_ROWS, check.OFFICIAL_TRUTH_SHA256, check.STANDARD_SHA256 = old


class Messages(unittest.TestCase):
    """The message says why a level is not reached."""

    def notes(self, name):
        truth, groups, man = conformance.read_case(os.path.join(ROOT, "conformance", "cases", name))
        return "; ".join(conformance.evaluate(truth, groups, man)["notes"])

    def test_reasons(self):
        self.assertIn("L2 not reached: the mean eps 0.484833 is below the threshold 0.485000", self.notes("L2_just_below_the_threshold"))
        self.assertIn("L2 not reached: outside its limits: C;", self.notes("match_C_just_outside") + ";")
        self.assertNotIn("not reached", self.notes("L2_exactly_at_the_threshold"))
        self.assertIn("L1 not reached: the mean eps", self.notes("other_standard_without_L1"))


class ToleranceAfterTheExchange(unittest.TestCase):
    """task.md section 12 gives the 1% tolerance of L3 and L4 in the entries of the report. The numbers must fit the thresholds of check.py and the meaning of these entries."""

    def test_numbers(self):
        with open(os.path.join(ROOT, "task.md"), encoding="utf-8") as f:
            text = f.read()
        truth, groups, man = conformance.read_case(os.path.join(ROOT, "conformance", "cases", "L4_just_below"))
        rep = conformance.evaluate(truth, groups, man)
        mean = [np.mean([check.Run(q, *truth).value("eps") for q in groups[k]]) for k in (0, 1)]
        for name, g in check.LEVELS:
            key = name.split()[0]
            self.assertIn(f"`{key}.d` − `{key}.t`·`{key}.sigma` ≥ −{.01 * (1 + g):.3f}·`m`", text)
            self.assertAlmostEqual(rep[key + ".d"], mean[0] - (1 + g) * mean[1], delta=1e-14)
        self.assertAlmostEqual(rep["m"], mean[1], delta=1e-14)


class NewSeed(unittest.TestCase):
    """The worked example of task.md section 12 for the new seed number and the places it takes, calculated again from the rule in the text."""

    def test_example(self):
        with open(os.path.join(ROOT, "task.md"), encoding="utf-8") as f:
            text = f.read()
        v, h = "example-pulse", hashlib.sha256(b"example-manifest").hexdigest()
        self.assertIn(f"v = `{v}` and h = `{h}`", text)
        for i in (1, 2):
            number = int(hashlib.sha256(f"{v}:{h}:new:{i}".encode()).hexdigest(), 16) % (2 ** 31 - 1) + 1
            self.assertIn(f"{number:,}", text)
        places = {}
        for group in ("submission", "reference"):
            left = [1, 2, 3]
            places[group] = [left.pop(int(hashlib.sha256(f"{v}:{h}:{group}:{i}".encode()).hexdigest(), 16) % len(left)) for i in (1, 2)]
        self.assertIn("take the places of the submission seeds {} and {}. The reference seeds to retrain are {} and {}.".format(*places["submission"], *places["reference"]), text)


class ReferenceNumbers(unittest.TestCase):
    """The score of the standard reference is kept in reference/standard/report.json. Every document that quotes it must agree with this file."""

    def test_documents(self):
        with open(os.path.join(ROOT, "reference", "standard", "report.json"), encoding="utf-8") as f:
            rep = json.load(f)
        seeds = [f"{rep[f'S{k}.eps']:.5f}" for k in (1, 2, 3)]
        mean = rep["score"]
        self.assertGreater(check.MATCH * mean, check.L1_VALUE)   # so that L2 is above L1
        for name in ("task.md", "README.md", "issue.md", "issue-body.md", os.path.join("reference", "standard", "README.md")):
            path = os.path.join(ROOT, name)
            if not os.path.exists(path):   # the texts of the issue are not in every copy of the package
                continue
            with open(path, encoding="utf-8") as f:
                text = f.read()
            for x in seeds:
                self.assertIn(x, text, name)
            self.assertIn(f"{mean:.4f}", text, name)
            if name in ("task.md", "issue.md", "issue-body.md"):
                self.assertIn(f"{check.MATCH * mean:.4f}", text, name)   # the present threshold of L2


class Bootstrap(unittest.TestCase):
    """The closed-form paired error of eps equals the bootstrap error. An event resample is a multinomial draw of the joint cells."""

    def test_eps(self):
        truth, groups, _ = conformance.read_case(os.path.join(ROOT, "conformance", "cases", "L3_just_above"))
        a, b = check.Run(groups[0][0], *truth), check.Run(groups[1][0], *truth)
        for g in (0.0, 0.1):
            z = a.influence("eps") - (1 + g) * b.influence("eps")
            cells, n = np.unique(np.stack([a.bin, a.s, b.bin, b.s]), axis=1, return_counts=True)
            w = np.random.default_rng(1).multinomial(a.N, n / a.N, size=20000)

            def eps(bins, s):
                out = 0
                for i in range(7):
                    m = bins == i
                    k, t = w[:, m].sum(1), w[:, m] @ s[m]
                    out = out + t * abs(t) / (np.maximum(k, 1) * a.N)
                return out
            boot = (eps(cells[0], cells[1]) - (1 + g) * eps(cells[2], cells[3])).std()
            self.assertAlmostEqual(check.stat_error(z) / boot, 1, delta=0.08)


class Split(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.dir)
        g = np.random.default_rng(3)
        self.x = {k: np.round(g.normal(size=(n, 395)), 3) for k, n in (("training", 500), ("validation", 200), ("test", 200))}

    def run_split(self, *extra, counts=(500, 200, 200)):
        for k, x in self.x.items():
            t = {f"c{i}": x[:, i] for i in range(395)}
            t["qrCombined"] = np.arange(len(x), dtype=np.int32) % 2
            t["__index_level_0__"] = np.arange(len(x))
            pq.write_table(pa.table(t), os.path.join(self.dir, f"TFlaT_{k}_samples.parquet"), row_group_size=150)
        p = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "split_check.py"), self.dir, "--counts", *map(str, counts), *extra],
                           capture_output=True, text=True)
        self.assertEqual(p.stderr, "")
        return p.returncode, p.stdout

    def test_clean(self):
        self.assertEqual(self.run_split()[0], 0)
        self.assertEqual(self.run_split("--skip-training")[0], 2)

    def test_count(self):
        self.assertEqual(self.run_split(counts=(501, 200, 200))[0], 1)

    def test_planted_row(self):
        self.x["training"][123, :390] = self.x["test"][77, :390]
        self.x["training"][123, 5] = self.x["test"][77, 5] = 0.0
        self.x["training"][123, 5] = -0.0
        code, text = self.run_split()
        self.assertEqual(code, 1)
        self.assertIn("test and training: 1 events in common", text)

    def test_missing_file(self):
        self.run_split()
        os.remove(os.path.join(self.dir, "TFlaT_training_samples.parquet"))
        p = subprocess.run([sys.executable, "-I", os.path.join(ROOT, "split_check.py"), self.dir], capture_output=True, text=True)
        self.assertEqual((p.returncode, p.stderr), (1, ""))
        self.assertIn("TFlaT_training_samples.parquet", p.stdout)

    def test_repeat_within(self):
        self.x["test"][3] = self.x["test"][9]
        code, text = self.run_split()
        self.assertEqual(code, 1)
        self.assertIn("test: 1 repeated events", text)


if __name__ == "__main__":
    unittest.main()
