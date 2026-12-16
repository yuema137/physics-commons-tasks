#!/usr/bin/env python3
"""Download, verify and convert the published half-space data of
arXiv:2609.07827 into the git-ignored cache.  Standard library only.

  python3 -I tools/fetch_published.py            # F56946 + Reshetov dyadic
  python3 -I tools/fetch_published.py --all      # also the 272,971-face body

Steps (see data/SOURCES.md):
  1. download the upstream archive at the pinned commit into a new, empty
     directory cache/download/ (untrusted data; nothing in it is executed);
  2. extract only the needed .npz files and LICENSE, rejecting any unsafe path;
  3. check each file's SHA-256 against data/SOURCES.md;
  4. convert with tools/npz_to_submission.py (own parser, no numpy, no pickle)
     into cache/derived/<name>/polyhedron.json and check the array digest
     against the upstream certificate value.
Any mismatch aborts with exit code 1.
"""
import hashlib
import json
import shutil
import subprocess
import sys
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / 'cache'
COMMIT = '72aabdb1dc4ab5a42c0cb9b51189778e0b82dfce'
URL = ('https://codeload.github.com/Tancredi-Schettini-Gherardini/certified_gomboc/'
       'tar.gz/' + COMMIT)
ARCHIVE_SHA256 = '0f0dd675b0e414944ecf25f1ffda52a334e59e731122f6247cb42ea0c513c052'
FILES = {   # path inside the repository -> (file SHA-256, array digest or None)
    'LICENSE': ('caef1dcc0f005ceeb8d93673bce107df76179694d14bc1967821b2d97ae32c7d', None),
    'data/reshetov14_dyadic.npz': (
        'c6df87c123c5eb2fdbdd81252298127b13db935653674b001faf159b28571ca6',
        'd75cf2f2d399c4d5680e9a3ca2499999f4ee6b4965ab1629546260f0c275cd6f'),
    'data/polytope_F56946.npz': (
        'd5455f1a718a590766a8e56bd1a8b5e501b12a7553d4531ca384025f8ac5eb96',
        '3b9618819b380c5218f6e43fffde57baecc145648c27f1ee1cfc9cb3d22e438f'),
    'data/polytope_F272971.npz': (
        'f872dc40d46e016917e5bfde48a8948792d0be213291907dec7e1ff613c0816c',
        '93a20586d6bb77d8a0be613f70a3d41c7f37da25044355a0ac8d950529b3cd2a'),
}
DEFAULT = ['LICENSE', 'data/reshetov14_dyadic.npz', 'data/polytope_F56946.npz']
MAX_ARCHIVE = 64 * 1048576


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print('ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def main():
    wanted = list(FILES) if '--all' in sys.argv else DEFAULT
    dl = CACHE / 'download'
    src = CACHE / ('certified_gomboc-' + COMMIT[:7])
    dl.mkdir(parents=True, exist_ok=True)
    archive = dl / (COMMIT + '.tar.gz')
    if not archive.exists():
        print('downloading', URL)
        req = urllib.request.Request(URL, headers={'User-Agent': 'exact-checker-fetch'})
        with urllib.request.urlopen(req, timeout=120) as r, open(archive, 'wb') as out:
            n = 0
            for chunk in iter(lambda: r.read(1 << 20), b''):
                n += len(chunk)
                if n > MAX_ARCHIVE:
                    fail('archive larger than expected')
                out.write(chunk)
    got = sha(archive)
    if got != ARCHIVE_SHA256:
        # GitHub does not guarantee byte-stable archives; the per-file
        # digests below are decisive.
        print('note: archive SHA-256 %s differs from the recorded value; '
              'relying on per-file digests' % got)
    prefix = None
    with tarfile.open(archive, 'r:gz') as tf:
        members = {}
        for m in tf.getmembers():
            parts = m.name.split('/')
            if prefix is None:
                prefix = parts[0]
            if parts[0] != prefix or '..' in parts or m.name.startswith('/'):
                fail('unsafe archive member %r' % m.name)
            rel = '/'.join(parts[1:])
            if rel in wanted:
                if not m.isfile():
                    fail('%s is not a regular file' % rel)
                members[rel] = m
        for rel in wanted:
            if rel not in members:
                fail('missing %s in archive' % rel)
            dst = src / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            with tf.extractfile(members[rel]) as fin, open(dst, 'wb') as fout:
                shutil.copyfileobj(fin, fout)
            if sha(dst) != FILES[rel][0]:
                fail('SHA-256 mismatch for %s' % rel)
            print('verified', rel, FILES[rel][0][:16])
    for rel in wanted:
        digest = FILES[rel][1]
        if digest is None:
            continue
        name = Path(rel).stem
        out = CACHE / 'derived' / name
        p = subprocess.run([sys.executable, '-I', str(ROOT / 'tools' / 'npz_to_submission.py'),
                            str(src / rel), str(out)], capture_output=True, text=True)
        if p.returncode != 0:
            fail('conversion failed for %s: %s' % (rel, p.stderr.strip()))
        info = json.loads(p.stdout.strip().splitlines()[-1])
        if info['input_sha256'] != digest:
            fail('array digest mismatch for %s' % rel)
        print('converted %s -> %s (%d half-spaces, array digest ok)'
              % (rel, out.relative_to(ROOT), info['halfspaces']))
    return 0


if __name__ == '__main__':
    sys.exit(main())
