"""Build exact brick-wall stacks: the P-Z 95-block vase (read from Fig. 20) and parabolic d-stacks.

Usage:
  python3 -I tools/build_brickwall.py vase95 FIG20.pdf OUT.json [pad_to_n]
  python3 -I tools/build_brickwall.py parabolic D OUT.json [pad_to_n]
Positions are exact multiples of 1/2. Padding blocks are laid on the table far to the left
(level 0, x = -100, -101.5, ...), where they touch nothing but the table.
"""
import json, os, sys
from fractions import Fraction as Q
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def vase95(fig):
    from pdf_paths import boxes
    b = boxes(fig)
    table = [t for t in b if t[4] > 0.9]
    assert len(table) == 1
    edge = table[0][2]
    top = table[0][3]
    blocks = [t for t in b if t[4] <= 0.9]
    w = sum(t[2] - t[0] for t in blocks) / len(blocks)
    h = sum(t[3] - t[1] for t in blocks) / len(blocks)
    out = []
    for x0, y0, x1, y1, g in blocks:
        x = (x0 - edge) / w
        xr = Q(round(2 * x), 2)
        assert abs(float(xr) - x) < 0.01, x
        lev = round((y0 - top) / h)
        assert abs((y0 - top) / h - lev) < 0.05
        out.append((xr, lev))
    return out, 'Paterson-Zwick (2009) Fig. 20: 95-block symmetric brick-wall stack, overhang 4'


def parabolic(d):
    """P-Z Sec. 5: a d-slab on a (d-1)-slab on ... on a 2-slab on a single block."""
    out = [(Q(-1, 2), 0)]
    level = 1
    for r in range(2, d + 1):
        for k in range(2 * r - 3):
            width = r if k % 2 == 0 else r - 1
            for j in range(width):
                out.append((Q(-width, 2) + j, level))
            level += 1
    assert len(out) == d * (d - 1) * (2 * d - 1) // 3 + 1
    return out, f'Paterson-Zwick (2009) Sec. 5 parabolic {d}-stack ({len(out)} blocks, overhang {Q(d, 2)})'


if __name__ == '__main__':
    kind = sys.argv[1]
    if kind == 'vase95':
        blocks, comment = vase95(sys.argv[2]); out = sys.argv[3]; rest = sys.argv[4:]
    else:
        blocks, comment = parabolic(int(sys.argv[2])); out = sys.argv[3]; rest = sys.argv[4:]
    if rest:
        target = int(rest[0])
        k = 0
        while len(blocks) < target:
            blocks.append((Q(-200) - Q(3, 2) * k, 0)); k += 1
        comment += f'; padded to n={target} with blocks lying on the table far to the left'
    doc = {'schema': 1, 'n': len(blocks), 'comment': comment,
           'blocks': [[str(x), l] for x, l in blocks]}
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(json.dumps(doc, indent=1) + '\n')
    print(len(blocks), 'overhang', max(x for x, _ in blocks) + 1)
