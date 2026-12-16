"""Re-verification of the downloaded published bodies (arXiv:2609.07827).

These inputs are not shipped. Run `python3 -I tools/fetch_published.py --all`
first; otherwise the tests are skipped with a message.
"""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DERIVED = ROOT / 'cache' / 'derived'

CASES = {
    'reshetov14_dyadic': {'F': 14, 'E': 36, 'V': 24, 'S': 1, 'H': 1, 'U': 2,
                          'stable_faces': ['10']},
    'polytope_F56946': {'F': 56946, 'E': 170832, 'V': 113888, 'S': 1, 'H': 0, 'U': 1,
                        'stable_faces': ['0'], 'unstable_vertices': ['planes 12582,12762,15328']},
    'polytope_F272971': {'F': 272971, 'E': 818907, 'V': 545938, 'S': 1, 'H': 0, 'U': 1,
                         'stable_faces': ['0'], 'unstable_vertices': ['planes 42109,43029,272966']},
}


def run(name):
    p = subprocess.run([sys.executable, '-I', str(ROOT / 'verifier' / 'check.py'),
                        str(DERIVED / name)], capture_output=True, text=True)
    return p.returncode, json.loads(p.stdout.strip().splitlines()[-1])


class PublishedBodies(unittest.TestCase):
    def _check(self, name):
        if not (DERIVED / name / 'polyhedron.json').exists():
            self.skipTest('cache/derived/%s missing: run `python3 -I tools/fetch_published.py'
                          ' --all` to download and verify the published data' % name)
        code, res = run(name)
        self.assertEqual(code, 0, res.get('reason'))
        for k, v in CASES[name].items():
            self.assertEqual(res[k], v, k)
        return res

    def test_reshetov14_dyadic(self):
        self._check('reshetov14_dyadic')

    def test_F56946_does_not_beat_112(self):
        res = self._check('polytope_F56946')
        p = res['primary_target']
        self.assertEqual((p['record'], p['eligible'], p['value'],
                          p['verified_public_baseline'],
                          p['strictly_beats_verified_public_baseline']),
                         ('mono_monostatic_faces', True, 56946, 112, False))
        self.assertNotIn('strictly_beats_verified_public_baseline',
                         res['report_only']['mono_unstable_vertices'])

    def test_F272971(self):
        res = self._check('polytope_F272971')
        self.assertFalse(res['primary_target']['strictly_beats_verified_public_baseline'])


if __name__ == '__main__':
    unittest.main()
