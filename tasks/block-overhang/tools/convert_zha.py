"""Convert the Zha-Zhuang-Chang repository file data/rational_stacks.json (untrusted data) to stack.json files.

Usage: python3 -I tools/convert_zha.py RATIONAL_STACKS_JSON OUTDIR
Their convention: X = block centre, layer 1 = bottom row, table edge at x = 0.
Ours: x = left end = X - 1/2, level = layer - 1. Their contact forces are single
resultants, so we do not copy them; balance is re-decided by our verifier.
"""
import json, os, sys
from fractions import Fraction as Q

src, out = sys.argv[1], sys.argv[2]
data = json.load(open(src))
for key, rec in data.items():
    blocks = sorted(rec['blocks'], key=lambda b: b['id'])
    doc = {'schema': 1, 'n': rec['N'],
           'comment': f'Zha-Zhuang-Chang (arXiv:2611.37113) single-root witness N={rec["N"]}, '
                      f'their exact overhang {rec["overhang_frac"]}',
           'blocks': [[str(Q(b['X']) - Q(1, 2)), int(b['layer']) - 1] for b in blocks]}
    d = os.path.join(out, f'zha-n{rec["N"]}')
    os.makedirs(d, exist_ok=True)
    json.dump(doc, open(os.path.join(d, 'stack.json'), 'w'), indent=1)
    print(key, rec['overhang_frac'])
