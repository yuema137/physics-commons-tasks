"""Read block rectangles from the Paterson-Zwick figure PDFs (arXiv:0710.2357 source).

Usage: python3 -I tools/extract_pz_figures.py SOURCE_DIR OUT.json
Writes approximate (floating) block positions in block-length units: left end x
measured from the table edge, integer level, and the printed overhang label.
The PDFs are parsed as data only.
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pdf_blocks import parse

FIGS = {**{n: f'06-0595Fig3-{n-1}.pdf' for n in range(2, 11)},
        **{n: f'06-0595Fig4-{n-10}.pdf' for n in range(11, 20)},
        20: '06-0595Fig5-1.pdf', 30: '06-0595Fig5-2.pdf'}

def extract(path):
    rects, texts = parse(path)
    table = [r for r in rects if r[4] == 1.0]
    blocks = [r for r in rects if r[4] != 1.0]
    assert len(table) == 1, path
    tx, ty, tw, th, _ = table[0]
    edge = tx + tw
    top_of_table = max(ty, ty + th)
    width = sum(abs(r[2]) for r in blocks) / len(blocks)
    height = sum(abs(r[3]) for r in blocks) / len(blocks)
    out = []
    for x, y, w, h, g in blocks:
        bottom = min(y, y + h)
        level = round((bottom - top_of_table) / height)
        assert abs((bottom - top_of_table) / height - level) < 0.02, (path, bottom)
        out.append({'x': (x - edge) / width, 'level': level,
                    'role': 'support' if abs(g - 0.75) < 1e-6 else 'balancing'})
    lab = texts[texts.index('overhang') + 2]
    nlab = int(texts[texts.index('blocks') + 2])
    return {'n': nlab, 'printed_overhang': lab, 'unit_pt': width, 'blocks': out,
            'figure_overhang_estimate': 1 + max(b['x'] for b in out)}

if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    res = {}
    for n, f in FIGS.items():
        r = extract(os.path.join(src, f)); r['figure_file'] = f
        assert r['n'] == n == len(r['blocks']), (n, r['n'], len(r['blocks']))
        res[str(n)] = r
        print(n, r['printed_overhang'], round(r['figure_overhang_estimate'], 6), 'roots=',
              sum(1 for b in r['blocks'] if b['level'] == 0))
    json.dump(res, open(dst, 'w'), indent=1)
