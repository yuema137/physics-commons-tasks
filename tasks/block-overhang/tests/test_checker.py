"""Unit tests for verifier/check.py (standard library only).

Run from the task directory: python3 -m unittest discover -s tests -p 'test_*.py' -v
"""
import json
import random
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'verifier'))
import check  # noqa: E402


def run(blocks, forces=None, expect_n=None):
    n = len(blocks)
    return check.evaluate(n, [(Q(x), l) for x, l in blocks],
                          None if forces is None else [(u, l, Q(a), Q(b)) for u, l, a, b in forces],
                          expect_n)


def column_oracle(xs):
    """Classical criterion for a one-on-one column (block k on block k-1, xs[0] on the table).

    Balanced iff for every k >= 1 the centre of mass of blocks k..top lies in the
    contact interval of block k with block k-1, and the centre of mass of all
    blocks lies in the table contact interval. Independent of the LP code.
    """
    n = len(xs)
    for k in range(n):
        com = sum((x + Q(1, 2) for x in xs[k:]), Q(0)) / (n - k)
        if k == 0:
            lo, hi = xs[0], min(xs[0] + 1, Q(0))
            if not xs[0] < 0:
                return False
        else:
            if abs(xs[k] - xs[k - 1]) >= 1:
                return False
            lo, hi = max(xs[k], xs[k - 1]), min(xs[k], xs[k - 1]) + 1
        if not lo <= com <= hi:
            return False
    return True


def diamond(m):
    rows = list(range(1, m + 1)) + list(range(m - 1, 0, -1))
    return [(str(Q(-w, 2) + j), lev) for lev, w in enumerate(rows) for j in range(w)]


class Geometry(unittest.TestCase):
    def test_overlap_rejected(self):
        with self.assertRaisesRegex(check.Invalid, 'overlap'):
            run([('-1', 0), ('-1/2', 0)])

    def test_side_touching_allowed(self):
        r = run([('-2', 0), ('-1', 0)])
        self.assertTrue(r['valid'])
        self.assertEqual(r['table_contacts'], 2)

    def test_corner_is_not_a_contact(self):
        # |x1 - x2| = 1: corner touch only, block 1 rests on nothing
        with self.assertRaisesRegex(check.Invalid, 'rests on nothing'):
            run([('-1', 0), ('0', 1)])

    def test_level0_beyond_edge_floats(self):
        with self.assertRaisesRegex(check.Invalid, 'beyond the table edge'):
            run([('0', 0)])

    def test_single_block(self):
        r = run([('-1/2', 0)])
        self.assertEqual(r['overhang'], '1/2')
        with self.assertRaisesRegex(check.Invalid, 'Unbalanced'):
            run([('-1/3', 0)])

    def test_expect_n(self):
        with self.assertRaisesRegex(check.Invalid, 'requires n=2'):
            run([('-1/2', 0)], expect_n=2)


class Balance(unittest.TestCase):
    def test_paterson_zwick_controls(self):
        # P-Z 2009 Figs. 7, 8: inverted 2-triangle and 4-diamond balanced; 3-triangle, 5-diamond not.
        self.assertTrue(run([('-1/2', 0), ('-1', 1), ('0', 1)])['valid'])
        with self.assertRaisesRegex(check.Invalid, 'Unbalanced'):
            run([('-1/2', 0), ('-1', 1), ('0', 1), ('-3/2', 2), ('-1/2', 2), ('1/2', 2)])
        r = run(diamond(4))
        self.assertEqual(r['overhang'], '2')
        with self.assertRaisesRegex(check.Invalid, 'Unbalanced'):
            run(diamond(5))

    def test_random_columns_against_oracle(self):
        rng = random.Random(12345)
        agree = {True: 0, False: 0}
        for _ in range(300):
            n = rng.randint(1, 6)
            xs = [Q(-rng.randint(1, 40), 40)]
            for _ in range(n - 1):
                xs.append(xs[-1] + Q(rng.randint(-30, 30), 60))
            expected = column_oracle(xs)
            try:
                got = run([(str(x), k) for k, x in enumerate(xs)])['valid']
            except check.Invalid as e:
                self.assertIn('Unbalanced', str(e))
                got = False
            self.assertEqual(got, expected, xs)
            agree[expected] += 1
        self.assertGreater(agree[True], 20)
        self.assertGreater(agree[False], 20)

    def test_harmonic_stack_exact(self):
        n = 10
        blocks = []
        for level in range(n):
            i = n - level
            right = sum((Q(1, 2 * k) for k in range(i, n + 1)), Q(0))
            blocks.append((str(right - 1), level))
        r = run(blocks)
        self.assertEqual(Q(r['overhang']), sum((Q(1, 2 * k) for k in range(1, n + 1)), Q(0)))
        # one more 1/10^9 outward on the top block breaks it
        blocks[-1] = (str(Q(blocks[-1][0]) + Q(1, 10**9)), n - 1)
        with self.assertRaisesRegex(check.Invalid, 'Unbalanced'):
            run(blocks)

    def test_certificate_paths(self):
        b = [('-3/4', 0), ('-1/4', 1)]
        self.assertTrue(run(b, [(0, 'table', '0', '2'), (1, 0, '0', '1')])['valid'])
        with self.assertRaisesRegex(check.Invalid, 'certificate fails'):
            run(b, [(0, 'table', '1', '1'), (1, 0, '0', '1')])
        with self.assertRaisesRegex(check.Invalid, 'does not rest'):
            run(b, [(1, 'table', '0', '1')])
        with self.assertRaisesRegex(check.Invalid, 'twice'):
            run(b, [(1, 0, '0', '1'), (1, 0, '0', '0')])

    def test_simplex_and_certificate_agree_on_reconstructions(self):
        for name in ('pz-n12', 'pz-n20', 'parabolic-d4'):
            doc = json.loads((ROOT / 'reconstruction' / name / 'stack.json').read_text())
            blocks = [(x, l) for x, l in doc['blocks']]
            a = run(blocks, [tuple(f) for f in doc['forces']])
            b = run(blocks)
            self.assertEqual(a['overhang'], b['overhang'])

    def test_resource_exhaustion_is_inconclusive(self):
        old = check.MAX_WORK
        check.MAX_WORK = 100
        try:
            with self.assertRaises(check.ResourceLimit):
                run(diamond(4))
        finally:
            check.MAX_WORK = old


