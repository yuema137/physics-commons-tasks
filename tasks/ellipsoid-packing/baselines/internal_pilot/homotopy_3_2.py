"""Shape continuation of the printed SQ-TR packing from the self-dual 93/64 shape to the
alpha-3-2-beta-0.35 instance (9/4, 4/3, 1), relaxing all degrees of freedom at each step.
Internal pilot: shows that this instance is reachable by routine continuation."""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from relax import Packing
TASK = os.path.abspath(os.path.join(HERE, '..', '..'))  # package root
d = json.load(open(os.path.join(TASK, 'data', 'sqtr-jin2017-coordinates.json')))
B = np.array([[float(x) for x in v] for v in d['cell']])
C = np.array([[float(x) for x in e['center']] for e in d['ellipsoids']])
R = []
for e in d['ellipsoids']:
    M = np.array([[float(x) for x in v] for v in e['semi_axis_unit_vectors']]).T
    if np.linalg.det(M) < 0:
        M[:, 2] *= -1
    u, s, vt = np.linalg.svd(M); R.append(u @ vt)
R = np.array(R)
U = C @ np.linalg.inv(B)
la0 = 0.5 * np.log([93 / 64, 1, 64 / 93])
la1 = 0.5 * np.log([9 / 4, 4 / 3, 1])
steps = int(sys.argv[1]) if len(sys.argv) > 1 else 6
log = []
for k in range(1, steps + 1):
    t = k / steps
    sq = list(np.exp(2 * ((1 - t) * la0 + t * la1)))
    pk = Packing(sq, B, U, R)
    pk.neighbours(pk.x0(), cut=1.6)
    m = pk.cons(pk.x0()).min() + 1
    s = 1.0 if m >= 1 else 1 / np.sqrt(m) * (1 + 1e-9)
    pk = Packing(sq, B * s, U, R)
    x = pk.relax(rounds=4, maxiter=300)
    B, U, R = pk.unpack(x)
    dens = pk.density(x)
    log.append({'t': t, 'sq': sq, 'expand': s, 'density': dens, 'min_con': float(pk.cons(x).min())})
    print(json.dumps(log[-1]), flush=True)
json.dump({'log': log, 'B': B.tolist(), 'U': U.tolist(), 'R': R.tolist()}, open(os.path.join(HERE, 'homotopy_3_2.json'), 'w'), indent=1)
