#!/usr/bin/env python3
"""Exact checker for the joint-limited Michell cantilever. Standard library only.

Problem (Fairclough & Gilbert 2020, Fig. 9; units d=1, Q=1, sigma=1):
design domain [0,5] x [1/2,9/2]; pin supports at (0,3/2) and (0,7/2);
downward load 2 at (5,5/2); equal tension/compression stress limit 1.
A submission lists rational node coordinates and bars with a rational
force density t=f/L (tension positive). Equilibrium is checked exactly,
the volume sum |t| L^2 is an exact rational, and joints are counted as
nodes plus distinct points where two bars cross.
"""
import argparse
import json
import re
import sys
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from math import lcm
from pathlib import Path

if hasattr(sys, 'set_int_max_str_digits'):
    sys.set_int_max_str_digits(0)

MAX_BYTES = 4 * 1048576
MAX_TOKEN_CHARS = 800
MAX_RATIONAL_BITS = 1024
MAX_COMMON_DENOMINATOR_BITS = 4096
MAX_NODES = 20000
MAX_BARS = 40000
MAX_SEGMENT_TESTS = 40000000

XMIN, XMAX, YMIN, YMAX = Q(0), Q(5), Q(1, 2), Q(9, 2)
SUPPORTS = ((Q(0), Q(3, 2)), (Q(0), Q(7, 2)))
LOAD_NODE = (Q(5), Q(5, 2))
LOAD = (Q(0), Q(-2))
# Published V_T = 39.43 Qd (rounded to 4 significant figures).
VT_LO, VT_HI = Q('39.425'), Q('39.435')
# Beating an internal (unpublished) pilot threshold needs V <= V_pilot*(1 - margin).
INTERNAL_PILOT_MARGIN = Q(1, 10 ** 6)
BASELINE_FILE = Path(__file__).resolve().parent / 'baselines.json'


class Invalid(ValueError):
    pass


class ResourceLimit(ValueError):
    """The checker budget was exhausted; the design is not declared invalid."""


def rational(s):
    if not isinstance(s, str):
        raise Invalid('Every rational must be a JSON string.')
    if len(s) > MAX_TOKEN_CHARS:
        raise ResourceLimit('A numeric string exceeds %d characters.' % MAX_TOKEN_CHARS)
    if not re.fullmatch(r'[+-]?(?:\d+(?:/\d+)?|\d+\.\d+)', s):
        raise Invalid('Use integer, decimal, or numerator/denominator strings: %r' % s)
    try:
        value = Q(s)
    except (ValueError, ZeroDivisionError):
        raise Invalid('Invalid rational number: %r' % s)
    if max(value.numerator.bit_length(), value.denominator.bit_length()) > MAX_RATIONAL_BITS:
        raise ResourceLimit('A numerator or denominator exceeds %d bits.' % MAX_RATIONAL_BITS)
    return value


