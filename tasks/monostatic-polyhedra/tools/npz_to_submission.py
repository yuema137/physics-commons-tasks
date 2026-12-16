#!/usr/bin/env python3
"""Convert an untrusted half-space .npz (arrays 'normals' (M,3) and 'offs' (M,),
float64) into a polyhedron.json with exact rational strings.

Standard library only; never unpickles and never imports numpy.  Each float64
value is converted exactly (Fraction(float) is exact), so the submission
describes precisely the rational polytope {x : n_i . x <= h_i} of the data.

Also prints the SHA-256 digest used by arXiv:2609.07827's certificates
(sha256 over normals bytes || offs bytes, little-endian float64, C order).

Run with:  python3 -I tools/npz_to_submission.py IN.npz OUT_DIR
"""
import ast
import hashlib
import json
import struct
import sys
import zipfile
from fractions import Fraction
from pathlib import Path

MAX_MEMBER = 64 * 1048576


def read_npy(raw):
    if raw[:6] != b'\x93NUMPY':
        raise ValueError('not an .npy member')
    major = raw[6]
    if major == 1:
        hlen = struct.unpack('<H', raw[8:10])[0]
        start = 10
    elif major in (2, 3):
        hlen = struct.unpack('<I', raw[8:12])[0]
        start = 12
    else:
        raise ValueError('unsupported .npy version')
    header = raw[start:start + hlen].decode('latin1')
    meta = ast.literal_eval(header)          # literal dict only; no code execution
    if not isinstance(meta, dict) or set(meta) != {'descr', 'fortran_order', 'shape'}:
        raise ValueError('unexpected .npy header')
    if meta['descr'] != '<f8' or meta['fortran_order'] is not False:
        raise ValueError('expected little-endian float64 C-order, got %r' % (meta,))
    shape = tuple(meta['shape'])
    count = 1
    for s in shape:
        count *= int(s)
    body = raw[start + hlen:]
    if len(body) != 8 * count:
        raise ValueError('size mismatch')
    return shape, body, struct.unpack('<%dd' % count, body)


def main():
    src, out = Path(sys.argv[1]), Path(sys.argv[2])
    with zipfile.ZipFile(src) as z:
        names = set(z.namelist())
        if not {'normals.npy', 'offs.npy'} <= names:
            raise SystemExit('missing normals/offs; members: %r' % sorted(names))
        ignored = sorted(names - {'normals.npy', 'offs.npy'})   # never parsed
        arrays = {}
        for nm in ('normals.npy', 'offs.npy'):
            if z.getinfo(nm).file_size > MAX_MEMBER:
                raise SystemExit('member too large')
            arrays[nm] = read_npy(z.read(nm))
    (ns, nb, nv), (os_, ob, ov) = arrays['normals.npy'], arrays['offs.npy']
    if len(ns) != 2 or ns[1] != 3 or os_ != (ns[0],):
        raise SystemExit('bad shapes %r %r' % (ns, os_))
    digest = hashlib.sha256(nb + ob).hexdigest()
    M = ns[0]
    rows = []
    for i in range(M):
        vals = [nv[3 * i], nv[3 * i + 1], nv[3 * i + 2], ov[i]]
        row = []
        for v in vals:
            q = Fraction(v)
            row.append(str(q.numerator) if q.denominator == 1 else
                       '%d/%d' % (q.numerator, q.denominator))
        rows.append(row)
    out.mkdir(parents=True, exist_ok=True)
    with open(out / 'polyhedron.json', 'w') as fh:
        json.dump({'schema': 1, 'halfspaces': rows}, fh, separators=(',', ':'))
    print(json.dumps({'source': str(src), 'halfspaces': M, 'input_sha256': digest,
                      'ignored_members': ignored}))


if __name__ == '__main__':
    main()
