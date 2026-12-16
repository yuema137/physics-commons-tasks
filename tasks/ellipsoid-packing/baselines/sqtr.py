#!/usr/bin/env python3
"""Reconstruct the published SQ-TR packing (Jin et al. 2017) as an exact rational packing.

Input: data/sqtr-jin2017-coordinates.json, our verbatim transcription of the
Supplementary Data block printed in arXiv:1608.07697v1. The arXiv PDF is not
redistributed. To re-create the JSON from the source (untrusted data, parsed as
plain numbers, never executed):
    DL=$(mktemp -d) && curl -L -o $DL/jin2017.pdf https://arxiv.org/e-print/1608.07697
    shasum -a 256 $DL/jin2017.pdf   # expect 2bd3dce1...83bf0dd (data/SOURCES.md)
    pdftotext -layout $DL/jin2017.pdf $DL/jin2017.txt
    python3 -I baselines/sqtr.py --extract $DL/jin2017.txt

Procedure (no optimisation, no new packing search):
1. Parse the 24 centres, the cell (a cuboid) and the three semi-axis unit
   vectors of each ellipsoid exactly as printed (decimal -> exact rational).
2. Convert each printed orthonormal frame to a quaternion in floating point
   and round it to an integer quaternion with entries ~2^K; this gives an exact
   rational rotation within ~2^-K of the printed frame.
3. Use the instance shape exactly (a^2,b^2,c^2) = (93/64, 1, 64/93); the printed
   semi-axes are its 16-digit decimal values.
4. Scale cell and centres by the smallest factor 1+eps on a fixed grid of eps
   values for which the exact checker accepts the packing. The density loss is
   ~3 eps.
"""
import math
import re
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


COORDS = ROOT / 'data' / 'sqtr-jin2017-coordinates.json'


def parse(path=COORDS):
    """Return (n, semi, cell, parts). Accepts our derived JSON coordinate file
    (default) or the pdftotext output of the re-downloaded arXiv PDF."""
    path = Path(path)
    if path.suffix == '.json':
        import json
        d = json.loads(path.read_text())
        return (d['particles'], d['semi_axes'], d['cell'],
                [(e['center'], e['semi_axis_unit_vectors']) for e in d['ellipsoids']])
    return parse_text(path)


def write_coordinates(text_path, out=COORDS):
    """Re-create data/sqtr-jin2017-coordinates.json from the pdftotext output."""
    import json
    n, semi, cell, parts = parse_text(text_path)
    d = {'description': 'SQ-TR packing of self-dual ellipsoids at alpha=93/64 (24 particles), '
                        'transcribed verbatim (decimal strings as printed) from the Supplementary Data of '
                        'W. Jin, Y. Jiao, L. Liu, Y. Yuan, S. Li, arXiv:1608.07697v1 '
                        '(Phys. Rev. E 95, 033003 (2017)). Extracted by baselines/sqtr.py write_coordinates(); '
                        'see data/SOURCES.md.',
         'particles': n, 'semi_axes': semi, 'cell': cell,
         'ellipsoids': [{'center': c, 'semi_axis_unit_vectors': a} for c, a in parts]}
    Path(out).write_text(json.dumps(d, indent=1) + '\n')


def parse_text(text_path):
    lines = Path(text_path).read_text().splitlines()
    start = next(i for i, l in enumerate(lines) if l.strip() == 'Supplementary Data')
    k = next(i for i in range(start, len(lines)) if lines[i].strip() == '24')
    number = re.compile(r'-?\d+(?:\.\d+)?')
    vals = ['24']
    for line in lines[k + 1:]:
        toks = line.split()
        if len(toks) == 3 and all(number.fullmatch(t) for t in toks):
            vals.extend(toks)
        elif toks and not (len(toks) == 1 and toks[0].isdigit()):
            raise ValueError('Unexpected line in data block: %r' % line)
    n = int(vals[0])
    pos = 1
    semi = vals[pos:pos + 3]; pos += 3
    cell = [vals[pos:pos + 3], vals[pos + 3:pos + 6], vals[pos + 6:pos + 9]]; pos += 9
    parts = []
    for _ in range(n):
        c = vals[pos:pos + 3]
        axes = [vals[pos + 3:pos + 6], vals[pos + 6:pos + 9], vals[pos + 9:pos + 12]]
        pos += 12
        parts.append((c, axes))
    assert pos == len(vals), (pos, len(vals))
    return n, semi, cell, parts


