"""Re-evaluate the printed symbolic-regression formulas of arXiv:2404.10971v1 (Eqs. 11, 12) on HOS under several
input conventions, to see which reproduces the printed HOS RMSE 1.393 mm (Table 4 / Table 5)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from common import load, split_sets, FEATURES
d = load(); tr, te = split_sets(d)
def eq12(B, C, D, Fw): return (C + 1.605) * (np.sin(np.cos(D)) - 14.086) + np.sin(B + Fw) - 0.299 + B
def eq11(C, Ar, F): return -8.585 * C + np.exp(Ar) - 4.874 * F + np.sin(1 / (np.sin(C) - 0.662))
def rm(p, y): return float(np.sqrt(np.mean((p - y) ** 2)))
convs = {}
for name, ref in [("raw_us", None), ("std_MLS", tr), ("std_all", d), ("std_MLStrain_only_hos", te)]:
    def g(df, c, ref=ref):
        v = df[c].to_numpy(float) * (1e6 if ref is None else 1.0)
        return v if ref is None else (v - ref[c].mean()) / ref[c].std(ddof=0)
    for sub, df in [("HOS", te), ("MLS", tr)]:
        p12 = eq12(g(df, "PBstart"), g(df, "PCstart"), g(df, "PDstart"), g(df, "PFwidth"))
        with np.errstate(all="ignore"):
            p11 = eq11(g(df, "PCstart"), g(df, "PArise"), g(df, "PFstart"))
        print(f"{name:24s} {sub}: Eq12 RMSE {rm(p12, df.y.values):.3f}  Eq11 RMSE {rm(p11, df.y.values):.3f}")
