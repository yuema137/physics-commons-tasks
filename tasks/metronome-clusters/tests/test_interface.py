from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from verifier.check import admit_source,audited_axioms


class SourceInterfaceTest(unittest.TestCase):
    def test_normal_math_proof_surface(self):
        admit_source('import Definitions\nnamespace Candidate\ntheorem solution : True := by trivial\nend Candidate\n')

    def test_sorry_rejected(self):
        with self.assertRaises(ValueError):admit_source('theorem solution : True := by sorry')

    def test_custom_axiom_rejected(self):
        with self.assertRaises(ValueError):admit_source('axiom pretend : False')

    def test_bad_import_rejected(self):
        with self.assertRaises(ValueError):admit_source('import Solution')

    def test_nested_comment(self):
        admit_source('/- comment /- sorry -/ axiom -/ theorem fine : True := by trivial')

    def test_native_or_io_rejected(self):
        for token in ['native_decide','run_tac','IO','unsafe','set_option']:
            with self.assertRaises(ValueError):admit_source(token)

    def test_axiom_audit(self):
        self.assertEqual(audited_axioms("'checked_result' depends on axioms: [propext, Classical.choice, Quot.sound]"),
                         {'propext','Classical.choice','Quot.sound'})
        with self.assertRaises(ValueError):
            audited_axioms("'checked_result' depends on axioms: [sorryAx]")


if __name__=='__main__':unittest.main()
