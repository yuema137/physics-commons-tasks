#!/usr/bin/env python3
"""Write the small example submissions under examples/.  Standard library only.

Published data used here (no fitting, no search):
  * Reshetov (2014), Appendix A: integer normals of the 14- and 15-face
    unistable bodies (data/reshetov2014_appendix.json), used as checker
    controls (S = 1 but not mono-monostatic).
  * Domokos, Kovacs, Langi, Regos, Varga (2020), Tables 1 and 2: one-decimal
    vertex coordinates of tetrahedra and pentahedra in classes (S,U).
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EX = ROOT / 'examples'


def write(name, obj, expect):
    d = EX / name
    d.mkdir(parents=True, exist_ok=True)
    with open(d / 'polyhedron.json', 'w') as fh:
        json.dump(obj, fh, indent=None)
        fh.write('\n')
    with open(d / 'expected.json', 'w') as fh:
        json.dump(expect, fh, indent=1, sort_keys=True)
        fh.write('\n')


def verts(rows):
    return {'schema': 1, 'vertices': [[str(x) for x in r] for r in rows]}


def halfs(rows):
    return {'schema': 1, 'halfspaces': [[str(x) for x in r] for r in rows]}


def main():
    cube = [(x, y, z) for x in (0, 2) for y in (0, 2) for z in (0, 2)]
    write('cube', verts(cube), {'status': 'valid', 'F': 6, 'E': 12, 'V': 8, 'S': 6, 'H': 12, 'U': 8})
    write('cube-halfspaces', halfs([(1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 0, 1), (0, -1, 0, 1),
                                    (0, 0, 1, 1), (0, 0, -1, 1)]),
          {'status': 'valid', 'F': 6, 'E': 12, 'V': 8, 'S': 6, 'H': 12, 'U': 8})
    write('regular-tetrahedron', verts([(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]),
          {'status': 'valid', 'F': 4, 'E': 6, 'V': 4, 'S': 4, 'H': 6, 'U': 4})
    write('octahedron-halfspaces', halfs([(a, b, c, 1) for a in (1, -1) for b in (1, -1)
                                          for c in (1, -1)]),
          {'status': 'valid', 'F': 8, 'E': 12, 'V': 6, 'S': 8, 'H': 12, 'U': 6})
    # Balancing polyhedra, Table 1: A=(0,0,0), B=(1,0,0), C=(Cx,Cy,0), D=(Dx,Dy,Dz)
    table1 = {(2, 2): ('3.2', '1.9', '-2.2', '0.3', '1.8'), (2, 3): ('1.9', '5.3', '1.9', '-0.9', '5.2'),
              (2, 4): ('-0.9', '5.3', '1.9', '0.9', '5.2'), (3, 2): ('1.0', '2.7', '-0.9', '-4.1', '3.4'),
              (3, 3): ('1.0', '5.7', '0.5', '-0.5', '1.3'), (3, 4): ('0.5', '2.8', '0.5', '-0.7', '1.2'),
              (4, 2): ('3.2', '3.8', '-2.2', '-2.9', '2.5'), (4, 3): ('1.9', '5.3', '1.9', '5.0', '1.8')}
    for (S, U), (cx, cy, dx, dy, dz) in table1.items():
        write('dkl2020-tetrahedron-S%dU%d' % (S, U),
              verts([('0', '0', '0'), ('1', '0', '0'), (cx, cy, '0'), (dx, dy, dz)]),
              {'status': 'valid', 'F': 4, 'E': 6, 'V': 4, 'S': S, 'U': U, 'H': S + U - 2})
    # Table 2: A=(0,0,0), B=(0,1,0), C=(Cx,Cy,0), D=(Dx,Dy,0), E=(Ex,Ey,Ez)
    table2 = {(2, 5): ('1.0', '1.7', '0.5', '-0.3', '2.1', '1.2', '1.2'),
              (3, 5): ('1.0', '1.7', '3.8', '-2.2', '1.6', '0.9', '0.9'),
              (4, 5): ('2.5', '1.4', '3.8', '-2.2', '2.0', '1.2', '1.2'),
              (5, 2): ('1.0', '1.7', '0.9', '0.5', '-0.6', '-1.1', '-1.1'),
              (5, 3): ('1.0', '1.7', '0.9', '0.5', '1.5', '2.6', '2.6'),
              (5, 4): ('1.0', '1.7', '1.3', '0.8', '1.5', '2.6', '2.6')}
    for (S, U), (cx, cy, dx, dy, ex, ey, ez) in table2.items():
        write('dkl2020-pentahedron-S%dU%d' % (S, U),
              verts([('0', '0', '0'), ('0', '1', '0'), (cx, cy, '0'), (dx, dy, '0'), (ex, ey, ez)]),
              {'status': 'published-class', 'S': S, 'U': U,
               'note': 'Published one-decimal coordinates; the checker reports what they give.'})
    app = json.load(open(ROOT / 'data' / 'reshetov2014_appendix.json'))
    for name, body in app['bodies'].items():
        if name not in ('reshetov14', 'reshetov15'):
            continue                      # controls only; 16/17 are not shipped
        rows = [(a, b, c, a * a + b * b + c * c) for a, b, c in body['normals']]
        nf = len(rows)
        exp = {'status': 'valid', 'F': nf, 'S': 1}
        if name == 'reshetov14':
            exp.update({'E': 36, 'V': 24, 'H': 1, 'U': 2})
        write(name, halfs(rows), exp)
    # Degenerate: right prism over the triangle (0,0),(3,0),(6,1); the centroid
    # (3, 1/3, 1) projects onto the face y=0 exactly on its edge x=3.
    tri = [(0, 0), (3, 0), (6, 1)]
    write('degenerate-prism', verts([(x, y, z) for x, y in tri for z in (0, 2)]),
          {'status': 'invalid', 'degenerate': True})
    write('nonconvex-extra-point', verts(cube + [(1, 1, 1)]), {'status': 'invalid'})
    write('point-on-edge', verts(cube + [(1, 0, 0)]), {'status': 'invalid'})
    write('redundant-halfspace', halfs([(1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 0, 1), (0, -1, 0, 1),
                                        (0, 0, 1, 1), (0, 0, -1, 1), (1, 1, 0, 2)]),
          {'status': 'invalid'})
    write('unbounded-halfspaces', halfs([(1, 0, 0, 1), (-1, 0, 0, 1), (0, 1, 0, 1), (0, -1, 0, 1),
                                         (0, 0, 1, 1)]), {'status': 'invalid'})
    write('flat-points', verts([(0, 0, 0), (1, 0, 0), (0, 1, 0), (1, 1, 0), (2, 3, 0)]),
          {'status': 'invalid'})
    d = EX / 'malformed-float'
    d.mkdir(parents=True, exist_ok=True)
    (d / 'polyhedron.json').write_text('{"schema": 1, "vertices": [[0.5, 0, 0]]}\n')
    (d / 'expected.json').write_text('{"status": "invalid"}\n')


if __name__ == '__main__':
    main()
