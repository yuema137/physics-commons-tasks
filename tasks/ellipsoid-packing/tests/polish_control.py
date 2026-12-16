#!/usr/bin/env python3
"""Control: how far can a trivial polish of the published SQ-TR packing exceed the threshold?

Starting from examples/sqtr-compressed-93-64 (the verified SQ-TR threshold
packing), compress the centres and cell separately along x, y and z (each by
the smallest factor, found by bisection, at which the exact checker still
accepts), two rounds. No particle moves relative to its neighbours except
through these three scalings. Writes tests/polish-control.json.
Run from the task directory:  python3 tests/polish_control.py
"""
import json
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from verifier.check import read_submission, evaluate, Overlap  # noqa: E402


def scaled(lat, ells, ax, s):
    return ([[x * (s if t == ax else 1) for t, x in enumerate(v)] for v in lat],
            [([x * (s if t == ax else 1) for t, x in enumerate(c)], q) for c, q in ells])


def main():
    name, lat, ells = read_submission(ROOT / 'examples' / 'sqtr-compressed-93-64')
    steps = []
    for rnd in range(2):
        for ax in range(3):
            lo, hi = Q(1) - Q(1, 10 ** 7), Q(1)
            for _ in range(40):
                mid = (lo + hi) / 2
                try:
                    evaluate(name, *scaled(lat, ells, ax, mid))
                    hi = mid
                except Overlap:
                    lo = mid
            lat, ells = scaled(lat, ells, ax, hi)
            steps.append({'round': rnd, 'axis': 'xyz'[ax], 'scale': str(hi), 'one_minus_scale': float(1 - hi)})
    r = evaluate(name, lat, ells)
    out = {'steps': steps, 'density_interval': r['density_interval'],
           'exceeds_all_verified_baselines_by_significance_margin (primary)':
               r['exceeds_all_verified_baselines_by_significance_margin'],
           'significance_margin': r['significance_margin'],
           'strictly_exceeds_all_verified_baselines (secondary)': r['strictly_exceeds_all_verified_baselines'],
           'sqtr_comparison': r['baselines'][1]}
    (ROOT / 'tests' / 'polish-control.json').write_text(json.dumps(out, indent=1) + '\n')
    print(json.dumps(out, indent=1))


if __name__ == '__main__':
    main()
