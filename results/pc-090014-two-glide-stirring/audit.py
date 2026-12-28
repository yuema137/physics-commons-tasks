"""Exact budget check of this specific format, plus an independent floating-point PDE replay."""
import hashlib
import json
from fractions import Fraction
from pathlib import Path
import sys

import numpy as np
from scipy.fft import rfft2, irfft2


def parse(path):
    data = Path(path).read_bytes()
    print("sha256", hashlib.sha256(data).hexdigest())
    doc = json.loads(data, parse_float=Fraction)
    assert set(doc) == {"slabs"} and len(doc["slabs"]) == 100
    Q = 1 << 38
    energies = []
    for slab in doc["slabs"]:
        assert set(slab) == {"cos", "sin"}
        total = 0
        translated = {}
        for j, key in enumerate(("cos", "sin")):
            assert len(slab[key]) == 9
            for p, row in enumerate(slab[key], -4):
                assert len(row) == 9
                for q, a in enumerate(row, -4):
                    assert type(a) in (int, Fraction)
                    assert Fraction(float(a)) == a and (a*Q).denominator == 1
                    if p < 0 or (p == 0 and q <= 0) or (p+q) % 2 != j:
                        assert a == 0
                    elif p == 0:
                        assert q % 2 or a == 0
                    else:
                        translated[p, q] = a if (p+q) % 4 < 2 else -a
                    total += (p*p+q*q)**2 * int(a*Q)**2
        for (p, q), a in translated.items():
            assert translated[p, -q] == (a if (p+q) % 2 else -a)
        assert total <= 2*Q**2
        energies.append(total)
    print("max numerator", max(energies), "denominator", 2*Q**2,
          "minimum slack", 2*Q**2 - max(energies), flush=True)
    return doc["slabs"]


def replay(slabs, n, steps):
    # Grid axes ordered x,y. Retain a square with >4 bins between opposite edges.
    x = np.arange(n)*2*np.pi/n
    kx = np.rint(np.fft.fftfreq(n)*n)[:, None]
    ky = np.arange(n//2+1)[None, :]
    k2 = kx*kx + ky*ky
    keep = (np.maximum(abs(kx), ky) <= n//2 - 3) & (k2 > 0)
    theta = rfft2(np.sin(x[:, None]) + np.zeros(n))
    dt = .1/steps
    for slab in slabs:
        psi = np.zeros_like(theta)
        for p in range(-4, 5):
            for q in range(-4, 5):
                z = complex(slab["cos"][p+4][q+4], -slab["sin"][p+4][q+4])
                if q >= 0:
                    psi[p, q] += z*n*n/2
                if q <= 0:
                    psi[-p, -q] += z.conjugate()*n*n/2
        u = irfft2(1j*ky*psi)
        v = irfft2(-1j*kx*psi)
        def rhs(a):
            # Conservative form, in contrast to the search's advective form.
            t = irfft2(a)
            return keep * (-1j*(kx*rfft2(u*t) + ky*rfft2(v*t)) - .001*k2*a)
        for _ in range(steps):
            k1 = rhs(theta)
            k2a = rhs(theta + dt/2*k1)
            k3 = rhs(theta + dt/2*k2a)
            k4 = rhs(theta + dt*k3)
            theta += dt/6*(k1+2*k2a+2*k3+k4)
    power = abs(theta/n**2)**2*np.where(ky == 0, 1., 2.)
    print("RK4", n, steps, "M", np.sqrt(2*np.sum(power/np.maximum(k2, 1))),
          "L2 ratio", np.sqrt(2*np.sum(power)))


if __name__ == "__main__":
    slabs = parse(sys.argv[1])
    if len(sys.argv) > 2:
        replay(slabs, int(sys.argv[2]), int(sys.argv[3]))
