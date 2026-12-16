"""Unit and regression tests for the exact ellipsoid-packing checker.

Run from the task directory:  python3 -m unittest discover -s tests -p 'test_*.py' -v
"""
import json
import random
import sys
import tempfile
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import verifier.check as chk  # noqa: E402
from verifier.check import (Overlap, Invalid, ResourceLimit, Ellipsoid, Budget, evaluate,  # noqa: E402
                            read_submission, shape_matrices, pair_status, sturm_count, load_instances)
from baselines.sm2 import sm2_density_bounds, sm2_tau_bounds, sm2_packing  # noqa: E402

INST = load_instances()


def ex(name):
    return read_submission(ROOT / 'examples' / name)


# ---------------------------------------------------------------- independent oracle
# Wang, Wang & Kim (2001): with 4x4 homogeneous matrices A, B (interior X^T A X < 0),
# the ellipsoids are separated iff the characteristic quartic has two distinct
# positive roots and touch externally iff it has a positive double root. With
# this interior sign convention the quartic is det(lambda A + B) (for two unit
# spheres at distance d it is (lambda+1)^2 (lambda^2 - (d^2-2) lambda + 1), which
# has positive roots exactly when d >= 2). Hence "interiors disjoint" iff it has
# a positive root. This formula is independent of the Perram-Wertheim polynomial
# used by the checker.

def homog(A, c):
    Ac = [sum(A[i][j] * c[j] for j in range(3)) for i in range(3)]
    M = [[A[i][j] for j in range(3)] + [-Ac[i]] for i in range(3)]
    M.append([-Ac[0], -Ac[1], -Ac[2], sum(c[i] * Ac[i] for i in range(3)) - 1])
    return M


