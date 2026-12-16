"""Scale control: split every bar of the published 11-joint design into N
collinear pieces (each piece carries the same force, so its force density is
N*t). Volume is unchanged; joints become 11 + 18*(N-1). Times the public CLI.
Usage: PYTHONPATH=. python3 tests/large_control.py N"""
import json
import subprocess
import sys
import tempfile
import time
from fractions import Fraction as Q
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
N = int(sys.argv[1]) if len(sys.argv) > 1 else 200
base = json.loads((ROOT / 'examples' / 'published-k11' / 'truss.json').read_text())
nodes = [list(p) for p in base['nodes']]
bars = []
for i, j, t in base['bars']:
    (xi, yi), (xj, yj) = [(Q(a), Q(b)) for a, b in (base['nodes'][i], base['nodes'][j])]
    chain = [i]
    for a in range(1, N):
        nodes.append([str(xi + (xj - xi) * Q(a, N)), str(yi + (yj - yi) * Q(a, N))])
        chain.append(len(nodes) - 1)
    chain.append(j)
    bars += [[chain[a], chain[a + 1], str(Q(t) * N)] for a in range(N)]
d = Path(tempfile.mkdtemp())
(d / 'truss.json').write_text(json.dumps({'schema': 1, 'nodes': nodes, 'bars': bars}))
start = time.time()
out = subprocess.run([sys.executable, str(ROOT / 'verifier' / 'check.py'), str(d)],
                     capture_output=True, text=True).stdout
r = json.loads(out)
print(json.dumps({'pieces_per_bar': N, 'nodes': len(nodes), 'bars': len(bars),
                  'bytes': (d / 'truss.json').stat().st_size, 'status': r['status'],
                  'joints': r.get('joints'), 'volume_equal_to_published_k11':
                  r.get('volume') == json.loads((ROOT / 'verifier' / 'baselines.json').read_text())
                  ['baselines']['11']['reconstructed_volume'],
                  'segment_tests': r.get('segment_tests'), 'seconds': round(time.time() - start, 2)}))
