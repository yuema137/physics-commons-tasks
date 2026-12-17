"""Assemble verifier/baselines.json from reconstructed stacks; every entry is re-verified here.

Usage: python3 -I tools/make_baselines.py   (run from the task directory)
"""
import json, sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'verifier'))
import check  # noqa: E402

approx = json.load(open(ROOT / 'reconstruction/pz_figures_approx.json'))
entries = []


def verified_overhang(path):
    n, blocks, forces = check.read_submission(path)
    res = check.evaluate(n, blocks, forces)
    assert res['valid'], path
    return n, Q(res['overhang'])


HALF = Q(5, 10**6)
for key, rec in approx.items():
    p = ROOT / f'reconstruction/pz-n{key}/stack.json'
    n, ov = verified_overhang(p)
    printed = rec['printed_overhang']
    if n in (2, 3):
        lo = hi = Q(printed)
    else:
        lo, hi = Q(printed) - HALF, Q(printed) + HALF
        assert lo <= ov <= hi, (n, float(ov))
    fig = rec['figure_file'].replace('06-0595', '').replace('.pdf', '')
    entries.append({'id': f'pz2009-n{n}', 'n': n, 'published_value': printed,
                    'comparison_interval': [str(lo), str(hi)],
                    'reconstructed_exact': str(ov),
                    'reconstruction': f'reconstruction/pz-n{n}/stack.json',
                    'source': f'Paterson & Zwick, Amer. Math. Monthly 116 (2009) 19-44, {fig} '
                              '(arXiv:0710.2357 figure source); numerically optimal, no proof'})
n, ov = verified_overhang(ROOT / 'reconstruction/vase95/stack.json')
assert ov == 4
entries.append({'id': 'pz2009-vase95', 'n': n, 'published_value': '4',
                'comparison_interval': ['4', '4'], 'reconstructed_exact': '4',
                'reconstruction': 'reconstruction/vase95/stack.json',
                'source': 'Paterson & Zwick 2009, Fig. 20 (95-block symmetric brick-wall stack)'})
for d in range(2, 12):
    n, ov = verified_overhang(ROOT / f'reconstruction/parabolic-d{d}/stack.json')
    assert ov == Q(d, 2) and n == d * (d - 1) * (2 * d - 1) // 3 + 1
    entries.append({'id': f'pz2009-parabolic-d{d}', 'n': n, 'published_value': str(Q(d, 2)),
                    'comparison_interval': [str(Q(d, 2))] * 2, 'reconstructed_exact': str(ov),
                    'reconstruction': f'reconstruction/parabolic-d{d}/stack.json',
                    'source': 'Paterson & Zwick 2009, Sec. 4, Thm 4.3 (parabolic d-stack)'})
for e in entries:
    e['type'] = 'published'
INTERNAL = ['internal-pilot-n100', 'internal-pilot-d18']
# Success thresholds (exact). n=100: 1% above the certified pilot value.
# n=1000: 48/5 = 9.6, about 3.1% above the pilot. The pilot leaves 96 of 1000 blocks idle, and
# routine search already found balanced reach-9.5 walls with 1006-1028 blocks (docs/pilot-searches.md).
TARGET = {'internal-pilot-n100': lambda v: v * Q(101, 100), 'internal-pilot-d18': lambda v: Q(48, 5)}
for name in INTERNAL:
    path = ROOT / f'reconstruction/{name}/stack.json'
    n, ov = verified_overhang(path)
    entries.append({'id': name, 'type': 'internal_pilot', 'n': n,
                    'published_value': None,
                    'comparison_interval': [str(ov), str(ov)],
                    'reconstructed_exact': str(ov),
                    'reconstruction': f'reconstruction/{name}/stack.json',
                    'success_threshold': str(TARGET[name](ov)),
                    'source': json.loads(path.read_text())['comment']})
entries.sort(key=lambda e: (e['n'], e['id']))
doc = {'coverage_max_n': 1000,
       'coverage_note': ('Published unloaded stacks with at most 1000 blocks (reconstructed) and '
                         'internal pilot stacks (Internal, not a published record), all verified. A stack with n blocks is compared with every entry having '
                         'at most n blocks (spare blocks can lie on the table). The next parabolic '
                         'stack (d=12) needs 1013 blocks, so comparisons are not made for n > 1000.'),
       'baselines': entries}
(ROOT / 'verifier/baselines.json').write_text(json.dumps(doc, indent=1) + '\n')
print(len(entries), 'entries')
