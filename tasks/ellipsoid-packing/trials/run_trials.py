#!/usr/bin/env python3
"""Construct trial submissions independently and run the public checker CLI on them.

This script does not import the verifier or the baselines package. It rebuilds
the SM2 packings from Donev et al.'s construction with Decimal arithmetic
(golden-section minimisation, not the Sturm bisection used in baselines/), and
the SQ-TR packing from data/sqtr-jin2017-coordinates.json (verbatim transcription of
the printed Supplementary Data of Jin et al. (2017)).
Each case is written to trials/submissions/CASE/packing.json and checked with
`python3 verifier/check.py trials/submissions/CASE` in a separate process.
"""
import datetime
import json
import math
import platform
import re
import subprocess
import sys
import time
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HERE = Path(__file__).resolve().parent
getcontext().prec = 80
SHAPES = {
    'self-dual-93-64': ('93/64', '1', '64/93'),
    'alpha-3-2-beta-0.35': ('9/4', '4/3', '1'),
    'prolate-sqrt3': ('3', '1', '1'),
}


def dec(fr):
    fr = F(fr)
    return D(fr.numerator) / D(fr.denominator)


def num(x, places=40):
    """Decimal -> exact decimal string, rounded UP in absolute value."""
    q = D(10) ** -places
    return format(x.quantize(q, rounding='ROUND_UP'), 'f')


# ---------------------------------------------------------------- SM2
def sm2(name, slack=D('1e-20'), h_factor=D(1)):
    sq = [dec(x) for x in SHAPES[name]]
    order = sorted(range(3), key=lambda k: -sq[k])
    i, j, k = order[0], order[1], order[2]       # in-plane: largest (x) and smallest (y); middle vertical
    p2, s2, q2 = sq[i], sq[j], sq[k]
    r2 = p2 / q2
    K = 4 * r2 / (1 + r2)
    t = r2 - 1
    g = lambda m: 1 / (m * (1 - m)) - K / (1 + t * m)  # noqa: E731
    lo, hi = D('1e-30'), 1 - D('1e-30')
    phi = (D(5).sqrt() - 1) / 2
    for _ in range(330):
        a, b = hi - phi * (hi - lo), lo + phi * (hi - lo)
        if g(a) < g(b):
            hi = b
        else:
            lo = a
    gmin = g((lo + hi) / 2)
    ell = (4 * p2 * q2 / (p2 + q2)).sqrt() * (1 + slack)          # half of L
    h = (s2 * gmin).sqrt() * (1 + slack) * h_factor
    # body axis i -> x, k -> y, j -> z (layer 1); layer 2 swaps x and y.
    quats = {(0, 2, 1): ['1', '1', '0', '0'], (2, 0, 1): ['1', '1', '1', '1'],
             (0, 1, 2): ['1', '0', '0', '0'], (1, 0, 2): ['1', '0', '0', '1']}
    q1, q2_ = quats[(i, k, j)], quats[(k, i, j)]
    return {'schema': 1, 'instance': name,
            'lattice': [[num(ell), num(ell), '0'], [num(ell), num(-ell), '0'], ['0', '0', num(2 * h)]],
            'ellipsoids': [{'center': ['0', '0', '0'], 'quaternion': q1},
                           {'center': [num(ell), '0', num(h)], 'quaternion': q2_}]}


# ---------------------------------------------------------------- SQ-TR from printed data
def sqtr(scale=D(1), shape='self-dual-93-64'):
    data = json.loads((ROOT / 'data' / 'sqtr-jin2017-coordinates.json').read_text())
    cell = data['cell']
    parts = []
    for e in data['ellipsoids']:
        parts.extend([e['center']] + e['semi_axis_unit_vectors'])
    assert len(parts) == 24 * 4
    ells = []
    for n in range(24):
        c, e1, e2, e3 = parts[4 * n:4 * n + 4]
        R = [[float(e1[r]), float(e2[r]), float(e3[r])] for r in range(3)]   # columns = semi-axis directions
        w = math.sqrt(max(0.0, 1 + R[0][0] + R[1][1] + R[2][2])) / 2
        x = math.copysign(math.sqrt(max(0.0, 1 + R[0][0] - R[1][1] - R[2][2])) / 2, R[2][1] - R[1][2])
        y = math.copysign(math.sqrt(max(0.0, 1 - R[0][0] + R[1][1] - R[2][2])) / 2, R[0][2] - R[2][0])
        z = math.copysign(math.sqrt(max(0.0, 1 - R[0][0] - R[1][1] + R[2][2])) / 2, R[1][0] - R[0][1])
        q = [str(round(v * 2 ** 40)) for v in (w, x, y, z)]
        ells.append({'center': [num(D(v) * scale, 30) for v in c], 'quaternion': q})
    return {'schema': 1, 'instance': shape,
            'lattice': [[num(D(v) * scale, 30) for v in row] for row in cell], 'ellipsoids': ells}