def quaternion_from_matrix(R):
    tr = R[0][0] + R[1][1] + R[2][2]
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2
        return [0.25 * s, (R[2][1] - R[1][2]) / s, (R[0][2] - R[2][0]) / s, (R[1][0] - R[0][1]) / s]
    if R[0][0] > R[1][1] and R[0][0] > R[2][2]:
        s = math.sqrt(1.0 + R[0][0] - R[1][1] - R[2][2]) * 2
        return [(R[2][1] - R[1][2]) / s, 0.25 * s, (R[0][1] + R[1][0]) / s, (R[0][2] + R[2][0]) / s]
    if R[1][1] > R[2][2]:
        s = math.sqrt(1.0 + R[1][1] - R[0][0] - R[2][2]) * 2
        return [(R[0][2] - R[2][0]) / s, (R[0][1] + R[1][0]) / s, 0.25 * s, (R[1][2] + R[2][1]) / s]
    s = math.sqrt(1.0 + R[2][2] - R[0][0] - R[1][1]) * 2
    return [(R[1][0] - R[0][1]) / s, (R[0][2] + R[2][0]) / s, (R[1][2] + R[2][1]) / s, 0.25 * s]


def frames_report(parts):
    worst_orth = 0.0
    dets = []
    for _, axes in parts:
        e = [[float(x) for x in v] for v in axes]
        for i in range(3):
            for j in range(3):
                d = sum(e[i][t] * e[j][t] for t in range(3)) - (1.0 if i == j else 0.0)
                worst_orth = max(worst_orth, abs(d))
        det = (e[0][0] * (e[1][1] * e[2][2] - e[1][2] * e[2][1]) - e[0][1] * (e[1][0] * e[2][2] - e[1][2] * e[2][0])
               + e[0][2] * (e[1][0] * e[2][1] - e[1][1] * e[2][0]))
        dets.append(det)
    return worst_orth, dets


def rational_packing(parsed, K=40, scale=Q(1)):
    n, semi, cell, parts = parsed
    lattice = [[Q(x) * scale for x in v] for v in cell]
    ells = []
    for c, axes in parts:
        e = [[float(x) for x in v] for v in axes]
        det = (e[0][0] * (e[1][1] * e[2][2] - e[1][2] * e[2][1]) - e[0][1] * (e[1][0] * e[2][2] - e[1][2] * e[2][0])
               + e[0][2] * (e[1][0] * e[2][1] - e[1][1] * e[2][0]))
        if det < 0:          # an ellipsoid is centrally symmetric: flip the c-axis
            e[2] = [-x for x in e[2]]
        R = [[e[j][i] for j in range(3)] for i in range(3)]   # columns = semi-axis directions
        qf = quaternion_from_matrix(R)
        q = [Q(round(x * (1 << K))) for x in qf]
        ells.append(([Q(x) * scale for x in c], q))
    return lattice, ells


def max_frame_error(parsed, K=40):
    from verifier.check import rotation
    _, _, _, parts = parsed
    lat, ells = rational_packing(parsed, K)
    worst = 0.0
    for (_, axes), (_, q) in zip(parts, ells):
        R = rotation(q)
        e = [[float(x) for x in v] for v in axes]
        det = (e[0][0] * (e[1][1] * e[2][2] - e[1][2] * e[2][1]) - e[0][1] * (e[1][0] * e[2][2] - e[1][2] * e[2][0])
               + e[0][2] * (e[1][0] * e[2][1] - e[1][1] * e[2][0]))
        if det < 0:
            e[2] = [-x for x in e[2]]
        for j in range(3):
            for i in range(3):
                worst = max(worst, abs(float(R[i][j]) - e[j][i]))
    return worst


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == '--extract':
        write_coordinates(sys.argv[2])
    p = parse(COORDS)
    n, semi, cell, parts = p
    print('particles', n, 'semi-axes', semi, 'cell', cell)
    wo, dets = frames_report(parts)
    print('worst orthonormality defect', wo, 'frame determinants', sorted(set(round(d, 6) for d in dets)))
    print('max rational-frame deviation K=40', max_frame_error(p))
