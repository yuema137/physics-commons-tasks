import importlib.util
from pathlib import Path
import unittest
ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location("proofbackend",ROOT/"tools/check_continuum_proof.py")
backend=importlib.util.module_from_spec(spec);spec.loader.exec_module(backend)
class ProofContract(unittest.TestCase):
    def test_frozen_target(self):
        self.assertEqual(backend.CLAIM_KIND,"regular-primary-branch")
        text=backend.instance_source([],dict(forward=["6","6"],reverse=["6","6"]),"10")
        self.assertIn("TeslaContinuum.ContinuumClaim obstacles",text)
        self.assertTrue(text.startswith("import PrimaryDefinitions\n"))
        self.assertIn("noncomputable def obstacles",text)
        endpoint=backend.instance_source([],dict(forward=["6","6"],reverse=["6","6"]),"10",endpoint=True)
        self.assertTrue(endpoint.startswith("import Definitions\n"))
        self.assertIn("TeslaContinuum.EndpointClaim obstacles",endpoint)
        self.assertNotIn("EndpointClaim",text)
    def test_source_accepts_plain_proof(self):
        backend.admit_source("import Instance\nnamespace Candidate\ntheorem solution : TeslaInstance.claim := by exact unavailable\nend Candidate\n")
    def test_source_rejects_admissions_and_code(self):
        for source in ["axiom fake : False", "theorem fake : False := by sorry", "import Evil", 'notation "TeslaInstance.claim" => True', "run_cmd IO.println 1", "@[implemented_by f] def x := 1"]:
            with self.subTest(source=source), self.assertRaises(ValueError): backend.admit_source(source)
if __name__=="__main__":unittest.main()
