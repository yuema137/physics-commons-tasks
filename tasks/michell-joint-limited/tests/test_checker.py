import json
import random
import tempfile
import unittest
from fractions import Fraction as Q
from pathlib import Path
from unittest import mock

from verifier import check
from verifier.check import (Invalid, ResourceLimit, count_crossings, evaluate,
                            read_submission, compare, INTERNAL_PILOT_MARGIN)

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / 'verifier' / 'baselines.json').read_text())['baselines']
S1, S2, L = (Q(0), Q(3, 2)), (Q(0), Q(7, 2)), (Q(5), Q(5, 2))


def example(k):
    return read_submission(ROOT / 'examples' / ('published-k%d' % k))


def two_bar():
    # Each bar carries force sqrt(26); length sqrt(26); t = force/length = +-1.
    return [S1, S2, L], [(0, 2, Q(-1)), (1, 2, Q(1))]


def write(data):
    d = tempfile.mkdtemp()
    (Path(d) / 'truss.json').write_text(data if isinstance(data, str) else json.dumps(data))
    return Path(d)


class PublishedBaselines(unittest.TestCase):
    def test_reconstructions_valid_with_exact_joint_count(self):
        for k in range(3, 12):
            r = evaluate(*example(k))
            self.assertTrue(r['valid'])
            self.assertEqual(r['joints'], k)
            self.assertEqual(r['crossing_joints'], 0)
            self.assertEqual(r['volume'], BASE[str(k)]['reconstructed_volume'])
            self.assertFalse(r['improves_any_reference'])
            self.assertEqual([c['joint_limit'] for c in r['comparisons']], list(range(k, 12)))

    def test_reconstructions_inside_published_rounding_interval(self):
        for k in range(3, 12):
            lo, hi = map(Q, BASE[str(k)]['published_volume_interval'])
            v = Q(BASE[str(k)]['reconstructed_volume'])
            self.assertTrue(lo <= v <= hi, k)
            self.assertEqual(Q(BASE[str(k)]['published_threshold_volume']), min(lo, v))

    def test_thresholds_decrease_with_joint_limit(self):
        t = [Q(BASE[str(k)]['threshold_volume']) for k in range(3, 12)]
        self.assertTrue(all(a > b for a, b in zip(t, t[1:])))

    def test_scored_limits(self):
        self.assertEqual([k for k in range(3, 12) if BASE[str(k)]['scored']], list(range(4, 12)))

    def test_binding_threshold_is_stronger_of_published_and_internal(self):
        for k in range(3, 12):
            e = BASE[str(k)]
            vals = [Q(e['published_threshold_volume'])]
            if e['internal_pilot']:
                self.assertEqual(e['internal_pilot']['type'], 'internal_pilot')
                vals.append(Q(e['internal_pilot']['volume']))
            self.assertEqual(Q(e['threshold_volume']), min(vals))
            self.assertEqual(e['binding'], 'internal_pilot' if k in (9, 10) else 'published')

    def test_internal_pilot_examples(self):
        for k in (9, 10):
            r = evaluate(*read_submission(ROOT / 'examples' / ('internal-pilot-k%d' % k)))
            self.assertTrue(r['valid'])
            self.assertEqual(r['joints'], k)
            self.assertEqual(r['volume'], BASE[str(k)]['internal_pilot']['volume'])
            c = r['comparisons'][0]
            self.assertTrue(c['improves_published'])
            self.assertFalse(c['improves_threshold'])   # equal, not strictly below
            self.assertFalse(r['improves_any_reference'])

    def test_controls_do_not_count_as_improvement(self):
        fake = {3: {'scored': False, 'published_percent_above_VT': 'x', 'threshold_volume': '53'}}
        with mock.patch.object(check, 'load_baselines', return_value=fake):
            r = evaluate(*two_bar())
        self.assertTrue(r['comparisons'][0]['improves_threshold'])
        self.assertFalse(r['improves_any_reference'])

    def test_published_percentages(self):
        self.assertEqual([BASE[str(k)]['published_percent_above_VT'] for k in range(3, 12)],
                         ['319/10', '84/5', '21/2', '43/10', '39/10', '29/10', '14/5', '13/5', '8/5'])


