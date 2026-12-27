"""Tests of check.py and split_check.py on synthetic data.  Usage: python tests/test_check.py   (about a minute, no downloads)"""
import contextlib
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
                                                          ("level", "rerun_level", 5, 0, "the level is L4 candidate with the submitted files and None with the rerun files"),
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
