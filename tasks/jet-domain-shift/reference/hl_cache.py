"""Precompute and cache the high-level features (mass, tau21, tau32, tau1, n30) for JetNet and each JetClass file."""
import glob
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from features import high_level  # noqa: E402

work = sys.argv[1]
p = os.path.join(work, "jetnet.hl.npy")
if not os.path.exists(p):
    np.save(p, high_level(dict(np.load(os.path.join(work, "jetnet.npz")))))
for f in sorted(glob.glob(os.path.join(work, "jetclass", "*.npz"))):
    if f.endswith(".labels.npz"):
        continue
    out = f.replace(".npz", ".hl.npy")
    if not os.path.exists(out):
        np.save(out, high_level(dict(np.load(f))))
        print(out, flush=True)
