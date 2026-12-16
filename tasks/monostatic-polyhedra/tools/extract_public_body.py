#!/usr/bin/env python3
"""Statically extract integer half-space data from an untrusted Python file
(never imported or executed: ast.parse + ast.literal_eval on top-level
assignments only) and write a task submission.

  planes form:  extract_public_body.py RUN.py planes PLANES_NAME SCALE_NAME OUT
                rows (a1,a2,a3) mean a.x <= SCALE
  polar form:   extract_public_body.py RUN.py polar NUM_NAME DEN_NAME OUT
                rows (b1,b2,b3) mean (b/DEN).x <= 1
"""
import ast
import hashlib
import json
import sys
from pathlib import Path


def main():
    src, form, name, scale_name, out = sys.argv[1:6]
    text = Path(src).read_bytes()
    tree = ast.parse(text)
    vals = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)
                and node.targets[0].id in (name, scale_name)):
            vals[node.targets[0].id] = ast.literal_eval(node.value)
    rows, scale = vals[name], vals[scale_name]
    if not isinstance(scale, int) or scale <= 0:
        raise SystemExit('bad scale')
    hs = []
    for r in rows:
        if len(r) != 3 or not all(isinstance(x, int) for x in r):
            raise SystemExit('non-integer row')
        hs.append([str(r[0]), str(r[1]), str(r[2]), str(scale)])
    o = Path(out)
    o.mkdir(parents=True, exist_ok=True)
    data = json.dumps({'schema': 1, 'halfspaces': hs})
    (o / 'polyhedron.json').write_text(data)
    print(json.dumps({'source_sha256': hashlib.sha256(text).hexdigest(), 'form': form,
                      'halfspaces': len(hs), 'scale': scale,
                      'output_sha256': hashlib.sha256(data.encode()).hexdigest()}))


if __name__ == '__main__':
    main()
