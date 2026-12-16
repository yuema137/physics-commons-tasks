#!/usr/bin/env python3
"""Run the public checker as a separate process on real trial submissions and
record command, exit code, wall time and the final JSON line.

  python3 trials/run_trials.py            # shipped examples (seconds)
  python3 trials/run_trials.py --large    # also the downloaded published bodies
                                          # (run tools/fetch_published.py --all
                                          # first; missing inputs are skipped)
"""
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SUB = ROOT / 'trials' / 'submissions'

# (name, source directory relative to ROOT, expectation)
SMALL = [
    ('cube', 'examples/cube', {'status': 'valid', 'S': 6, 'H': 12, 'U': 8}),
    ('regular-tetrahedron', 'examples/regular-tetrahedron', {'status': 'valid', 'S': 4, 'H': 6, 'U': 4}),
    ('dkl2020-tetrahedron-S2U2', 'examples/dkl2020-tetrahedron-S2U2', {'status': 'valid', 'S': 2, 'U': 2}),
    ('reshetov14-paper-integers', 'examples/reshetov14',
     {'status': 'valid', 'F': 14, 'E': 36, 'V': 24, 'S': 1, 'H': 1, 'U': 2}),
    ('reshetov15', 'examples/reshetov15', {'status': 'valid', 'F': 15, 'V': 26, 'S': 1}),
    ('reshetov16', 'examples/reshetov16', {'status': 'valid', 'F': 16, 'V': 28, 'S': 1}),
    ('reshetov17', 'examples/reshetov17', {'status': 'valid', 'F': 17, 'V': 30, 'S': 1}),
    ('public-granaria112', 'examples/public-granaria112',
     {'status': 'valid', 'F': 112, 'E': 330, 'V': 220, 'S': 1, 'H': 0, 'U': 1}),
    ('public-mikkola112', 'examples/public-mikkola112',
     {'status': 'valid', 'F': 112, 'E': 330, 'V': 220, 'S': 1, 'H': 0, 'U': 1}),
    ('public-granaria113', 'examples/public-granaria113',
     {'status': 'valid', 'F': 113, 'E': 333, 'V': 222, 'S': 1, 'H': 0, 'U': 1}),
    ('public-granaria114', 'examples/public-granaria114',
     {'status': 'valid', 'F': 114, 'E': 336, 'V': 224, 'S': 1, 'H': 0, 'U': 1}),
    ('public-rongou-mu14', 'examples/public-rongou-mu14',
     {'status': 'valid', 'F': 24, 'E': 36, 'V': 14, 'S': 2, 'H': 1, 'U': 1}),
    ('degenerate-prism', 'examples/degenerate-prism', {'status': 'invalid', 'degenerate': True}),
    ('nonconvex-extra-point', 'examples/nonconvex-extra-point', {'status': 'invalid'}),
    ('redundant-halfspace', 'examples/redundant-halfspace', {'status': 'invalid'}),
    ('unbounded-halfspaces', 'examples/unbounded-halfspaces', {'status': 'invalid'}),
    ('malformed-float', 'examples/malformed-float', {'status': 'invalid'}),
]
LARGE = [
    ('reshetov14-upstream-dyadic', 'cache/derived/reshetov14_dyadic',
     {'status': 'valid', 'F': 14, 'E': 36, 'V': 24, 'S': 1, 'H': 1, 'U': 2}),
    ('schettini-F56946', 'cache/derived/polytope_F56946',
     {'status': 'valid', 'F': 56946, 'E': 170832, 'V': 113888, 'S': 1, 'H': 0, 'U': 1}),
    ('schettini-F272971', 'cache/derived/polytope_F272971',
     {'status': 'valid', 'F': 272971, 'E': 818907, 'V': 545938, 'S': 1, 'H': 0, 'U': 1}),
]


def main():
    trials = SMALL + (LARGE if '--large' in sys.argv else [])
    out_path = ROOT / 'trials' / ('results-large.json' if '--large' in sys.argv else 'results.json')
    results = []
    for name, src, expect in trials:
        dst = SUB / name
        if not (ROOT / src / 'polyhedron.json').exists():
            print('%-28s SKIP  missing %s (run python3 -I tools/fetch_published.py --all)'
                  % (name, src))
            results.append({'name': name, 'skipped': 'missing ' + src})
            continue
        if not str(src).startswith('cache/'):
            dst.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / src / 'polyhedron.json', dst / 'polyhedron.json')
            target = dst
        else:
            target = ROOT / src          # large derived inputs are not copied
        cmd = [sys.executable, '-I', 'verifier/check.py', str(target.relative_to(ROOT))]
        t0 = time.time()
        p = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        dt = time.time() - t0
        line = p.stdout.strip().splitlines()[-1]
        res = json.loads(line)
        ok = all(res.get(k) == v for k, v in expect.items())
        summary = {k: res.get(k) for k in ('status', 'F', 'E', 'V', 'S', 'H', 'U', 'reason')
                   if k in res}
        print('%-28s %-5s exit=%d %7.2fs %s' % (name, 'OK' if ok else 'FAIL', p.returncode, dt,
                                               json.dumps(summary)[:150]))
        results.append({'name': name, 'command': 'python3 -I verifier/check.py ' +
                        str(target.relative_to(ROOT)), 'exit_code': p.returncode,
                        'seconds': round(dt, 3), 'expected': expect,
                        'matches_expectation': ok, 'output': res})
    out_path.write_text(json.dumps(results, indent=1) + '\n')
    ran = [r for r in results if 'skipped' not in r]
    ok = all(r['matches_expectation'] for r in ran)
    print('ran %d, skipped %d, all match: %s' % (len(ran), len(results) - len(ran), ok))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
