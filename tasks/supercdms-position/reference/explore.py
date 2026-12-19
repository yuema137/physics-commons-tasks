"""Exploration: LOPO-CV on MLS (selection) and HOS RMSE (reported, every configuration logged)."""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "4")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge, HuberRegressor
from sklearn.neural_network import MLPRegressor
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.neighbors import KNeighborsRegressor
from sklearn.cross_decomposition import PLSRegression
from sklearn.compose import ColumnTransformer
from common import load, split_sets, X
d = load(); tr, te = split_sets(d)
Xtr, ytr, Xte, yte = X(tr), tr.y.values, X(te), te.y.values
def rmse(a, b): return float(np.sqrt(np.mean((a - b) ** 2)))
def lopo(make):
    se = []
    for p in sorted(tr.pos.unique()):
        m = tr.pos.values == p
        if p in (0.0, -41.01):  # interpolation only, like HOS (-41.9 is slight extrapolation; keep edges in train)
            continue
        mdl = make().fit(Xtr[~m], ytr[~m]); se.append((np.ravel(mdl.predict(Xtr[m])) - ytr[m]) ** 2)
    return float(np.sqrt(np.mean(np.concatenate(se))))
models = {
 "OLS": lambda: make_pipeline(StandardScaler(), LinearRegression()),
 "Ridge1": lambda: make_pipeline(StandardScaler(), Ridge(1.0)),
 "Ridge30": lambda: make_pipeline(StandardScaler(), Ridge(30.0)),
 "Huber": lambda: make_pipeline(StandardScaler(), HuberRegressor(max_iter=2000)),
 "Poly2Ridge10": lambda: make_pipeline(StandardScaler(), PolynomialFeatures(2), StandardScaler(), Ridge(10.0)),
 "Poly2Ridge300": lambda: make_pipeline(StandardScaler(), PolynomialFeatures(2), StandardScaler(), Ridge(300.0)),
 "HGB": lambda: HistGradientBoostingRegressor(max_iter=300, learning_rate=0.05, random_state=0),
 "KNN50": lambda: make_pipeline(StandardScaler(), KNeighborsRegressor(50)),
 "PLS3": lambda: make_pipeline(StandardScaler(), PLSRegression(3)),
 "PLS6": lambda: make_pipeline(StandardScaler(), PLSRegression(6)),
 "Ridge_sub1": lambda: make_pipeline(ColumnTransformer([("s","passthrough",[1,4,3])]), StandardScaler(), Ridge(1.0)),
 "Ridge_sub2": lambda: make_pipeline(ColumnTransformer([("s","passthrough",[0,1,2,18])]), StandardScaler(), Ridge(1.0)),
 "Ridge_starts": lambda: make_pipeline(ColumnTransformer([("s","passthrough",[0,1,2,3])]), StandardScaler(), Ridge(1.0)),
 "Poly2_starts": lambda: make_pipeline(ColumnTransformer([("s","passthrough",[0,1,2,3])]), StandardScaler(), PolynomialFeatures(2), Ridge(1.0)),
 "Poly3_starts": lambda: make_pipeline(ColumnTransformer([("s","passthrough",[0,1,2,3])]), StandardScaler(), PolynomialFeatures(3), Ridge(1.0)),
 "MLP32x2": lambda: make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(32, 32), alpha=1e-2, max_iter=1500, early_stopping=True, random_state=0)),
}
only = sys.argv[1:]
for k, mk in models.items():
    if only and k not in only: continue
    t = time.time(); cv = lopo(mk); m = mk().fit(Xtr, ytr); p = np.ravel(m.predict(Xte))
    per = {pp: round(rmse(p[te.pos == pp], yte[te.pos == pp]), 3) for pp in sorted(te.pos.unique())}
    bias = {pp: round(float(np.mean(p[te.pos == pp] - yte[te.pos == pp])), 3) for pp in sorted(te.pos.unique())}
    print(f"{k:14s} LOPO {cv:.3f} HOS {rmse(p, yte):.3f} per {per} bias {bias} {time.time()-t:.1f}s", flush=True)
