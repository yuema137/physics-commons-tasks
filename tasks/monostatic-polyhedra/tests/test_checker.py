import json
import random
import subprocess
import sys
import tempfile
import unittest
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from verifier import check  # noqa: E402
from tests import oracle  # noqa: E402

EX = ROOT / 'examples'


def run_obj(obj):
    with tempfile.TemporaryDirectory() as d:
        Path(d, 'polyhedron.json').write_text(json.dumps(obj))
        try:
            return check.check(d)
        except check.Degenerate as exc:
            return {'status': 'invalid', 'degenerate': True, 'reason': str(exc)}
        except check.Invalid as exc:
            return {'status': 'invalid', 'reason': str(exc)}


def qs(x):
    x = Q(x)
    return '%d/%d' % (x.numerator, x.denominator)


def sphere_point(rng, scale):
    u, v = Q(rng.randint(-40, 40), rng.randint(1, 20)), Q(rng.randint(-40, 40), rng.randint(1, 20))
    d = u * u + v * v + 1
    p = (2 * u / d, 2 * v / d, (u * u + v * v - 1) / d)
    return tuple(p[k] * scale[k] for k in range(3))


class Examples(unittest.TestCase):
    def test_examples_cli(self):
        for d in sorted(EX.iterdir()):
            exp = json.loads((d / 'expected.json').read_text())
            p = subprocess.run([sys.executable, '-I', str(ROOT / 'verifier' / 'check.py'), str(d)],
                               capture_output=True, text=True)
            res = json.loads(p.stdout.strip().splitlines()[-1])
            with self.subTest(example=d.name):
                if exp['status'] == 'published-class':
                    self.assertEqual(res['status'], 'valid')
                    self.assertEqual((res['S'], res['U']), (exp['S'], exp['U']))
                    continue
                self.assertEqual(res['status'], exp['status'], res.get('reason'))
                self.assertEqual(p.returncode, {'valid': 0, 'invalid': 1}[exp['status']])
                for k in ('F', 'E', 'V', 'S', 'H', 'U', 'degenerate'):
                    if k in exp:
                        self.assertEqual(res.get(k), exp[k], k)


class AgainstOracle(unittest.TestCase):
    def compare(self, pts):
        ref = oracle.classify(pts)
        res = run_obj({'schema': 1, 'vertices': [[qs(x) for x in p] for p in pts]})
        if not ref['all_points_vertices']:
            self.assertEqual(res['status'], 'invalid')
            self.assertNotIn('degenerate', res)
            return 'nonvertex'
        if ref['degenerate']:
            self.assertEqual(res.get('degenerate'), True, res)
            return 'degenerate'
        self.assertEqual(res['status'], 'valid', res.get('reason'))
        for k in ('F', 'E', 'V', 'S', 'H', 'U'):
            self.assertEqual(res[k], ref[k], k)
        return 'valid'

    def test_random_integer_points(self):
        rng = random.Random(20261215)
        seen = {}
        for trial in range(500):
            n = rng.randint(4, 10)
            r = 4 if trial < 250 else 2          # small boxes produce exact ties
            pts = set()
            while len(pts) < n:
                pts.add(tuple(rng.randint(-r, r) for _ in range(3)))
            pts = list(pts)
            if oracle.hull(pts)[1] == [] or len({oracle.cross(oracle.sub(pts[1], pts[0]),
                                                           oracle.sub(p, pts[0])) for p in pts}) == 1:
                continue
            try:
                kind = self.compare(pts)
            except ZeroDivisionError:
                continue   # flat input: the oracle cannot build a solid
            seen[kind] = seen.get(kind, 0) + 1
        self.assertGreater(seen.get('valid', 0), 30)
        self.assertGreater(seen.get('nonvertex', 0), 30)
        self.assertGreater(seen.get('degenerate', 0), 10, seen)
        print('oracle comparison (integer points):', seen, file=sys.stderr)

    def test_random_convex_position(self):
        rng = random.Random(7)
        classes = set()
        seen_cp = {}
        for _ in range(60):
            scale = (Q(rng.randint(5, 30), 10), Q(rng.randint(5, 30), 10), Q(rng.randint(5, 30), 10))
            pts = list({sphere_point(rng, scale) for _ in range(rng.randint(5, 14))})
            kind = self.compare(pts)
            seen_cp[kind] = seen_cp.get(kind, 0) + 1
            if kind == 'valid':
                ref = oracle.classify(pts)
                classes.add((ref['S'], ref['U']))
        self.assertGreater(len(classes), 5)
        print('oracle comparison (convex position):', seen_cp, sorted(classes), file=sys.stderr)

    def test_reshetov_bodies_against_oracle(self):
        app = json.loads((ROOT / 'data' / 'reshetov2014_appendix.json').read_text())
        for name in ('reshetov14', 'reshetov15'):
            rows = [(a, b, c, a * a + b * b + c * c) for a, b, c in app['bodies'][name]['normals']]
            verts = oracle.halfspace_vertices(rows)
            ref = oracle.classify(verts)
            self.assertFalse(ref['degenerate'])
            res_h = run_obj({'schema': 1, 'halfspaces': [[str(x) for x in r] for r in rows]})
            res_v = run_obj({'schema': 1, 'vertices': [[qs(x) for x in v] for v in verts]})
            for res in (res_h, res_v):
                for k in ('F', 'E', 'V', 'S', 'H', 'U'):
                    self.assertEqual(res[k], ref[k], (name, k))
            self.assertEqual(ref['S'], 1)


