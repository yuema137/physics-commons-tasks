"""Check that the pair mass of skim.py does not depend on the platform's float32 sinh (v1.2.1).

1. skim.sinh and dimuon.sinh on a fixed grid of 2,516,583 float32 values in [-2.4, 2.4] have the pinned hash;
2. four recorded pairs next to the 2.5 GeV window edge fall on the pinned side. With the float32 sinh of glibc 2.36
   (x86-64) the first three were selected and the last one was lost.
Usage: python -I tests/check_portable_mass.py"""
import hashlib
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import dimuon  # noqa: E402
import skim  # noqa: E402

GRID_SHA256 = "b3f54f1e84e0c36d36743c7057959e838e1fb9753f4143cb6ad7233885c06c45"
# (run, luminosity section, event), pt1, eta1, phi1, pt2, eta2, phi2, selected
PAIRS = [
    ((279975, 699, 1156600295), "0x1.308e6ep+5", "-0x1.6dap+0", "-0x1.744p-1", "0x1.a3fcd4p+4", "-0x1.6e9p+0", "-0x1.4bfp-1", False),
    ((279716, 1571, 2778434483), "0x1.3c09c2p+5", "-0x1.2ebp+1", "0x1.521p+0", "0x1.929106p+3", "-0x1.20cp+1", "0x1.4bcp+0", False),
    ((279716, 655, 1227569328), "0x1.5f9fa6p+4", "0x1.102p-1", "0x1.2f9p+1", "0x1.e6d78ap+3", "0x1.4b6p-1", "0x1.266p+1", False),
    ((278962, 171, 200315348), "0x1.6e82bep+4", "0x1.31ap+0", "-0x1.4f4p+0", "0x1.e9de8ap+3", "0x1.529p+0", "-0x1.46bp+0", True),
]


def main():
    grid = (np.arange(-1258291, 1258292) / 2**19).astype(np.float32)
    ok = True
    for mod in (skim, dimuon):
        good = hashlib.sha256(mod.sinh(grid).tobytes()).hexdigest() == GRID_SHA256
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} {mod.__name__}.sinh on the float32 grid")
    print(f"     (np.sinh in float32 differs from it at {int((np.sinh(grid) != skim.sinh(grid)).sum())} grid points on this platform)")
    # arrays, because numpy's SIMD loops are what skim.py uses
    v = [np.array([np.float32(float.fromhex(p[k])) for p in PAIRS] * 8) for k in range(1, 7)]
    m = skim.mass(*v)
    for i, p in enumerate(PAIRS):
        good = bool(m[i] > 2.5) == p[7]
        ok &= good
        print(f"{'PASS' if good else 'FAIL'} pair {p[0]}: mass {m[i]:.7f} GeV, selected {bool(m[i] > 2.5)}")
    print("PORTABLE MASS", "OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