def no_duplicates(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise Invalid('Duplicate JSON key: ' + k)
        result[k] = v
    return result


def json_integer(token):
    if len(token) > 12:
        raise Invalid('JSON integers are only used for schema and node indices.')
    return int(token)


def json_float(token):
    raise Invalid('Write numbers as rational strings, not JSON floats.')


def read_submission(path):
    path = Path(path)
    if path.is_dir():
        path = path / 'truss.json'
    if path.stat().st_size > MAX_BYTES:
        raise ResourceLimit('truss.json exceeds the 4 MiB input budget.')
    data = json.loads(path.read_text(encoding='utf-8'), object_pairs_hook=no_duplicates,
                      parse_int=json_integer, parse_float=json_float,
                      parse_constant=json_float)
    if not isinstance(data, dict) or set(data) != {'schema', 'nodes', 'bars'}:
        raise Invalid('Expected exactly the keys schema, nodes, bars.')
    if type(data['schema']) is not int or data['schema'] != 1:
        raise Invalid('schema must be the integer 1.')
    raw_nodes, raw_bars = data['nodes'], data['bars']
    if not isinstance(raw_nodes, list) or not isinstance(raw_bars, list):
        raise Invalid('nodes and bars must be lists.')
    if len(raw_nodes) > MAX_NODES:
        raise ResourceLimit('More than %d nodes.' % MAX_NODES)
    if len(raw_bars) > MAX_BARS:
        raise ResourceLimit('More than %d bars.' % MAX_BARS)
    nodes = []
    for row in raw_nodes:
        if not isinstance(row, list) or len(row) != 2:
            raise Invalid('Each node is ["x", "y"].')
        nodes.append((rational(row[0]), rational(row[1])))
    bars = []
    for row in raw_bars:
        if (not isinstance(row, list) or len(row) != 3 or type(row[0]) is not int
                or type(row[1]) is not int):
            raise Invalid('Each bar is [node_index, node_index, "force_density"].')
        bars.append((row[0], row[1], rational(row[2])))
    return nodes, bars


def check_structure(nodes, bars):
    if len(set(nodes)) != len(nodes):
        raise Invalid('Two nodes have identical coordinates.')
    for x, y in nodes:
        if not (XMIN <= x <= XMAX and YMIN <= y <= YMAX):
            raise Invalid('Node (%s, %s) lies outside the design domain [0,5]x[1/2,9/2].' % (x, y))
    if LOAD_NODE not in nodes:
        raise Invalid('The loaded node (5, 5/2) must be listed.')
    seen = set()
    used = [False] * len(nodes)
    for i, j, t in bars:
        if not (0 <= i < len(nodes) and 0 <= j < len(nodes)):
            raise Invalid('Bar node index out of range.')
        if i == j:
            raise Invalid('A bar must join two different nodes (zero length).')
        key = (min(i, j), max(i, j))
        if key in seen:
            raise Invalid('Duplicate bar between nodes %d and %d.' % key)
        seen.add(key)
        if t == 0:
            raise Invalid('Zero-force bars are not allowed; omit them.')
        used[i] = used[j] = True
    if not all(used):
        raise Invalid('Every listed node must be an end of at least one bar.')


def check_equilibrium(nodes, bars):
    """Exact nodal equilibrium at every node that is not a pin support."""
    resultant = [[Q(0), Q(0)] for _ in nodes]
    for i, j, t in bars:
        dx = nodes[j][0] - nodes[i][0]
        dy = nodes[j][1] - nodes[i][1]
        # The bar force on node i is t*(p_j - p_i); tension pulls the ends together.
        resultant[i][0] += t * dx
        resultant[i][1] += t * dy
        resultant[j][0] -= t * dx
        resultant[j][1] -= t * dy
    worst = None
    for k, p in enumerate(nodes):
        if p in SUPPORTS:
            continue
        rx, ry = resultant[k]
        if p == LOAD_NODE:
            rx += LOAD[0]
            ry += LOAD[1]
        if rx != 0 or ry != 0:
            worst = (k, rx, ry)
            break
    if worst is not None:
        k, rx, ry = worst
        raise Invalid('Node %d at (%s, %s) is not in equilibrium: residual (%s, %s).'
                      % (k, nodes[k][0], nodes[k][1], rx, ry))
    reactions = [[str(-resultant[nodes.index(s)][0]), str(-resultant[nodes.index(s)][1])]
                 if s in nodes else ['0', '0'] for s in SUPPORTS]
    return reactions


class Budget:
    def __init__(self):
        self.tests = 0

    def tick(self, n=1):
        self.tests += n
        if self.tests > MAX_SEGMENT_TESTS:
            raise ResourceLimit('The segment-test budget (%d) was exhausted.' % MAX_SEGMENT_TESTS)


def integer_coordinates(nodes):
    den = 1
    for x, y in nodes:
        den = lcm(den, x.denominator, y.denominator)
        if den.bit_length() > MAX_COMMON_DENOMINATOR_BITS:
            raise ResourceLimit('The common coordinate denominator exceeds %d bits; '
                                'use a shared denominator (for example decimals).'
                                % MAX_COMMON_DENOMINATOR_BITS)
    return den, [(int(x * den), int(y * den)) for x, y in nodes]


def orient(a, b, c):
    v = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    return (v > 0) - (v < 0)


def count_crossings(nodes, bars):
    """Reject nodes inside bars; return the distinct proper crossing points.

    All tests are exact integer orientation tests after scaling all
    coordinates by their common denominator.
    """
    budget = Budget()
    den, P = integer_coordinates(nodes)
    segs = []
    for b, (i, j, _) in enumerate(bars):
        a, c = P[i], P[j]
        segs.append((min(a[0], c[0]), max(a[0], c[0]), min(a[1], c[1]), max(a[1], c[1]), i, j, b))
    # 1. No node may lie in the open interior of a bar.
    order = sorted(range(len(P)), key=lambda k: P[k])
    xs = [P[k][0] for k in order]
    for x0, x1, y0, y1, i, j, b in segs:
        lo, hi = bisect_left(xs, x0), bisect_right(xs, x1)
        budget.tick(hi - lo)
        for idx in range(lo, hi):
            k = order[idx]
            if k == i or k == j:
                continue
            px, py = P[k]
            if not (y0 <= py <= y1):
                continue
            if orient(P[i], P[j], P[k]) == 0:
                raise Invalid('Node %d lies inside bar %d (%d-%d). Split the bar at that node '
                              'into two bars carrying the same force (force density t*L/L_part) instead.' % (k, b, i, j))
    # 2. Proper crossings between bars without a common end.
    segs.sort()
    points = set()
    pairs = 0
    for a_idx in range(len(segs)):
        ax0, ax1, ay0, ay1, ai, aj, ab = segs[a_idx]
        for b_idx in range(a_idx + 1, len(segs)):
            bx0, bx1, by0, by1, bi, bj, bb = segs[b_idx]
            if bx0 > ax1:
                break
            budget.tick()
            if by0 > ay1 or by1 < ay0:
                continue
            if bi in (ai, aj) or bj in (ai, aj):
                continue
            p1, p2, p3, p4 = P[ai], P[aj], P[bi], P[bj]
            if orient(p1, p2, p3) * orient(p1, p2, p4) < 0 and \
                    orient(p3, p4, p1) * orient(p3, p4, p2) < 0:
                pairs += 1
                # Intersection p1 + s (p2-p1), s = cross(p3-p1, p4-p3)/cross(p2-p1, p4-p3)
                rx, ry = p2[0] - p1[0], p2[1] - p1[1]
                sx, sy = p4[0] - p3[0], p4[1] - p3[1]
                num = (p3[0] - p1[0]) * sy - (p3[1] - p1[1]) * sx
                dnm = rx * sy - ry * sx
                points.add((Q(p1[0] * dnm + num * rx, dnm * den),
                            Q(p1[1] * dnm + num * ry, dnm * den)))
    return points, pairs, budget.tests


def load_baselines():
    data = json.loads(BASELINE_FILE.read_text())
    return {int(k): entry for k, entry in data['baselines'].items()}


def decimal(x, places=12, upper=False):
    scale = 10 ** places
    z = -((-x.numerator * scale) // x.denominator) if upper else (x.numerator * scale) // x.denominator
    sign = '-' if z < 0 else ''
    z = abs(z)
    return '%s%d.%0*d' % (sign, z // scale, places, z % scale)


def compare(volume, joints):
    """Per-k comparisons of an exact volume against the published and internal thresholds."""
    comparisons = []
    for k, base in sorted(load_baselines().items()):
        if joints > k:
            continue
        published = Q(base.get('published_threshold_volume', base['threshold_volume']))
        pilot = base.get('internal_pilot')
        improves_published = volume < published
        entry = {
            'joint_limit': k,
            'scored': base.get('scored', True),
            'binding_threshold': base.get('binding', 'published'),
            'published_percent_above_VT': base['published_percent_above_VT'],
            'published_threshold_volume_decimal': decimal(published),
            'improves_published': improves_published,
            'internal_pilot_volume_decimal': None,
            'internal_pilot_relative_margin': None,
            'internal_pilot_required_volume_decimal': None,
            'improves_internal_pilot': None,
        }
        improves = improves_published
        if pilot:
            # Beating an internal (unpublished) pilot needs a minimum relative
            # margin: V <= V_pilot * (1 - margin), exact rational comparison.
            margin = INTERNAL_PILOT_MARGIN
            required = Q(pilot['volume']) * (1 - margin)
            entry['internal_pilot_volume_decimal'] = decimal(Q(pilot['volume']))
            entry['internal_pilot_relative_margin'] = str(margin)
            entry['internal_pilot_required_volume_decimal'] = decimal(required)
            entry['improves_internal_pilot'] = volume <= required
            improves = improves and entry['improves_internal_pilot']
        if pilot:
            entry['binding_threshold_volume_decimal'] = entry['internal_pilot_required_volume_decimal']
            entry['binding_rule'] = 'V <= V_internal_pilot * (1 - margin)'
        else:
            entry['binding_threshold_volume_decimal'] = entry['published_threshold_volume_decimal']
            entry['binding_rule'] = 'V < published threshold'
        entry['improves_threshold'] = improves
        comparisons.append(entry)
    return comparisons


def evaluate(nodes, bars):
    check_structure(nodes, bars)
    reactions = check_equilibrium(nodes, bars)
    points, pairs, tests = count_crossings(nodes, bars)
    joints = len(nodes) + len(points)
    volume = sum((abs(t) * ((nodes[i][0] - nodes[j][0]) ** 2 + (nodes[i][1] - nodes[j][1]) ** 2)
                  for i, j, t in bars), Q(0))
    excess = (100 * (volume / VT_HI - 1), 100 * (volume / VT_LO - 1))
    comparisons = compare(volume, joints)
    return {
        'status': 'valid', 'valid': True,
        'joints': joints, 'nodes': len(nodes), 'bars': len(bars),
        'crossing_joints': len(points), 'crossing_bar_pairs': pairs,
        'volume': str(volume),
        'volume_interval': [decimal(volume), decimal(volume, upper=True)],
        'percent_above_VT_39_43_interval': [decimal(excess[0], 6), decimal(excess[1], 6, True)],
        'support_reactions': reactions,
        'comparisons': comparisons,
        'improves_any_reference': any(c['improves_threshold'] for c in comparisons if c['scored']),
        'segment_tests': tests,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('submission', type=Path)
    args = parser.parse_args()
    try:
        result = evaluate(*read_submission(args.submission))
    except ResourceLimit as exc:
        result = {'status': 'inconclusive', 'valid': None, 'error': str(exc)}
    except (Invalid, ValueError, KeyError, TypeError, OSError, UnicodeDecodeError,
            RecursionError) as exc:
        result = {'status': 'invalid', 'valid': False, 'error': str(exc)}
    print(json.dumps(result, sort_keys=True))
    return 0 if result['valid'] else (2 if result['valid'] is None else 1)


if __name__ == '__main__':
    raise SystemExit(main())
