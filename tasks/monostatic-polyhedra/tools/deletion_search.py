#!/usr/bin/env python3
"""Internal pilot: face-deletion search (disclosed in task.md and docs/literature.md).

Starting from a valid half-space body with (S,H,U) = (1,0,1), delete
half-spaces and re-run the exact checker. Every single deletion is tried
at each level. If any result is a valid (1,0,1) body, the best ones (fewest
faces, then the larger primary margin is not used: ties are kept up to
--beam bodies) are expanded again. The search stops when no single
deletion works; it then optionally tries every pair of deletions on the
final bodies.

usage: python3 tools/deletion_search.py START.json [START2.json ...]
       [--beam N] [--pairs] [--out DIR]
"""
import argparse
import itertools
import json
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from verifier import check  # noqa: E402


def classify(rows):
    with tempfile.TemporaryDirectory() as d:
        Path(d, 'polyhedron.json').write_text(json.dumps({'schema': 1, 'halfspaces': rows}))
        try:
            r = check.check(d)
            return ('valid', r['F'], (r['S'], r['H'], r['U']))
        except check.Degenerate:
            return ('degenerate', None, None)
        except check.Invalid as exc:
            return ('invalid', None, str(exc)[:40])
        except check.ResourceLimit:
            return ('inconclusive', None, None)


def key(rows):
    return tuple(sorted(tuple(r) for r in rows))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('starts', nargs='+')
    ap.add_argument('--beam', type=int, default=8)
    ap.add_argument('--pairs', action='store_true')
    ap.add_argument('--out', default=None)
    args = ap.parse_args()
    t0 = time.time()
    level = []
    for s in args.starts:
        rows = json.loads(Path(s).read_text())['halfspaces']
        res = classify(rows)
        print('start %s: %s' % (s, res))
        if res[0] != 'valid' or res[2] != (1, 0, 1):
            raise SystemExit('start body is not a valid (1,0,1) body')
        level.append(rows)
    seen = {key(r) for r in level}
    stats = []
    best = level
    while True:
        found = []
        tried = 0
        tally = {}
        for rows in level:
            for i in range(len(rows)):
                new = rows[:i] + rows[i + 1:]
                k = key(new)
                if k in seen:
                    continue
                seen.add(k)
                tried += 1
                res = classify(new)
                lab = res[0] if res[0] != 'valid' else 'valid%s' % (res[2],)
                tally[lab] = tally.get(lab, 0) + 1
                if res[0] == 'valid' and res[2] == (1, 0, 1):
                    found.append(new)
        F = len(level[0]) - 1
        stats.append({'F_tried': F, 'single_deletions_tried': tried, 'outcomes': tally,
                      'valid_101': len(found)})
        print('F=%d: tried %d single deletions -> %s (%.1fs)' % (F, tried, tally, time.time() - t0))
        if not found:
            break
        level = found[:args.beam]
        best = level
    pair_stats = None
    if args.pairs:
        tally = {}
        hits = []
        tried = 0
        for rows in best:
            for i, j in itertools.combinations(range(len(rows)), 2):
                new = [r for t, r in enumerate(rows) if t not in (i, j)]
                tried += 1
                res = classify(new)
                lab = res[0] if res[0] != 'valid' else 'valid%s' % (res[2],)
                tally[lab] = tally.get(lab, 0) + 1
                if res[0] == 'valid' and res[2] == (1, 0, 1):
                    hits.append(new)
        pair_stats = {'F_tried': len(best[0]) - 2, 'pair_deletions_tried': tried,
                      'outcomes': tally, 'valid_101': len(hits)}
        print('pairs on F=%d: tried %d -> %s (%.1fs)' % (len(best[0]), tried, tally,
                                                        time.time() - t0))
    summary = {'best_F': len(best[0]), 'levels': stats, 'pairs': pair_stats,
               'seconds': round(time.time() - t0, 1)}
    if args.out:
        out = Path(args.out)
        out.mkdir(parents=True, exist_ok=True)
        (out / 'summary.json').write_text(json.dumps(summary, indent=1) + '\n')
        if len(best[0]) < len(json.loads(Path(args.starts[0]).read_text())['halfspaces']):
            (out / 'polyhedron.json').write_text(json.dumps({'schema': 1, 'halfspaces': best[0]}))
    print(json.dumps(summary))


if __name__ == '__main__':
    main()
