"""Internal pilot (about 1 h, CPU). Selection rule fixed before looking at HOS: among the candidates below, take the
lowest leave-one-position-out RMSE over the 8 interior MLS positions (training on MLS only, scaler fit on the
training fold only). Every candidate's HOS RMSE is also printed and logged (attempt log), but never used to select.
Also writes: simple reference (OLS on 19 features), nuisance-only model (Row only), and the rerun of the printed
symbolic-regression line (arXiv:2404.10971v1 Eq. 12)."""
import json, os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "4")
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler, PolynomialFeatures, SplineTransformer
from sklearn.linear_model import LinearRegression, Ridge, RidgeCV
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.cross_decomposition import PLSRegression
from sklearn.kernel_ridge import KernelRidge
from common import load, split_sets, X, FEATURES, write_predictions, write_manifest

d = load(); tr, te = split_sets(d)
Xtr, ytr, Xte, yte = X(tr), tr.y.values, X(te), te.y.values
idx = lambda names: [FEATURES.index(n) for n in names]
STARTS = idx(["PBstart", "PCstart", "PDstart", "PFstart"])
MLS_TOP3 = idx(["PCstart", "PArise", "PFrise"])  # top-3 |corr| with y computed on MLS only
def cols(c, *steps): return make_pipeline(ColumnTransformer([("s", "passthrough", c)]), StandardScaler(), *steps)
C = {
 "ols_all19": lambda: make_pipeline(StandardScaler(), LinearRegression()),
 "ridgecv_all19": lambda: make_pipeline(StandardScaler(), RidgeCV(np.logspace(-3, 3, 13))),
 "ols_starts": lambda: cols(STARTS, LinearRegression()),
 "ols_mlstop3": lambda: cols(MLS_TOP3, LinearRegression()),
 "poly2_starts": lambda: cols(STARTS, PolynomialFeatures(2), Ridge(1.0)),
 "poly2_starts_r30": lambda: cols(STARTS, PolynomialFeatures(2), Ridge(30.0)),
 "poly2_all19_r300": lambda: make_pipeline(StandardScaler(), PolynomialFeatures(2), StandardScaler(), Ridge(300.0)),
 "poly2_all19_r3000": lambda: make_pipeline(StandardScaler(), PolynomialFeatures(2), StandardScaler(), Ridge(3000.0)),
 "spline_starts_r10": lambda: cols(STARTS, SplineTransformer(n_knots=5, degree=3), Ridge(10.0)),
 "spline_all19_r100": lambda: make_pipeline(StandardScaler(), SplineTransformer(n_knots=4, degree=3), Ridge(100.0)),
 "krr_rbf_all19": lambda: make_pipeline(StandardScaler(), KernelRidge(alpha=1.0, kernel="rbf", gamma=0.01)),
 "pls8_all19": lambda: make_pipeline(StandardScaler(), PLSRegression(8)),
 "hgb_starts": lambda: HistGradientBoostingRegressor(max_iter=200, learning_rate=0.05, random_state=0),
}
def fitpred(mk, Xa, ya, Xb, key):
    if key == "hgb_starts":
        Xa, Xb = Xa[:, STARTS], Xb[:, STARTS]
    if key == "krr_rbf_all19":  # subsample for speed, fixed seed
        r = np.random.default_rng(0).choice(len(Xa), min(2500, len(Xa)), replace=False); Xa, ya = Xa[r], ya[r]
    return np.ravel(mk().fit(Xa, ya).predict(Xb))
def rmse(p, y): return float(np.sqrt(np.mean((p - y) ** 2)))
interior = [p for p in sorted(tr.pos.unique()) if p not in (0.0, -41.01)]
log, best = [], None
for k, mk in C.items():
    t = time.time(); se = []
    for p in interior:
        m = tr.pos.values == p
        se.append((fitpred(mk, Xtr[~m], ytr[~m], Xtr[m], k) - ytr[m]) ** 2)
    cv = float(np.sqrt(np.mean(np.concatenate(se))))
    ph = fitpred(mk, Xtr, ytr, Xte, k)
    rec = {"config": k, "lopo_rmse": round(cv, 4), "hos_rmse": round(rmse(ph, yte), 4), "seconds": round(time.time() - t, 1)}
    log.append(rec); print(rec, flush=True)
    if best is None or cv < best[1]:
        best = (k, cv, ph)
json.dump(log, open(os.path.join(HERE, "attempt_log.json"), "w"), indent=1)
print("PILOT (selected by LOPO):", best[0], "HOS", round(rmse(best[2], yte), 4))
out = lambda n: os.path.join(HERE, n)
write_predictions(out("pilot/predictions.csv"), te.event_id, best[2]); write_manifest(out("pilot/training_manifest.txt"), tr.event_id)
json.dump({"config": best[0]}, open(out("pilot/config.json"), "w"))
p_ref = fitpred(C["ols_all19"], Xtr, ytr, Xte, "ols_all19")
write_predictions(out("simple_reference/predictions.csv"), te.event_id, p_ref); write_manifest(out("simple_reference/training_manifest.txt"), tr.event_id)
# nuisance-only: the Row column (event number within acquisition file) is the only non-physics field
hgb = HistGradientBoostingRegressor(max_iter=200, random_state=0).fit(tr[["Row"]].values, ytr)
p_nu = hgb.predict(te[["Row"]].values)
write_predictions(out("nuisance_row/predictions.csv"), te.event_id, p_nu); write_manifest(out("nuisance_row/training_manifest.txt"), tr.event_id)
print("simple reference OLS HOS", round(rmse(p_ref, yte), 4), "| nuisance Row-only HOS", round(rmse(p_nu, yte), 4),
      "| constant MLS-mean HOS", round(rmse(np.full_like(yte, ytr.mean()), yte), 4))
# printed line rerun: Eq. 12, features standardized with mean/std over all 7151 events (the only convention that
# reproduces the printed HOS RMSE; see sr_rerun.py)
g = lambda c: ((d[c] - d[c].mean()) / d[c].std(ddof=0))[d.event_id.isin(te.event_id)].to_numpy()
B, Cs, D, Fw = g("PBstart"), g("PCstart"), g("PDstart"), g("PFwidth")
p_sr = (Cs + 1.605) * (np.sin(np.cos(D)) - 14.086) + np.sin(B + Fw) - 0.299 + B
write_predictions(out("line_sr_eq12/predictions.csv"), te.event_id, p_sr); write_manifest(out("line_sr_eq12/training_manifest.txt"), tr.event_id)
print("printed-line rerun (Eq. 12) HOS", round(rmse(p_sr, yte), 4))