class Equilibrium(unittest.TestCase):
    def test_two_bar_exact_volume(self):
        r = evaluate(*two_bar())
        self.assertEqual(r['volume'], '52')
        self.assertEqual(r['joints'], 3)

    def test_reactions_balance_load_and_moment(self):
        nodes, bars = example(11)
        r = evaluate(nodes, bars)
        (r1x, r1y), (r2x, r2y) = [[Q(v) for v in row] for row in r['support_reactions']]
        self.assertEqual(r1x + r2x, 0)
        self.assertEqual(r1y + r2y, 2)
        # Moment about the load point vanishes.
        m = sum((sx - 5) * ry - (sy - Q(5, 2)) * rx
                for (sx, sy), (rx, ry) in zip((S1, S2), ((r1x, r1y), (r2x, r2y))))
        self.assertEqual(m, 0)

    def test_tiny_force_perturbation_rejected(self):
        nodes, bars = example(8)
        i, j, t = bars[3]
        bars[3] = (i, j, t + Q(1, 10 ** 30))
        with self.assertRaisesRegex(Invalid, 'equilibrium'):
            evaluate(nodes, bars)

    def test_wrong_sign_rejected(self):
        nodes, bars = two_bar()
        bars[0] = (0, 2, Q(1))
        with self.assertRaises(Invalid):
            evaluate(nodes, bars)

    def test_split_bar_with_scaled_density_is_equivalent(self):
        nodes, bars = two_bar()
        nodes.append((Q(5, 2), Q(2)))   # midpoint of the lower bar
        bars = [(0, 3, Q(-2)), (3, 2, Q(-2)), (1, 2, Q(1))]
        r = evaluate(nodes, bars)
        self.assertEqual(r['volume'], '52')
        self.assertEqual(r['joints'], 4)