class Invariance(unittest.TestCase):
    def test_translation_and_permutation(self):
        app = json.loads((ROOT / 'data' / 'reshetov2014_appendix.json').read_text())
        rows = [(a, b, c, a * a + b * b + c * c) for a, b, c in app['bodies']['reshetov14']['normals']]
        verts = oracle.halfspace_vertices(rows)
        shift = (Q(7, 3), Q(-11, 5), Q(1, 7))
        moved = [tuple(v[k] + shift[k] for k in range(3)) for v in verts]
        random.Random(1).shuffle(moved)
        res = run_obj({'schema': 1, 'vertices': [[qs(x) for x in v] for v in moved]})
        self.assertEqual((res['S'], res['H'], res['U'], res['F'], res['V']), (1, 1, 2, 14, 24))


class ExactPaths(unittest.TestCase):
    def test_exact_centroid_fallback_agrees(self):
        old = check.ENCLOSURE_BITS
        try:
            check.ENCLOSURE_BITS = (2, 3, 4)       # deliberately useless enclosure
            res = check.check(EX / 'reshetov14')
        finally:
            check.ENCLOSURE_BITS = old
        self.assertTrue(res['centroid']['decided_with_exact_centroid'])
        self.assertEqual((res['S'], res['H'], res['U']), (1, 1, 2))

    def test_resource_exhaustion_is_inconclusive(self):
        old = check.MAX_HULL_WORK
        try:
            check.MAX_HULL_WORK = 10
            with self.assertRaises(check.ResourceLimit):
                check.check(EX / 'reshetov14')
            self.assertEqual(check.main([str(EX / 'reshetov14')]), 2)
        finally:
            check.MAX_HULL_WORK = old

    def test_tie_without_exact_centroid_is_inconclusive(self):
        old = (check.ENCLOSURE_BITS, check.EXACT_CENTROID_BITS)
        try:
            check.ENCLOSURE_BITS = (2, 3, 4)
            check.EXACT_CENTROID_BITS = 1
            self.assertEqual(check.main([str(EX / 'reshetov14')]), 2)
        finally:
            check.ENCLOSURE_BITS, check.EXACT_CENTROID_BITS = old

    def test_degenerate_prism(self):
        res = run_obj(json.loads((EX / 'degenerate-prism' / 'polyhedron.json').read_text()))
        self.assertTrue(res.get('degenerate'))