class Data(unittest.TestCase):
    def test_zha_witnesses_match_their_values(self):
        # Converted copies of the Zha-Zhuang-Chang witnesses (N = 4..16); the stated
        # exact overhang is kept in each file's comment.
        import re
        files = sorted((ROOT / 'reconstruction' / 'zha').glob('zha-n*/stack.json'))
        self.assertEqual(len(files), 13)
        for p in files:
            doc = json.loads(p.read_text())
            stated = re.search(r'their exact overhang (\S+)$', doc['comment']).group(1)
            r = run([(x, l) for x, l in doc['blocks']])
            self.assertEqual(Q(r['overhang']), Q(stated))
            self.assertTrue(r['single_root'])

    def test_baseline_table_reverifies(self):
        doc = check.load_baselines()
        for e in doc['baselines']:
            sub = json.loads((ROOT / e['reconstruction']).read_text())
            r = check.evaluate(sub['n'], [(Q(x), l) for x, l in sub['blocks']],
                               [(u, l, Q(a), Q(b)) for u, l, a, b in sub['forces']])
            self.assertEqual(r['overhang'], e['reconstructed_exact'])
            lo, hi = map(Q, e['comparison_interval'])
            self.assertTrue(lo <= Q(r['overhang']) <= hi, e['id'])

    def test_comparison_semantics(self):
        v, best, _, _, _ = check.compare(20, Q('2.320145') + Q(1, 10**12))
        self.assertIs(v, True)
        self.assertEqual(best['id'], 'pz2009-n20')
        self.assertIsNone(check.compare(20, Q('2.32014'))[0])
        self.assertIs(check.compare(20, Q('2.320135'))[0], False)
        self.assertIs(check.compare(25, Q('2.33'))[0], True)      # padded n=20 baseline
        self.assertIs(check.compare(100, Q(4))[0], False)
        internal = {e['id']: e for e in check.load_baselines()['baselines']
                    if e.get('type') == 'internal_pilot'}
        I100 = Q(internal['internal-pilot-n100']['reconstructed_exact'])
        I1000 = Q(internal['internal-pilot-d18']['reconstructed_exact'])
        nd = internal['internal-pilot-d18']['n']
        self.assertIs(check.compare(1000, Q(11, 2) + Q(1, 10**30))[0], False)
        self.assertIs(check.compare(nd - 1, Q(6))[0], True)     # the n=1000 pilot entry needs nd blocks
        self.assertIs(check.compare(nd, Q(6))[0], False)
        T100 = I100 * Q(101, 100)
        self.assertEqual(Q(internal['internal-pilot-n100']['success_threshold']), T100)
        T1000 = Q(48, 5)
        self.assertEqual(Q(internal['internal-pilot-d18']['success_threshold']), T1000)
        for n, I, T in ((100, I100, T100), (1000, I1000, T1000)):
            self.assertIs(check.compare(n, I)[0], False)                     # the pilot itself
            self.assertIs(check.compare(n, I + Q(1, 10**6))[0], False)       # a trivial gain
            self.assertIs(check.compare(n, T - Q(1, 10**12))[0], False)      # just below the threshold
            self.assertIs(check.compare(n, T)[0], True)                      # threshold exactly (inclusive)
        v, best, pub, intl, _ = check.compare(100, I100 + Q(1, 10**6))
        self.assertEqual(intl['margin_over_value'], '1/1000000')
        self.assertEqual(Q(intl['success_threshold']), I100 * Q(101, 100))
        self.assertEqual(intl['label'], 'Internal (not a published record)')
        self.assertEqual((best['id'], pub['id'], intl['id']),
                         ('internal-pilot-n100', 'pz2009-vase95', 'internal-pilot-n100'))
        self.assertIsNone(check.compare(1001, Q(100))[0])


class Cli(unittest.TestCase):
    def cli(self, text, *args):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'stack.json'
            p.write_text(text)
            proc = subprocess.run([sys.executable, str(ROOT / 'verifier/check.py'), d, *args],
                                  capture_output=True, text=True)
            return proc.returncode, json.loads(proc.stdout)

    def test_exit_codes(self):
        rc, out = self.cli('{"schema":1,"n":1,"blocks":[["-1/2",0]]}')
        self.assertEqual((rc, out['status']), (0, 'valid'))
        rc, out = self.cli('{"schema":1,"n":1,"blocks":[["-1/2",0]],"extra":1}')
        self.assertEqual((rc, out['status']), (1, 'invalid'))
        rc, out = self.cli('{"schema":1,"n":1,"blocks":[[-0.5,0]]}')
        self.assertEqual(rc, 1)
        rc, out = self.cli('{"schema":1,"n":1,"n":1,"blocks":[["-1/2",0]]}')
        self.assertIn('Duplicate', out['error'])
        rc, out = self.cli('{"schema":1,"n":1,"blocks":[["1e5",0]]}')
        self.assertEqual(rc, 1)
        big = '1' * 2001
        rc, out = self.cli('{"schema":1,"n":1,"blocks":[["-%s",0]]}' % big)
        self.assertEqual((rc, out['status']), (2, 'inconclusive'))


if __name__ == '__main__':
    unittest.main()