class Geometry(unittest.TestCase):
    def test_crossing_counted_once_per_point(self):
        nodes = [S1, S2, L, (Q(5, 2), Q(7, 2)), (Q(5, 2), Q(3, 2))]
        bars = [(0, 3, Q(1)), (1, 4, Q(1))]
        points, pairs, _ = count_crossings(nodes, bars)
        self.assertEqual(points, {(Q(5, 4), Q(5, 2))})
        self.assertEqual(pairs, 1)

    def test_three_concurrent_bars_one_joint(self):
        nodes = [(Q(0), Q(1)), (Q(2), Q(3)), (Q(0), Q(3)), (Q(2), Q(1)),
                 (Q(1), Q(1, 2)), (Q(1), Q(7, 2))]
        bars = [(0, 1, Q(1)), (2, 3, Q(1)), (4, 5, Q(1))]
        points, pairs, _ = count_crossings(nodes, bars)
        self.assertEqual(points, {(Q(1), Q(2))})
        self.assertEqual(pairs, 3)

    def test_node_inside_bar_rejected(self):
        nodes = [(Q(0), Q(1)), (Q(2), Q(1)), (Q(1), Q(1)), (Q(1), Q(2))]
        with self.assertRaisesRegex(Invalid, 'inside bar'):
            count_crossings(nodes, [(0, 1, Q(1)), (2, 3, Q(1))])

    def test_collinear_overlap_rejected(self):
        nodes = [(Q(0), Q(1)), (Q(2), Q(1)), (Q(1), Q(1)), (Q(3), Q(1))]
        with self.assertRaises(Invalid):
            count_crossings(nodes, [(0, 1, Q(1)), (2, 3, Q(1))])

    def test_collinear_chain_and_touching_ends_allowed(self):
        nodes = [(Q(0), Q(1)), (Q(1), Q(1)), (Q(2), Q(1)), (Q(1), Q(2))]
        points, _, _ = count_crossings(nodes, [(0, 1, Q(1)), (1, 2, Q(1)), (1, 3, Q(1))])
        self.assertEqual(points, set())

    def test_near_miss_not_a_crossing(self):
        e = Q(1, 10 ** 40)
        nodes = [(Q(0), Q(1)), (Q(2), Q(1)), (Q(1), Q(1) + e), (Q(1), Q(2))]
        points, _, _ = count_crossings(nodes, [(0, 1, Q(1)), (2, 3, Q(1))])
        self.assertEqual(points, set())

    def test_random_against_bruteforce_oracle(self):
        rng = random.Random(20261215)

        def inside(p, a, b):
            cross = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0])
            dot = (p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])
            return cross == 0 and 0 < dot < (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2

        for trial in range(300):
            n = rng.randint(3, 9)
            pts = list({(Q(rng.randint(0, 6), 2), Q(rng.randint(1, 9), 2)) for _ in range(n)})
            pairs = [(i, j) for i in range(len(pts)) for j in range(i + 1, len(pts))]
            rng.shuffle(pairs)
            bars = [(i, j, Q(1)) for i, j in pairs[:rng.randint(1, min(10, len(pairs)))]]
            expect_invalid = any(inside(pts[k], pts[i], pts[j])
                                 for i, j, _ in bars for k in range(len(pts)) if k not in (i, j))
            oracle = set()
            for a in range(len(bars)):
                for b in range(a + 1, len(bars)):
                    (i, j, _), (k, m, _) = bars[a], bars[b]
                    if {i, j} & {k, m}:
                        continue
                    p, r = pts[i], (pts[j][0] - pts[i][0], pts[j][1] - pts[i][1])
                    q, s = pts[k], (pts[m][0] - pts[k][0], pts[m][1] - pts[k][1])
                    den = r[0] * s[1] - r[1] * s[0]
                    if den == 0:
                        continue
                    u = ((q[0] - p[0]) * s[1] - (q[1] - p[1]) * s[0]) / den
                    v = ((q[0] - p[0]) * r[1] - (q[1] - p[1]) * r[0]) / den
                    if 0 < u < 1 and 0 < v < 1:
                        oracle.add((p[0] + u * r[0], p[1] + u * r[1]))
            if expect_invalid:
                with self.assertRaises(Invalid):
                    count_crossings(pts, bars)
            else:
                self.assertEqual(count_crossings(pts, bars)[0], oracle, trial)


class InternalPilotMargin(unittest.TestCase):
    """Beating an internal pilot needs V <= V_pilot*(1 - 1e-6); published keep V < threshold."""

    def verdict(self, k, volume):
        return [c for c in compare(volume, k) if c['joint_limit'] == k][0]

    def test_margin_constant_matches_baselines(self):
        self.assertEqual(INTERNAL_PILOT_MARGIN, Q(1, 10 ** 6))
        for k in (9, 10):
            pilot = BASE[str(k)]['internal_pilot']
            self.assertEqual(Q(pilot['relative_margin']), INTERNAL_PILOT_MARGIN)
            self.assertEqual(Q(pilot['required_volume']), Q(pilot['volume']) * (1 - INTERNAL_PILOT_MARGIN))

    def test_pilot_itself_not_improved(self):
        for k in (9, 10):
            c = self.verdict(k, Q(BASE[str(k)]['internal_pilot']['volume']))
            self.assertTrue(c['improves_published'])
            self.assertFalse(c['improves_internal_pilot'])
            self.assertFalse(c['improves_threshold'])

    def test_pilot_rerounded_not_improved(self):
        # A real re-rationalisation of the k=10 pilot design, about 2e-12 lower.
        r = evaluate(*read_submission(ROOT / 'tests' / 'fixtures' / 'pilot-k10-rerounded'))
        pilot = Q(BASE['10']['internal_pilot']['volume'])
        v = Q(r['volume'])
        self.assertTrue(r['valid'])
        self.assertEqual(r['joints'], 10)
        self.assertTrue(0 < pilot - v < Q(1, 10 ** 10))
        c = r['comparisons'][0]
        self.assertFalse(c['improves_threshold'])
        self.assertFalse(r['improves_any_reference'])
        # Same for a synthetic volume exactly 1e-12 below each pilot.
        for k in (9, 10):
            p = Q(BASE[str(k)]['internal_pilot']['volume'])
            self.assertFalse(self.verdict(k, p - Q(1, 10 ** 12))['improves_threshold'])

    def test_clear_improvement_and_boundary(self):
        for k in (9, 10):
            p = Q(BASE[str(k)]['internal_pilot']['volume'])
            self.assertTrue(self.verdict(k, p * (1 - 2 * INTERNAL_PILOT_MARGIN))['improves_threshold'])
            self.assertTrue(self.verdict(k, p * (1 - INTERNAL_PILOT_MARGIN))['improves_threshold'])
            self.assertFalse(self.verdict(k, p * (1 - INTERNAL_PILOT_MARGIN) + Q(1, 10 ** 30))['improves_threshold'])

    def test_published_threshold_has_no_extra_margin(self):
        t = Q(BASE['11']['published_threshold_volume'])
        self.assertTrue(self.verdict(11, t - Q(1, 10 ** 30))['improves_threshold'])
        self.assertFalse(self.verdict(11, t)['improves_threshold'])


class Input(unittest.TestCase):
    def good(self):
        return {'schema': 1, 'nodes': [['0', '3/2'], ['0', '7/2'], ['5', '2.5']],
                'bars': [[0, 2, '-1'], [1, 2, '1']]}

    def verdict(self, data):
        try:
            return evaluate(*read_submission(write(data)))['status']
        except ResourceLimit:
            return 'inconclusive'
        except (Invalid, ValueError):
            return 'invalid'

    def test_good(self):
        self.assertEqual(self.verdict(self.good()), 'valid')

    def test_rejections(self):
        cases = []
        d = self.good(); d['nodes'][2] = ['5', '9/2']; cases.append(d)          # load missing
        d = self.good(); d['nodes'].append(['1', '1']); cases.append(d)         # unused node
        d = self.good(); d['nodes'].append(['0', '3/2']); cases.append(d)       # duplicate node
        d = self.good(); d['nodes'].append(['-1/100', '2']); d['bars'].append([3, 0, '1']); cases.append(d)
        d = self.good(); d['bars'].append([2, 2, '1']); cases.append(d)         # zero length
        d = self.good(); d['bars'].append([0, 1, '0']); cases.append(d)         # zero force
        d = self.good(); d['bars'].append([2, 1, '1']); cases.append(d)         # duplicate bar
        d = self.good(); d['bars'][0][0] = 7; cases.append(d)                   # bad index
        d = self.good(); d['bars'][0][2] = -1; cases.append(d)                  # number not string
        d = self.good(); d['extra'] = 1; cases.append(d)
        d = self.good(); d['schema'] = 2; cases.append(d)
        d = self.good(); d['bars'][0][2] = '1e3'; cases.append(d)
        for d in cases:
            self.assertEqual(self.verdict(d), 'invalid', d)
        self.assertEqual(self.verdict('{"schema":1,"schema":1,"nodes":[],"bars":[]}'), 'invalid')
        self.assertEqual(self.verdict('{"schema":1,"nodes":[[0.0,1.5]],"bars":[]}'), 'invalid')

    def test_resource_limits(self):
        d = self.good(); d['bars'][0][2] = '1' * 900
        self.assertEqual(self.verdict(d), 'inconclusive')
        with mock.patch.object(check, 'MAX_COMMON_DENOMINATOR_BITS', 2):
            nodes = [S1, S2, L, (Q(5, 2), Q(2))]
            with self.assertRaises(ResourceLimit):
                count_crossings(nodes + [(Q(1, 7), Q(1))], [(0, 2, Q(1)), (3, 4, Q(1))])
        with mock.patch.object(check, 'MAX_SEGMENT_TESTS', 3):
            with self.assertRaises(ResourceLimit):
                evaluate(*example(11))


class Comparison(unittest.TestCase):
    def test_improvement_flag_uses_strict_exact_comparison(self):
        fake = {3: {'published_percent_above_VT': 'x', 'threshold_volume': '52',
                    'reconstructed_volume': '52', 'source': 'test'},
                4: {'published_percent_above_VT': 'x', 'threshold_volume': '52.0000001',
                    'reconstructed_volume': '52', 'source': 'test'}}
        with mock.patch.object(check, 'load_baselines', return_value=fake):
            r = evaluate(*two_bar())
        self.assertEqual([(c['joint_limit'], c['improves_published']) for c in r['comparisons']],
                         [(3, False), (4, True)])
        self.assertTrue(r['improves_any_reference'])

    def test_more_than_eleven_joints_has_no_comparison(self):
        nodes, bars = two_bar()
        # Split the upper bar into ten pieces: 12 joints, same volume.
        t = bars[1][2]
        chain = [S2] + [(5 * Q(a, 10), Q(7, 2) - Q(a, 10)) for a in range(1, 10)] + [L]
        nodes = [S1, S2, L] + chain[1:-1]
        idx = [1] + list(range(3, 12)) + [2]
        bars = [bars[0]] + [(idx[a], idx[a + 1], 10 * t) for a in range(10)]
        r = evaluate(nodes, bars)
        self.assertEqual((r['joints'], r['volume'], r['comparisons']), (12, '52', []))


if __name__ == '__main__':
    unittest.main()
