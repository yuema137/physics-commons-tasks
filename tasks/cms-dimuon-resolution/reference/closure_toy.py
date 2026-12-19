"""Closure of the declared Z fit: a toy Breit-Wigner (Gamma_Z) x Gaussian (sigma = 1.30 GeV) sample is
refitted; the fitted sigma and M must recover the inputs. Also a null check: a pure exponential
background sample must give a small signal fraction or a failed/edge fit.
Usage: python -I reference/closure_toy.py"""
import os
import sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import dimuon as D  # noqa: E402

rng = np.random.default_rng(1)
for s_true in (0.8, 1.3):
    n = 400000
    t = 91.19 + D.GAMMA_Z / 2 * np.tan(np.pi * (rng.random(n) - 0.5)) + rng.normal(0, s_true, n)
    t = t[(t > D.Z_SET_WINDOW[0]) & (t < D.Z_SET_WINDOW[1])]   # fixed set, as in check.py v1.1
    f = D.fit_z(t)
    print(f"toy sigma_true={s_true}: sigma_fit={f.values['sigma']:.4f} +- {f.errors['sigma']:.4f}, "
          f"M_fit={f.values['M']:.4f} (true 91.19), valid={f.valid}")
bkg = 70 + rng.exponential(20, 300000)
bkg = bkg[bkg < 110]
f = D.fit_z(bkg)
print(f"null (exponential only): fsig={f.values['fsig']:.3f} (lower limit 0.5), valid={f.valid}")
