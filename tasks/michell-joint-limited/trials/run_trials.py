#!/usr/bin/env python3
"""Construct trial submissions independently and run the public checker CLI.

This script does not import the verifier. It solves statically determinate
equilibrium with its own exact rational elimination, writes truss.json files
under trials/submissions/CASE/, runs `python3 verifier/check.py DIR` as a
subprocess, and records the verdicts in trials/results.json.
"""
import datetime
import json
import platform
import subprocess
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
S_LOW, S_HIGH, LOAD = ('0', '3/2'), ('0', '7/2'), ('5', '5/2')


def solve_determinate(nodes, bars):
    """Force densities for a statically determinate truss (own implementation)."""
    P = [(Q(x), Q(y)) for x, y in nodes]
    fixed = {(Q(0), Q(3, 2)), (Q(0), Q(7, 2))}
    free = [k for k, p in enumerate(P) if p not in fixed]
    row = {k: 2 * n for n, k in enumerate(free)}
    m = len(bars)
    assert 2 * len(free) == m, 'trial truss must be statically determinate'
    A = [[Q(0)] * (m + 1) for _ in range(m)]
    for b, (i, j) in enumerate(bars):
        dx, dy = P[j][0] - P[i][0], P[j][1] - P[i][1]
        for node, s in ((i, 1), (j, -1)):
            if node in row:
                A[row[node]][b] += s * dx
                A[row[node] + 1][b] += s * dy
    load_row = row[P.index((Q(5), Q(5, 2)))]
    A[load_row + 1][m] = Q(2)   # sum of bar forces = -load = (0, +2)
    for c in range(m):
        p = next(r for r in range(c, m) if A[r][c] != 0)
        A[c], A[p] = A[p], A[c]
        A[c] = [v / A[c][c] for v in A[c]]
        for r in range(m):
            if r != c and A[r][c] != 0:
                f = A[r][c]
                A[r] = [a - f * bb for a, bb in zip(A[r], A[c])]
    return [A[b][m] for b in range(m)]


def truss(nodes, bars, t=None):
    t = t if t is not None else solve_determinate(nodes, bars)
    return {'schema': 1, 'nodes': [list(p) for p in nodes],
            'bars': [[i, j, str(v)] for (i, j), v in zip(bars, t)]}


def published(k):
    return json.loads((ROOT / 'examples' / ('published-k%d' % k) / 'truss.json').read_text())


def esm_as_listed(name, n_expected):
    """Fairclough-Gilbert Online Resource 1 file, node labels exactly as listed."""
    path = HERE / 'source-data' / ('fg2020-esm1-%s.txt' % name)
    nodes, bars, section = [], [], None
    for line in path.read_text(encoding='ascii').replace('\r', '').split('\n'):
        line = line.strip()
        if line.startswith('// Nodes'):
            section = 'n'
        elif line.startswith('// Members'):
            section = 'm'
        elif line:
            a, b, c = [s.strip() for s in line.split(',')]
            if section == 'n':
                nodes.append((b, c))
            else:
                bars.append((int(a), int(b)))
    assert len(nodes) == n_expected
    return nodes, bars


