"""Compare the exact published GeoFit form pt' = pt - f*(dxybs*q)*pt^2/1e4 (after Rochester) with the first-order
table in reference/geofit_2016_rochester.json, on the test runs (score S without bootstrap).
Usage: python -I reference/geofit_exact_check.py work/skim.npz split.json"""
import json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import dimuon as D  # noqa: E402
d = D.load_skim(sys.argv[1]); sp = json.load(open(sys.argv[2]))
t = D.subset(d, np.isin(d["run"], sp["test"]["runs"]))
roch = json.load(open(os.path.join(HERE, "rochester_2016bUL.json")))
W = np.array([0.1948, 0.3681, 0.4372])
emax = np.maximum(abs(t["mu1_eta"]), abs(t["mu2_eta"]))
m_set, _, _ = D.corrected_mass(t, roch)
zset = (m_set > D.Z_SET_WINDOW[0]) & (m_set < D.Z_SET_WINDOW[1])     # fixed set, as in check.py v1.1
cats = [zset & (emax >= lo) & (emax < hi) for lo, hi in [(0, .9), (.9, 1.6), (1.6, 2.4)]]
W = np.array([c.sum() for c in cats], float); W /= W.sum()
def S(m):
    return float(W @ [D.fit_z(m[c], tails=t).values["sigma"] for c, t in zip(cats, D.Z_TAILS)])
pts = []
for i in (1, 2):
    f = D.muon_features(t, i)
    pt = D.apply_tables(roch, f)
    ae = np.abs(f["eta"])
    fac = np.where(ae < 0.9, 411.34, np.where(ae < 1.7, 673.40, 1099.0))
    fac = np.where(np.abs(f["dxybs"]) < 0.1, fac, 0.0)    # same |dxybs| < 0.1 cm restriction as the table
    pts.append(pt - fac * f["dxybs"] * f["charge"] * pt**2 / 1e4)
m_exact = D.pair_mass(pts[0], t["mu1_eta"], t["mu1_phi"], pts[1], t["mu2_eta"], t["mu2_phi"])
m_tab, _, _ = D.corrected_mass(t, json.load(open(os.path.join(HERE, "geofit_2016_rochester.json"))))
print(f"S exact GeoFit form = {S(m_exact):.4f} GeV; S first-order table = {S(m_tab):.4f} GeV")