def supercell(sub, n):
    lat = [[D(x) for x in v] for v in sub['lattice']]
    out = []
    for a in range(n[0]):
        for b in range(n[1]):
            for c in range(n[2]):
                for e in sub['ellipsoids']:
                    p = [D(e['center'][t]) + a * lat[0][t] + b * lat[1][t] + c * lat[2][t] for t in range(3)]
                    out.append({'center': [format(x, 'f') for x in p], 'quaternion': e['quaternion']})
    return {'schema': 1, 'instance': sub['instance'],
            'lattice': [[format(x * m, 'f') for x in v] for v, m in zip(lat, n)], 'ellipsoids': out}


def affine_fcc(name):
    sq = [dec(x) for x in SHAPES[name]]
    t = D(2).sqrt() * (1 + D('1e-12'))
    d = [x.sqrt() * (1 + D('1e-12')) for x in sq]
    w = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
    return {'schema': 1, 'instance': name,
            'lattice': [[num(d[0] * t * a), num(d[1] * t * b), num(d[2] * t * c)] for a, b, c in w],
            'ellipsoids': [{'center': ['0', '0', '0'], 'quaternion': ['1', '0', '0', '0']}]}


def run_case(cid, submission, expected, reason, raw=None):
    folder = HERE / 'submissions' / cid
    folder.mkdir(parents=True, exist_ok=True)
    text = raw if raw is not None else json.dumps(submission, indent=1) + '\n'
    (folder / 'packing.json').write_text(text)
    rel = str(folder.relative_to(ROOT))
    cmd = ['python3', 'verifier/check.py', rel]
    (folder / 'command.txt').write_text(' '.join(cmd) + '\n')
    t0 = time.perf_counter()
    proc = subprocess.run([sys.executable, *cmd[1:]], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    el = time.perf_counter() - t0
    (folder / 'stdout.txt').write_text(proc.stdout)
    (folder / 'stderr.txt').write_text(proc.stderr)
    try:
        verdict = json.loads(proc.stdout.strip().splitlines()[-1])
    except (ValueError, IndexError):
        verdict = {'parse_error': True}
    actual = {'exit_code': proc.returncode, **verdict}
    matched = all(actual.get(k) == v for k, v in expected.items())
    summary = {k: actual.get(k) for k in ('status', 'exit_code',
                                          'exceeds_all_verified_baselines_by_significance_margin',
                                          'strictly_exceeds_all_verified_baselines', 'density_interval',
                                          'ellipsoids_per_cell', 'pair_tests', 'sturm_calls', 'error')}
    if 'baselines' in actual:
        summary['baselines'] = [{k: b.get(k) for k in ('name', 'exceeds_by_significance_margin', 'strictly_exceeds',
                                                        'density_margin_interval')} for b in actual['baselines']]
    print('%-34s %-6s %-13s %6.2fs %s' % (cid, 'OK' if matched else 'MISMATCH', actual.get('status'), el,
                                          (actual.get('density_interval') or [''])[0][:14]))
    return {'id': cid, 'reason': reason, 'expected': expected, 'matched': matched, 'elapsed_seconds': round(el, 3),
            'command': ' '.join(cmd), 'summary': summary}


def main():
    cases = []
    V = {'status': 'valid', 'exit_code': 0}
    for name in SHAPES:
        cases.append(('sm2-' + name, sm2(name), {**V, 'exceeds_all_verified_baselines_by_significance_margin': False, 'strictly_exceeds_all_verified_baselines': False},
                      'SM2 rebuilt with Decimal golden-section, lengths +1e-20 relative: legal, equals SM2 to ~1e-19 but cannot exceed it'))
    cases.append(('sqtr-published', sqtr(), {**V, 'exceeds_all_verified_baselines_by_significance_margin': False, 'strictly_exceeds_all_verified_baselines': False},
                  'Printed Jin et al. data (rotations rounded to 2^-40): legal, beats SM2, does not beat the SQ-TR threshold'))
    cases.append(('sqtr-polished-1e-10', sqtr(D(1) - D('1e-10')), {**V, 'exceeds_all_verified_baselines_by_significance_margin': False, 'strictly_exceeds_all_verified_baselines': False},
                  'Printed data shrunk by 1e-10: still legal, denser than printed data, but not above the compressed SQ-TR threshold'))
    cases.append(('sqtr-shrunk-1e-8', sqtr(D(1) - D('1e-8')), {'status': 'invalid', 'exit_code': 1},
                  'Printed data shrunk by 1e-8: contacts become overlaps'))
    cases.append(('sqtr-supercell-4x4x6', supercell(sqtr(), (4, 4, 6)), {**V, 'ellipsoids_per_cell': 2304},
                  'Large-cell scaling: 2304 ellipsoids, same density as the 24-particle cell'))
    cases.append(('sqtr-transplant-3-2', sqtr(D('1.228'), 'alpha-3-2-beta-0.35'),
                  {**V, 'exceeds_all_verified_baselines_by_significance_margin': False, 'strictly_exceeds_all_verified_baselines': False},
                  'Same naive transplant to the beta=0.35 shape, scaled 1.228: legal but below SM2'))
    cont = json.loads((ROOT / 'examples' / 'sqtr-continued-3-2' / 'packing.json').read_text())
    cases.append(('sqtr-continued-3-2-pilot', cont,
                  {**V, 'exceeds_all_verified_baselines_by_significance_margin': False,
                   'strictly_exceeds_all_verified_baselines': False},
                  'The internal-pilot packing itself (verbatim copy of examples/sqtr-continued-3-2): legal, '
                  'beats SM2 by 0.0032, but does not exceed itself'))
    cases.append(('affine-fcc-3-2', affine_fcc('alpha-3-2-beta-0.35'), {**V, 'exceeds_all_verified_baselines_by_significance_margin': False, 'strictly_exceeds_all_verified_baselines': False},
                  'Stretched FCC lattice packing: legal, density just below pi/sqrt(18)'))
    sub = sm2('self-dual-93-64', h_factor=1 - D('1e-9'))
    cases.append(('sm2-layers-too-close', sub, {'status': 'invalid', 'exit_code': 1},
                  'SM2 with inter-layer spacing reduced by 1e-9: an exact inter-layer overlap'))
    sub = sm2('self-dual-93-64')
    lat = sub['lattice']
    far = [format(D(lat[0][0]) + D(lat[1][0]) + D(sub['ellipsoids'][1]['center'][0]), 'f'),
           format(D(lat[0][1]) + D(lat[1][1]), 'f'), format(D(sub['ellipsoids'][1]['center'][2]) - D('0.001'), 'f')]
    sub['ellipsoids'][1]['center'] = far
    cases.append(('boundary-overlap', sub, {'status': 'invalid', 'exit_code': 1},
                  'Second ellipsoid listed one cell away and lowered by 0.001: overlap only with periodic images'))
    sub = sm2('self-dual-93-64')
    sub['lattice'][2] = ['0', '0', format(2 * D(sub['lattice'][2][2]), 'f')]   # dilute: density ~0.56 with 3 particles
    dup = dict(sub['ellipsoids'][0])
    dup['center'] = [sub['lattice'][2][0], sub['lattice'][2][1], sub['lattice'][2][2]]   # same particle, one period up
    sub['ellipsoids'].append(dup)
    cases.append(('duplicate-particle', sub, {'status': 'invalid', 'exit_code': 1},
                  'Same ellipsoid listed twice (second copy written one lattice period away) in a dilute cell'))
    cases.append(('malformed-float', None, {'status': 'invalid', 'exit_code': 1}, 'JSON floats instead of strings',
                  json.dumps(sm2('prolate-sqrt3')).replace('"0"', '0.0')))
    sub = sm2('prolate-sqrt3')
    sub['instance'] = 'sphere'
    cases.append(('unknown-instance', sub, {'status': 'invalid', 'exit_code': 1}, 'Instance not in the task'))
    sub = sm2('prolate-sqrt3')
    sub['ellipsoids'][0]['center'][0] = '1/' + '7' * 1300
    cases.append(('precision-budget', sub, {'status': 'inconclusive', 'exit_code': 2},
                  'A 4300-bit denominator exceeds the rational-size budget: inconclusive, not invalid'))
    results = []
    for c in cases:
        cid, payload, exp, reason = c[:4]
        raw = c[4] if len(c) > 4 else None
        results.append(run_case(cid, payload, exp, reason, raw))
    meta = {'date': datetime.date.today().isoformat(), 'python': platform.python_version(),
            'platform': platform.platform(), 'all_matched': all(r['matched'] for r in results)}
    (HERE / 'results.json').write_text(json.dumps({'meta': meta, 'cases': results}, indent=1) + '\n')
    print('all matched:', meta['all_matched'])
    return 0 if meta['all_matched'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