def pmul(p, q):
    out = [Q(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def padd(p, q, s=1):
    n = max(len(p), len(q))
    return [(p[i] if i < len(p) else 0) + s * (q[i] if i < len(q) else 0) for i in range(n)]


def pdet(M):
    n = len(M)
    if n == 1:
        return M[0][0]
    total = [Q(0)]
    for j in range(n):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        term = pmul(M[0][j], pdet(minor))
        total = padd(total, term, 1 if j % 2 == 0 else -1)
    return total


def wwk_disjoint(A1, c1, A2, c2):
    H1, H2 = homog(A1, c1), homog(A2, c2)
    M = [[[H2[i][j], H1[i][j]] for j in range(4)] for i in range(4)]
    f = pdet(M)
    while len(f) > 1 and f[-1] == 0:
        f.pop()
    bound = 1 + max(abs(x / f[-1]) for x in f[:-1])
    assert f[0] != 0
    return sturm_count(f, Q(0), bound + 1) > 0


def random_quaternion(rng):
    return [Q(rng.randint(-9, 9)) for _ in range(4)]


class PairPredicateTests(unittest.TestCase):
    def check_pair(self, sq, q1, q2, d):
        S1, A1 = shape_matrices(q1, sq)
        S2, A2 = shape_matrices(q2, sq)
        e1 = Ellipsoid([Q(0)] * 3, None, S1, A1)
        e2 = Ellipsoid(d, None, S2, A2)
        consts = {'four_amax2': 4 * max(sq), 'four_cmin2': 4 * min(sq)}
        try:
            st = pair_status(e1, e2, d, consts, Budget())
            ours = True
        except Overlap as exc:
            st = 'overlap'
            ours = False
            w = exc.detail.get('witness_point_relative_to_first_centre')
            if w:   # any reported witness must really lie in both interiors
                x = [Q(t) for t in w]
                self.assertLess(chk.quad(A1, x), 1)
                self.assertLess(chk.quad(A2, [x[k] - d[k] for k in range(3)]), 1)
        return st, ours, wwk_disjoint(A1, [Q(0)] * 3, A2, d)

    def test_random_pairs_agree_with_wang_wang_kim(self):
        rng = random.Random(20261215)
        counts = {}
        for sq in ([Q(93, 64), Q(1), Q(64, 93)], [Q(9, 4), Q(4, 3), Q(1)], [Q(3), Q(1), Q(1)]):
            for _ in range(70):
                q1, q2 = random_quaternion(rng), random_quaternion(rng)
                if not any(q1) or not any(q2):
                    continue
                u = [Q(rng.randint(-50, 50), 50) for _ in range(3)]
                if not any(u):
                    continue
                n2 = sum(x * x for x in u)
                # scale the direction to a random distance between 2*cmin and 2*amax
                t = Q(rng.randint(0, 1000), 1000)
                dist2 = 4 * min(sq) + t * 4 * (max(sq) - min(sq))
                k = chk.sqrt_bounds(dist2 / n2, 40)[0]
                d = [k * x for x in u]
                st, ours, oracle = self.check_pair(sq, q1, q2, d)
                counts[st] = counts.get(st, 0) + 1
                if st == 'far':
                    continue
                self.assertEqual(ours, oracle, (sq, q1, q2, d, st))
        self.assertGreater(counts.get('overlap', 0), 20)
        self.assertGreater(counts.get('separated', 0), 20)

    def test_exact_touching_is_allowed_and_detected(self):
        sq = [Q(93, 64), Q(1), Q(64, 93)]
        # body b axis (semi-axis 1) along x for both; the two differ by a 90 degree turn about x
        qa = [Q(1), Q(0), Q(0), Q(1)]       # 90 deg about z: body x->y, body y->-x
        qb = [Q(1), Q(1), Q(1), Q(1)]       # 120 deg about (1,1,1): body y->z ... body z->x
        Sa, _ = shape_matrices(qa, sq)
        Sb, _ = shape_matrices(qb, sq)
        self.assertEqual(Sa[0][0], 1)
        # find a second orientation with x-extent 1 and tangent plane x=1: rotate qa by 90 deg about x
        qc = [Q(1), Q(1), Q(0), Q(0)]
        q2 = [qc[0] * qa[0] - qc[1] * qa[1] - qc[2] * qa[2] - qc[3] * qa[3],
              qc[0] * qa[1] + qc[1] * qa[0] + qc[2] * qa[3] - qc[3] * qa[2],
              qc[0] * qa[2] - qc[1] * qa[3] + qc[2] * qa[0] + qc[3] * qa[1],
              qc[0] * qa[3] + qc[1] * qa[2] - qc[2] * qa[1] + qc[3] * qa[0]]
        S2, _ = shape_matrices(q2, sq)
        self.assertEqual(S2[0][0], 1)
        self.assertNotEqual(Sa, S2)
        st, ours, oracle = self.check_pair(sq, qa, q2, [Q(2), Q(0), Q(0)])
        self.assertEqual(st, 'touching')
        self.assertTrue(oracle)
        st, ours, oracle = self.check_pair(sq, qa, q2, [Q(2) - Q(1, 10 ** 12), Q(0), Q(0)])
        self.assertEqual(st, 'overlap')
        self.assertFalse(oracle)
        st, ours, oracle = self.check_pair(sq, qa, q2, [Q(2) + Q(1, 10 ** 12), Q(0), Q(0)])
        self.assertEqual(st, 'separated')
        self.assertTrue(oracle)

    def test_spheres(self):
        sq = [Q(1)] * 3
        one = [Q(1), Q(0), Q(0), Q(0)]
        for d, want in (([Q(2), 0, 0], 'touching'), ([Q(6, 5), Q(8, 5), 0], 'touching'),
                        ([Q(199, 100), 0, 0], 'overlap'), ([Q(201, 100), 0, 0], 'separated')):
            d = [Q(x) for x in d]
            st, _, oracle = self.check_pair(sq, one, one, d)
            if st == 'far':     # centre distance >= 2*a_max: no test needed, never an overlap
                self.assertNotEqual(want, 'overlap')
            else:
                self.assertEqual(st, want)
            self.assertEqual(oracle, want != 'overlap')

    def test_identical_ellipsoids_overlap(self):
        sq = [Q(93, 64), Q(1), Q(64, 93)]
        q = [Q(3), Q(1), Q(-2), Q(5)]
        st, _, oracle = self.check_pair(sq, q, q, [Q(1, 1000), Q(0), Q(0)])
        self.assertEqual(st, 'overlap')
        self.assertFalse(oracle)


class BaselineTests(unittest.TestCase):
    def test_sphere_limit_is_fcc(self):
        lo, hi, _ = sm2_density_bounds(Q(1), Q(1))
        self.assertLess(lo, Q('0.74048048969306104117'))
        self.assertGreater(hi, Q('0.74048048969306104116'))

    def test_published_sm2_values(self):
        lo, hi, _ = sm2_density_bounds(Q(3), Q(1))
        self.assertEqual(round(float(lo), 6), 0.770732)          # Donev et al. 2004
        lo, hi, _ = sm2_density_bounds(Q(93, 64) ** 2, Q(1))
        self.assertEqual(round(float(lo), 5), 0.75085)           # Jin et al. 2017 ("about 0.75085")

    def test_instance_thresholds_reproduce(self):
        for name, inst in INST.items():
            sq = [Q(x) for x in inst['semi_axes_squared']]
            sm2 = inst['baselines'][0]
            self.assertTrue(sm2['name'].startswith('SM2'))
            best = max(sm2_density_bounds(sq[i], sq[k])[0] for i in range(3) for k in range(3)
                       if i != k and sq[i] >= sq[k])
            self.assertTrue(Q(sm2['threshold_interval'][0]) <= best <= Q(sm2['threshold_interval'][1]))

    def test_sm2_is_tight(self):
        """Lowering the inter-layer spacing by 1e-9 must create an exact pair overlap."""
        for name in INST:
            sq = [Q(x) for x in INST[name]['semi_axes_squared']]
            lat, ells = ex('sm2-' + name)[1:]
            lat = [list(v) for v in lat]
            h2 = lat[2][2]
            lat[2][2] = h2 * (1 - Q(1, 10 ** 9))
            ells = [ells[0], ([ells[1][0][0], ells[1][0][1], lat[2][2] / 2], ells[1][1])]
            with self.assertRaises(Overlap) as ctx:
                evaluate(name, lat, ells)
            self.assertIn('ellipsoids', ctx.exception.detail)


class PackingTests(unittest.TestCase):
    def test_examples(self):
        for name in ('sm2-self-dual-93-64', 'sm2-alpha-3-2-beta-0.35', 'sm2-prolate-sqrt3',
                     'sqtr-published-93-64', 'sqtr-compressed-93-64', 'sqtr-continued-3-2'):
            r = evaluate(*ex(name))
            self.assertTrue(r['valid'], name)
            self.assertFalse(r['exceeds_all_verified_baselines_by_significance_margin'], name)
            self.assertFalse(r['strictly_exceeds_all_verified_baselines'], name)
            self.assertEqual(list(r)[:5], ['status', 'valid', 'instance',
                                           'exceeds_all_verified_baselines_by_significance_margin',
                                           'significance_margin'])
        r = evaluate(*ex('sqtr-published-93-64'))
        self.assertTrue(r['baselines'][0]['strictly_exceeds'])      # SQ-TR beats SM2 ...
        self.assertTrue(r['baselines'][0]['exceeds_by_significance_margin'])   # ... by 0.0072
        self.assertFalse(r['baselines'][1]['strictly_exceeds'])
        self.assertEqual(r['density_interval'][0][:7], '0.75806')
        self.assertEqual(r['significance_margin'], '0.000001')
        self.assertEqual(set(INST), {'self-dual-93-64', 'alpha-3-2-beta-0.35', 'prolate-sqrt3'})
        r = evaluate(*ex('sqtr-continued-3-2'))                   # the internal pilot itself
        self.assertEqual([b['kind'] for b in r['baselines']], ['published', 'internal_pilot'])
        self.assertEqual([b['strictly_exceeds'] for b in r['baselines']], [True, False])
        self.assertEqual([b['exceeds_by_significance_margin'] for b in r['baselines']], [True, False])
        self.assertEqual(r['binding_threshold']['kind'], 'internal_pilot')
        self.assertEqual(r['binding_threshold']['label'], 'Internal (not a published record)')
        for name, kind in (('sqtr-published-93-64', 'published'), ('sm2-prolate-sqrt3', 'published')):
            self.assertEqual(evaluate(*ex(name))['binding_threshold']['kind'], kind)
        self.assertTrue(evaluate(*ex('sqtr-published-93-64'))['binding_threshold']['name'].startswith('SQ-TR'))

    def test_exact_self_image_contact_counted(self):
        lat = [[Q(3), Q(0), Q(0)], [Q(0), Q(10), Q(0)], [Q(0), Q(0), Q(10)]]   # (3,0,0)^T A (3,0,0) = 4
        r = evaluate('alpha-3-2-beta-0.35', lat, [([Q(0)] * 3, [Q(1), Q(0), Q(0), Q(0)])])
        self.assertTrue(r['valid'])
        self.assertEqual(r['exact_contacts'], 1)
        lat[0][0] = Q(3) - Q(1, 10 ** 30)
        with self.assertRaises(Overlap):
            evaluate('alpha-3-2-beta-0.35', lat, [([Q(0)] * 3, [Q(1), Q(0), Q(0), Q(0)])])

    def test_trivial_polish_is_strict_but_not_significant(self):
        """Axis-wise compression of the SQ-TR threshold packing (scales from tests/polish_control.py)."""
        control = json.loads((ROOT / 'tests' / 'polish-control.json').read_text())
        name, lat, ells = ex('sqtr-compressed-93-64')
        for step in control['steps']:
            ax, s = 'xyz'.index(step['axis']), Q(step['scale'])
            lat = [[x * (s if t == ax else 1) for t, x in enumerate(v)] for v in lat]
            ells = [([x * (s if t == ax else 1) for t, x in enumerate(c)], q) for c, q in ells]
        r = evaluate(name, lat, ells)
        self.assertTrue(r['strictly_exceeds_all_verified_baselines'])
        self.assertFalse(r['exceeds_all_verified_baselines_by_significance_margin'])
        self.assertTrue(0 < float(r['baselines'][1]['density_margin_interval'][0]) < 1e-10)

    def test_compressed_sqtr_is_jammed(self):
        name, lat, ells = ex('sqtr-compressed-93-64')
        s = 1 - Q(1, 10 ** 9)
        with self.assertRaises(Overlap):
            evaluate(name, [[x * s for x in v] for v in lat], [([x * s for x in c], q) for c, q in ells])

    def test_basis_change_invariance(self):
        name, lat, ells = ex('sqtr-published-93-64')
        a, b, c = lat
        new = [[a[t] + 3 * b[t] - 2 * c[t] for t in range(3)], [b[t] + 5 * c[t] for t in range(3)], c]
        r0, r1 = evaluate(name, lat, ells), evaluate(name, new, ells)
        self.assertEqual(r0['density_interval'], r1['density_interval'])
        self.assertEqual(r0['pair_tests'], r1['pair_tests'])
        # moving a centre by a lattice vector changes nothing
        moved = list(ells)
        c0, q0 = moved[5]
        moved[5] = ([c0[t] - 2 * a[t] + b[t] for t in range(3)], q0)
        self.assertEqual(evaluate(name, lat, moved)['density_interval'], r0['density_interval'])

    def test_supercell_same_density(self):
        name, lat, ells = ex('sqtr-published-93-64')
        L = [[2 * x for x in lat[0]], lat[1], lat[2]]
        E = ells + [([c[t] + lat[0][t] for t in range(3)], q) for c, q in ells]
        self.assertEqual(evaluate(name, L, E)['density_interval'], evaluate(name, lat, ells)['density_interval'])

    def test_overlap_only_across_boundary(self):
        name, lat, ells = ex('sm2-self-dual-93-64')
        # second particle shifted to the far side of the cell: overlap only with an image
        c, q = ells[1]
        far = [c[0] + lat[0][0] + lat[1][0], c[1] + lat[0][1] + lat[1][1], c[2] - lat[2][2] * Q(1, 10 ** 6)]
        with self.assertRaises(Overlap):
            evaluate(name, lat, [ells[0], (far, q)])

    def test_self_image_overlap(self):
        name, lat, ells = ex('sm2-self-dual-93-64')
        lat2 = [lat[0], lat[1], [Q(0), Q(0), Q(3, 2)]]
        with self.assertRaises(Overlap) as ctx:
            evaluate(name, lat2, ells[:1])
        self.assertIn('own periodic image', str(ctx.exception))

    def test_duplicate_particle(self):
        name, lat, ells = ex('sm2-self-dual-93-64')
        lat = [lat[0], lat[1], [2 * x for x in lat[2]]]      # dilute, so the density>1 shortcut cannot fire
        copy = ([ells[0][0][t] + lat[2][t] for t in range(3)], ells[0][1])
        with self.assertRaises(Overlap) as ctx:
            evaluate(name, lat, ells + [copy])
        self.assertNotIn('density > 1', str(ctx.exception))

    def test_density_above_one_rejected_cheaply(self):
        name, lat, ells = ex('sm2-self-dual-93-64')
        with self.assertRaises(Overlap) as ctx:
            evaluate(name, lat, ells * 3)
        self.assertIn('density > 1', str(ctx.exception))

    def test_affine_fcc_lattice_packing(self):
        sq = [Q(9, 4), Q(4, 3), Q(1)]
        da, db, dc = Q(3, 2), Q(11548, 10000), Q(1)          # >= a, b, c
        t = Q(141422, 100000)                                 # >= sqrt(2)
        w = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
        lat = [[da * t * x, db * t * y, dc * t * z] for x, y, z in w]
        r = evaluate('alpha-3-2-beta-0.35', lat, [([Q(0)] * 3, [Q(1), Q(0), Q(0), Q(0)])])
        self.assertTrue(r['valid'])
        self.assertLess(float(r['density_interval'][1]), 0.7404804896930611)
        self.assertGreater(float(r['density_interval'][0]), 0.7404)


class InterfaceTests(unittest.TestCase):
    def write(self, payload, raw=None):
        d = tempfile.mkdtemp()
        (Path(d) / 'packing.json').write_text(raw if raw is not None else json.dumps(payload))
        return d

    def base(self):
        return json.loads((ROOT / 'examples' / 'sm2-self-dual-93-64' / 'packing.json').read_text())

    def test_malformed_inputs(self):
        cases = []
        p = self.base(); p['ellipsoids'][0]['center'][0] = 0.5; cases.append(p)
        p = self.base(); del p['lattice']; cases.append(p)
        p = self.base(); p['instance'] = 'sphere'; cases.append(p)
        p = self.base(); p['ellipsoids'][0]['quaternion'] = ['0', '0', '0', '0']; cases.append(p)
        p = self.base(); p['lattice'][2] = p['lattice'][0]; cases.append(p)
        p = self.base(); p['ellipsoids'][0]['center'][0] = '1e3'; cases.append(p)
        p = self.base(); p['schema'] = 2; cases.append(p)
        p = self.base(); p['ellipsoids'] = []; cases.append(p)
        for payload in cases:
            with self.assertRaises(Invalid):
                read_submission(self.write(payload))
        with self.assertRaises(Invalid):
            read_submission(self.write(None, '{"schema":1,"schema":1}'))
        with self.assertRaises(Invalid):
            read_submission(self.write(None, '{not json'))

    def test_precision_budget_is_inconclusive(self):
        p = self.base()
        p['ellipsoids'][0]['center'][0] = '1/' + '9' * 1300
        with self.assertRaises(ResourceLimit):
            read_submission(self.write(p))

    def test_pair_budget_is_inconclusive(self):
        old = chk.MAX_PAIR_TESTS
        chk.MAX_PAIR_TESTS = 5
        try:
            with self.assertRaises(ResourceLimit):
                evaluate(*ex('sqtr-published-93-64'))
        finally:
            chk.MAX_PAIR_TESTS = old


if __name__ == '__main__':
    unittest.main()
