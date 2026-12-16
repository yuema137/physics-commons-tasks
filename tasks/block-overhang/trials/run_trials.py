#!/usr/bin/env python3
"""Write complete trial submissions and run the public checker on each as a subprocess.

Usage (from the task directory): python3 trials/run_trials.py
Writes trials/submissions/<name>/stack.json and trials/results.json.
"""
import json
import subprocess
import sys
import time
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUB = ROOT / 'trials' / 'submissions'


def load(path):
    return json.loads((ROOT / path).read_text())


def write(name, doc=None, raw=None):
    d = SUB / name
    d.mkdir(parents=True, exist_ok=True)
    (d / 'stack.json').write_text(raw if raw is not None else json.dumps(doc, indent=1) + '\n')
    return d


def harmonic(n):
    # top block (i = 1) ends at sum_{k=1}^{n} 1/(2k); block i from the top ends at sum_{k=i}^{n} 1/(2k)
    blocks = []
    for level in range(n):
        i = n - level
        right = sum((Q(1, 2 * k) for k in range(i, n + 1)), Q(0))
        blocks.append([str(right - 1), level])
    return {'schema': 1, 'n': n, 'comment': 'classical harmonic stack', 'blocks': blocks}


def trials():
    pz20 = load('examples/published-pz-n20/stack.json')
    pz30 = load('examples/published-pz-n30/stack.json')
    T = []
    T.append(('published-pz-n20', write('published-pz-n20', pz20), ['--expect-n', '20'], 'valid'))
    T.append(('published-pz-n30', write('published-pz-n30', pz30), ['--expect-n', '30'], 'valid'))
    T.append(('published-vase95-n100', write('published-vase95-n100',
              load('examples/published-vase95-n100/stack.json')), ['--expect-n', '100'], 'valid'))
    T.append(('published-parabolic11-n1000', write('published-parabolic11-n1000',
              load('examples/published-parabolic11-n1000/stack.json')), ['--expect-n', '1000'], 'valid'))
    T.append(('internal-pilot-n100', write('internal-pilot-n100',
              load('examples/internal-pilot-n100/stack.json')), ['--expect-n', '100'], 'valid'))
    T.append(('internal-pilot-n1000', write('internal-pilot-n1000',
              load('examples/internal-pilot-n1000/stack.json')), ['--expect-n', '1000'], 'valid'))
    nof = {k: v for k, v in pz20.items() if k != 'forces'}
    T.append(('pz-n20-no-forces-simplex', write('pz-n20-no-forces-simplex', nof),
              ['--expect-n', '20'], 'valid'))
    T.append(('harmonic-n20', write('harmonic-n20', harmonic(20)), ['--expect-n', '20'], 'valid'))
    zha = load('reconstruction/zha/zha-n16/stack.json')
    T.append(('zha-single-root-n16', write('zha-single-root-n16', zha), [], 'valid'))
    pz19 = load('reconstruction/pz-n19/stack.json')
    multi = dict(pz19, n=20, comment='P-Z 19-block stack plus one block lying on the table (two roots)')
    multi['blocks'] = pz19['blocks'] + [['-50', 0]]
    multi['forces'] = pz19['forces'] + [[19, 'table', '1/2', '1/2']]
    T.append(('multiroot-pz19-plus-table-block', write('multiroot-pz19-plus-table-block', multi),
              ['--expect-n', '20'], 'valid'))
    T.append(('inverted-2-triangle', write('inverted-2-triangle', {
        'schema': 1, 'n': 3, 'blocks': [['-1/2', 0], ['-1', 1], ['0', 1]]}), [], 'valid'))
    # ---- negative controls
    T.append(('inverted-3-triangle-unbalanced', write('inverted-3-triangle-unbalanced', {
        'schema': 1, 'n': 6, 'blocks': [['-1/2', 0], ['-1', 1], ['0', 1],
                                        ['-3/2', 2], ['-1/2', 2], ['1/2', 2]]}), [], 'invalid'))
    push = json.loads(json.dumps(nof))
    xs = [Q(b[0]) for b in push['blocks']]
    p = max(range(len(xs)), key=lambda i: xs[i])
    push['blocks'][p][0] = str(xs[p] + Q(1, 10**6))
    push['comment'] = 'P-Z n=20 reconstruction with the principal block pushed 1e-6 further out'
    T.append(('pz-n20-principal-pushed-out', write('pz-n20-principal-pushed-out', push),
              ['--expect-n', '20'], 'invalid'))
    stale = json.loads(json.dumps(pz20))
    stale['blocks'][p][0] = str(xs[p] + Q(1, 10**6))
    T.append(('pz-n20-pushed-out-with-old-forces', write('pz-n20-pushed-out-with-old-forces', stale),
              ['--expect-n', '20'], 'invalid'))
    over = json.loads(json.dumps(nof))
    lv = [b[1] for b in over['blocks']]
    i, j = next((i, j) for i in range(20) for j in range(i + 1, 20) if lv[i] == lv[j])
    over['blocks'][j][0] = str(Q(over['blocks'][i][0]) + Q(1, 2))
    T.append(('overlapping-blocks', write('overlapping-blocks', over), [], 'invalid'))
    T.append(('block-floating-beyond-table', write('block-floating-beyond-table', {
        'schema': 1, 'n': 2, 'blocks': [['-1/2', 0], ['1/2', 0]]}), [], 'invalid'))
    T.append(('block-floating-in-air', write('block-floating-in-air', {
        'schema': 1, 'n': 2, 'blocks': [['-1/2', 0], ['-1/2', 2]]}), [], 'invalid'))
    T.append(('wrong-n-for-instance', write('wrong-n-for-instance', pz20), ['--expect-n', '30'], 'invalid'))
    T.append(('n-field-mismatch', write('n-field-mismatch', dict(pz20, n=21)), [], 'invalid'))
    T.append(('malformed-float-numbers', write('malformed-float-numbers', raw=
              '{"schema": 1, "n": 1, "blocks": [[-0.5, 0]]}'), [], 'invalid'))
    T.append(('malformed-json', write('malformed-json', raw='{"schema": 1, "n": 1, "blocks": [['), [], 'invalid'))
    bad = json.loads(json.dumps(pz20))
    bad['forces'][0][2] = str(Q(bad['forces'][0][2]) + Q(1, 10**9))
    T.append(('tampered-force-certificate', write('tampered-force-certificate', bad), [], 'invalid'))
    neg = {'schema': 1, 'n': 2, 'blocks': [['-3/4', 0], ['-1/4', 1]],
           'forces': [[0, 'table', '-1', '3'], [1, 0, '0', '1']]}
    T.append(('negative-force', write('negative-force', neg), [], 'invalid'))
    big = load('examples/published-parabolic11-n1000/stack.json')
    big.pop('forces')
    T.append(('n1000-without-forces', write('n1000-without-forces', big), [], 'inconclusive'))
    return T


def main():
    results = []
    for name, d, extra, expected in trials():
        cmd = [sys.executable, 'verifier/check.py', str(d.relative_to(ROOT))] + extra
        t0 = time.time()
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        dt = time.time() - t0
        out = json.loads(proc.stdout.strip().splitlines()[-1])
        ok = out['status'] == expected
        results.append({'name': name, 'command': ' '.join(['python3'] + cmd[1:]), 'expected': expected,
                        'status': out['status'], 'returncode': proc.returncode,
                        'matches_expectation': ok, 'seconds': round(dt, 2), 'output': out})
        summary = out.get('overhang', out.get('error', ''))
        print(f'{"OK  " if ok else "FAIL"} {name}: {out["status"]} rc={proc.returncode} '
              f'{dt:.1f}s {summary} beats={out.get("beats_best_verified_baseline")}', flush=True)
    (ROOT / 'trials' / 'results.json').write_text(json.dumps(results, indent=1) + '\n')
    return 0 if all(r['matches_expectation'] for r in results) else 1


if __name__ == '__main__':
    raise SystemExit(main())