def dented_cube():
    """Closed oriented sphere-like surface, star-shaped about (1,1,1), but not
    convex: the top face of [0,2]^3 is replaced by four triangles meeting at
    the inward apex (1,1,3/2)."""
    V = [(x, y, z, 1) for x in (0, 2) for y in (0, 2) for z in (0, 2)] + [(2, 2, 3, 2)]
    idx = {v[:3]: i for i, v in enumerate(V[:8])}

    def f(*pts):
        return [idx[p] for p in pts]
    faces_raw = [f((0, 0, 0), (0, 2, 0), (2, 2, 0), (2, 0, 0)),      # bottom, normal -z
                 f((0, 0, 0), (2, 0, 0), (2, 0, 2), (0, 0, 2)),      # y=0, normal -y
                 f((2, 0, 0), (2, 2, 0), (2, 2, 2), (2, 0, 2)),      # x=2
                 f((2, 2, 0), (0, 2, 0), (0, 2, 2), (2, 2, 2)),      # y=2
                 f((0, 2, 0), (0, 0, 0), (0, 0, 2), (0, 2, 2))]      # x=0
    top = f((0, 0, 2), (2, 0, 2), (2, 2, 2), (0, 2, 2))
    for i in range(4):
        faces_raw.append([top[i], top[(i + 1) % 4], 8])
    faces = []
    for cyc in faces_raw:
        P = [V[i] for i in cyc[:3]]
        pl = check.plane_through(P[0], P[1], P[2])
        g = check._gcd_all(pl)
        A, B, C, D = (x // g for x in pl)
        faces.append(((A, B, C), -D, cyc))
    return check.Complex(V, faces, None, list(range(9)))


class Certificate(unittest.TestCase):
    def test_nonconvex_surface_rejected_by_both_methods(self):
        for local in (True, False):
            old = check.USE_LOCAL_CERTIFICATE
            try:
                check.USE_LOCAL_CERTIFICATE = local
                with self.assertRaises(check.InternalError):
                    check.certify_complex(dented_cube(), check.Budget())
            finally:
                check.USE_LOCAL_CERTIFICATE = old

    def test_global_fallback_agrees(self):
        old = check.USE_LOCAL_CERTIFICATE
        try:
            check.USE_LOCAL_CERTIFICATE = False
            for name in ('reshetov14', 'cube', 'dkl2020-pentahedron-S5U2'):
                res = check.check(EX / name)
                self.assertEqual(res['seconds_detail']['containment_method'], 'k-d tree (global)')
                exp = json.loads((EX / name / 'expected.json').read_text())
                self.assertEqual((res['S'], res['U']), (exp['S'], exp['U']))
        finally:
            check.USE_LOCAL_CERTIFICATE = old


class OutputHierarchy(unittest.TestCase):
    def test_primary_secondary_report_only(self):
        res = check.check(EX / 'reshetov14')
        keys = list(res)
        self.assertEqual(keys[:5], ['status', 'valid', 'primary_target', 'secondary_records',
                                    'report_only'])
        self.assertEqual(res['primary_target']['record'], 'mono_monostatic_faces')
        self.assertEqual(res['primary_target']['verified_public_baseline'], 112)
        self.assertIsNone(res['primary_target']['strictly_beats_verified_public_baseline'])
        sec = res['secondary_records']
        self.assertEqual(list(sec), ['monostable_faces', 'monostable_vertices'])
        self.assertEqual((sec['monostable_faces']['verified_public_baseline'],
                          sec['monostable_faces']['strictly_beats_verified_public_baseline']),
                         (14, False))
        self.assertEqual(sec['monostable_vertices']['verified_public_baseline'], 24)
        ro = res['report_only']['mono_unstable_vertices']
        self.assertTrue(ro['report_only'])
        for k in ro:
            self.assertNotIn('baseline', k)
            self.assertNotIn('beat', k)
        self.assertNotIn('world', json.dumps(res).lower())


def reshetov14_vertices():
    app = json.loads((ROOT / 'data' / 'reshetov2014_appendix.json').read_text())
    rows = [(a, b, c, a * a + b * b + c * c) for a, b, c in app['bodies']['reshetov14']['normals']]
    return rows, oracle.halfspace_vertices(rows)


def cli(obj):
    with tempfile.TemporaryDirectory() as d:
        Path(d, 'polyhedron.json').write_text(json.dumps(obj))
        p = subprocess.run([sys.executable, '-I', str(ROOT / 'verifier' / 'check.py'), d],
                           capture_output=True, text=True)
        return p.returncode, json.loads(p.stdout.strip().splitlines()[-1])


class RedTeamRegressions(unittest.TestCase):
    """Cases from the 2026-12-15 internal review: legal inputs inside the
    2048-bit cap that used to crash (exit 1, no JSON) or return 'error'."""

    def expect_reshetov(self, obj):
        code, res = cli(obj)
        self.assertEqual(code, 0, res)
        self.assertEqual((res['F'], res['V'], res['S'], res['H'], res['U']), (14, 24, 1, 1, 2))

    def test_translated_by_huge_offsets(self):
        _, V = reshetov14_vertices()
        for e in (1020, 1100):
            self.expect_reshetov({'schema': 1, 'vertices': [[qs(v[0] + 2 ** e), qs(v[1]), qs(v[2])]
                                                            for v in V]})

    def test_scaled_by_2_pow_minus_200(self):
        _, V = reshetov14_vertices()
        self.expect_reshetov({'schema': 1, 'vertices': [[qs(x / Q(2) ** 200) for x in v] for v in V]})

    def test_origin_2_pow_minus_1100_from_a_face(self):
        rows, _ = reshetov14_vertices()
        a, b, c, d = rows[0]
        n2 = a * a + b * b + c * c
        eps = Q(1, 2 ** 1100)
        p = tuple(Q(x) * (Q(d, n2) - eps) for x in (a, b, c))
        moved = [[str(A), str(B), str(C), qs(Q(D) - (A * p[0] + B * p[1] + C * p[2]))]
                 for A, B, C, D in rows]
        self.expect_reshetov({'schema': 1, 'halfspaces': moved})

    def test_unexpected_exception_is_error_exit_3(self):
        old = check.centroid_enclosure
        try:
            def boom(*a, **k):
                raise OverflowError('injected')
            check.centroid_enclosure = boom
            code = check.main([str(EX / 'cube')])
        finally:
            check.centroid_enclosure = old
        self.assertEqual(code, 3)


class PublicBaseline(unittest.TestCase):
    def test_public_112_bodies_are_the_baseline_and_do_not_beat_it(self):
        for name in ('public-granaria112', 'public-mikkola112'):
            res = check.check(EX / name)
            p = res['primary_target']
            self.assertEqual((res['F'], res['S'], res['H'], res['U']), (112, 1, 0, 1))
            self.assertEqual((p['value'], p['verified_public_baseline'],
                              p['strictly_beats_verified_public_baseline']), (112, 112, False))

    def test_single_deletion_never_gives_a_smaller_mono_monostatic_body(self):
        rows = json.loads((EX / 'public-granaria112' / 'polyhedron.json').read_text())['halfspaces']
        for i in range(0, len(rows), 7):          # a deterministic sample; full search in docs/pilot-searches.md
            res = run_obj({'schema': 1, 'halfspaces': rows[:i] + rows[i + 1:]})
            if res['status'] == 'valid':
                self.assertNotEqual((res['S'], res['H'], res['U']), (1, 0, 1))


class Parsing(unittest.TestCase):
    def test_rejections(self):
        bad = [
            {'schema': 2, 'vertices': []},
            {'schema': 1, 'vertices': [['0', '0', '0']] * 4},
            {'schema': 1, 'vertices': [['0', '0'], ['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']]},
            {'schema': 1, 'vertices': [['1/0', '0', '0'], ['1', '0', '0'], ['0', '1', '0'], ['0', '0', '1']]},
            {'schema': 1, 'halfspaces': [['0', '0', '0', '1']] * 4},
            {'schema': 1, 'halfspaces': [['1', '0', '0', '-1'], ['-1', '0', '0', '1'],
                                         ['0', '1', '0', '1'], ['0', '-1', '0', '1']]},
            {'schema': 1, 'vertices': [['0', '0', '0']], 'extra': 1},
        ]
        for obj in bad:
            with self.subTest(obj=str(obj)[:60]):
                self.assertEqual(run_obj(obj)['status'], 'invalid')

    def test_decimal_and_fraction_inputs(self):
        obj = {'schema': 1, 'vertices': [['0', '0', '0'], ['2.0', '0', '0'], ['0', '4/2', '0'],
                                         ['0', '0', '2'], ['2', '2', '0'], ['2', '0', '2'],
                                         ['0', '2', '2'], ['2', '2', '2']]}
        res = run_obj(obj)
        self.assertEqual((res['S'], res['H'], res['U']), (6, 12, 8))

    def test_exponents_rejected(self):
        for tok in ('2e0', '0.2E1', '1.5e-3'):
            obj = {'schema': 1, 'vertices': [['0', '0', '0'], [tok, '0', '0'], ['0', '2', '0'],
                                             ['0', '0', '2']]}
            res = run_obj(obj)
            self.assertEqual(res['status'], 'invalid')
            self.assertIn('no exponents', res['reason'])


if __name__ == '__main__':
    unittest.main()