def cases():
    out = []
    two_bar = truss([S_LOW, S_HIGH, LOAD], [(0, 2), (1, 2)])
    out.append(('two-bar', 'Published 3-joint form: both pins joined directly to the load.',
                two_bar, {'status': 'valid', 'joints': 3, 'volume': '52'}))

    # A simple 4-joint triangle truss on grid points (not optimised).
    n4 = [S_LOW, S_HIGH, LOAD, ('5/2', '7/2')]
    out.append(('grid-four-joint', 'Hand-made 4-joint truss with a top node at (5/2,7/2).',
                truss(n4, [(1, 3), (0, 3), (0, 2), (2, 3)]), {'status': 'valid', 'joints': 4}))

    # An X-braced truss: two bars cross at (5/4, 5/2), so 5 nodes + 1 crossing.
    nx = [S_LOW, S_HIGH, LOAD, ('5/2', '7/2'), ('5/2', '3/2')]
    bx = [(0, 3), (1, 4), (1, 3), (0, 4), (3, 2), (4, 2)]
    out.append(('crossing-counted', 'Bars from each pin to the opposite node cross once.',
                truss(nx, bx), {'status': 'valid', 'joints': 6, 'crossing_joints': 1}))

    for k in (3, 6, 9, 11):
        out.append(('published-k%d' % k,
                    'Exact reconstruction of the published %d-joint layout.' % k,
                    published(k), {'status': 'valid', 'joints': k, 'improves_any_reference': False}))

    # Internal pilot designs (not published records) for k=9, 10: they beat the
    # published thresholds but, being the binding thresholds, not themselves.
    for k in (9, 10):
        data = json.loads((ROOT / 'examples' / ('internal-pilot-k%d' % k) / 'truss.json').read_text())
        out.append(('internal-pilot-k%d' % k, 'Internal pilot design for k=%d, resubmitted unchanged.' % k,
                    data, {'status': 'valid', 'joints': k, 'improves_any_reference': False}))

    # The k=10 pilot design re-rationalised (about 2e-12 lower volume): it must
    # NOT count as beating the internal threshold, which needs a 1e-6 margin.
    data = json.loads((ROOT / 'tests' / 'fixtures' / 'pilot-k10-rerounded' / 'truss.json').read_text())
    out.append(('pilot-k10-rerounded', 'k=10 pilot design with coordinates re-rounded (volume ~2e-12 lower).',
                data, {'status': 'valid', 'joints': 10, 'improves_any_reference': False}))

    # The 6-joint Online Resource file read exactly as labelled (support labels
    # not corrected): two bars cross, giving 7 joints and a very large volume.
    nodes6, bars6 = esm_as_listed('6joints', 6)
    nodes6 = [(str(Q(x)), str(Q(y))) for x, y in nodes6]
    out.append(('esm6-labels-as-listed',
                'Resource file for 6 joints with its support labels taken literally: three bar pairs cross.',
                truss(nodes6, bars6), {'status': 'valid', 'joints': 9, 'crossing_joints': 3}))

    bad = published(6)
    bad['bars'][0][2] = str(Q(bad['bars'][0][2]) * Q(101, 100))
    out.append(('unbalanced', 'Published 6-joint design with one force density raised by 1%.',
                bad, {'status': 'invalid'}))

    outside = truss([S_LOW, S_HIGH, LOAD, ('5/2', '23/5')], [(1, 3), (0, 3), (0, 2), (2, 3)])
    out.append(('outside-domain', 'Top node at y=4.6, above the domain edge y=4.5.',
                outside, {'status': 'invalid'}))

    # Exactly balanced, but the full lower bar passes through node (5/2,2),
    # which is also the end of the two half bars carrying the other half of its force.
    base = published(3)
    # Full bar: t/2. Half-length bars: force density t (half the length, same force t*L/2).
    t = Q(base['bars'][0][2])
    through = {'schema': 1, 'nodes': [list(S_LOW), list(S_HIGH), list(LOAD), ['5/2', '2']],
               'bars': [[0, 2, str(t / 2)], [0, 3, str(t)], [3, 2, str(t)],
                        [1, 2, base['bars'][1][2]]]}
    out.append(('bar-through-node',
                'Balanced, but the bar from (0,3/2) to the load passes through node (5/2,2).',
                through, {'status': 'invalid'}))

    dup = published(3)
    dup['bars'].append([2, 0, dup['bars'][0][2]])
    out.append(('duplicate-bar', 'The same pair of nodes joined twice.', dup, {'status': 'invalid'}))

    floats = {'schema': 1, 'nodes': [[0, 1.5], [0, 3.5], [5, 2.5]],
              'bars': [[0, 2, 1], [1, 2, -1]]}
    out.append(('malformed-floats', 'Numbers written as JSON numbers instead of strings.',
                floats, {'status': 'invalid'}))

    # The 3-joint design with its lower bar split at points (5s, 3/2+s),
    # s = 1/p^12 for twenty different primes p. Each split node is in exact
    # equilibrium (collinear, equal force density), but the common coordinate
    # denominator exceeds the 4096-bit budget.
    base = published(3)
    t_low = Q(base['bars'][0][2])
    primes = [1000003, 1000033, 1000037, 1000039, 1000081, 1000099, 1000117, 1000121,
              1000133, 1000151, 1000159, 1000171, 1000183, 1000187, 1000193, 1000199,
              1000211, 1000213, 1000231, 1000249]
    ss = [Q(0)] + sorted(Q(1, p ** 12) for p in primes) + [Q(1)]
    nodes = [S_LOW, S_HIGH, LOAD] + [(str(5 * s), str(Q(3, 2) + s)) for s in ss[1:-1]]
    index = [0] + list(range(3, 3 + len(primes))) + [2]
    # A piece covering a fraction (s_b - s_a) of the bar carries the same force
    # when its force density is t_low / (s_b - s_a).
    bars = [[index[a], index[a + 1], str(t_low / (ss[a + 1] - ss[a]))]
            for a in range(len(index) - 1)]
    bars.append([1, 2, base['bars'][1][2]])
    assert base['bars'][0][:2] == [0, 2]
    out.append(('inconclusive-denominators',
                'Balanced 3-joint design with its lower bar split at twenty points whose '
                'coordinate denominators are coprime (common denominator above 4096 bits).',
                {'schema': 1, 'nodes': [list(n) for n in nodes], 'bars': bars},
                {'status': 'inconclusive'}))
    return out


def main():
    results = []
    for name, why, data, expect in cases():
        d = HERE / 'submissions' / name
        d.mkdir(parents=True, exist_ok=True)
        (d / 'truss.json').write_text(json.dumps(data, indent=1) + '\n')
        cmd = [sys.executable, str(ROOT / 'verifier' / 'check.py'), str(d)]
        start = time.time()
        proc = subprocess.run(cmd, capture_output=True, text=True)
        elapsed = time.time() - start
        (d / 'command.txt').write_text('python3 verifier/check.py trials/submissions/%s\n' % name)
        (d / 'stdout.txt').write_text(proc.stdout)
        (d / 'stderr.txt').write_text(proc.stderr)
        verdict = json.loads(proc.stdout.strip().splitlines()[-1])
        matched = all(verdict.get(k) == v for k, v in expect.items())
        results.append({'case': name, 'why': why,
                        'command': 'python3 verifier/check.py trials/submissions/%s' % name,
                        'expected': expect, 'returncode': proc.returncode,
                        'verdict': verdict, 'matched_expectation': matched,
                        'seconds': round(elapsed, 3)})
        print('%-28s %-12s rc=%d matched=%s %s' % (
            name, verdict['status'], proc.returncode, matched,
            verdict.get('error', 'joints=%s volume~%s' % (verdict.get('joints'),
                                                           (verdict.get('volume_interval') or ['?'])[0]))))
    record = {'generated': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
              'python': platform.python_version(), 'results': results}
    (HERE / 'results.json').write_text(json.dumps(record, indent=1) + '\n')
    if not all(r['matched_expectation'] for r in results):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
