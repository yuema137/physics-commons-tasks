"""Reference methods (no truth labels used, except the idealized/supervised upper references).

cwola   : CWoLa hunting, SR vs short sidebands [3.1,3.3] U [3.7,3.9] TeV, HistGradientBoosting ensemble.
gmmcath : CATHODE-like with a Gaussian-mixture density instead of a flow: fit p(x, m) on sidebands in a
          Gaussian-quantile space, sample x ~ p(x | m) at SR masses, classify SR data vs samples.
iad     : idealized AD, SR data vs reserved extra-QCD events (uses a perfect background template; reference only).
sup     : supervised, reserved signal vs reserved extra QCD (uses labels; upper reference only).
"""
import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.mixture import GaussianMixture
from sklearn.preprocessing import QuantileTransformer

SR = (3.3, 3.7)
import os
HGB = dict(max_iter=200, learning_rate=0.1, max_leaf_nodes=31, min_samples_leaf=20)
NENS = int(os.environ.get("LHCO_NENS", "5"))
if os.environ.get("LHCO_HGB") == "slow":  # pilot variant: slower learning, larger leaves, more trees
    HGB = dict(max_iter=500, learning_rate=0.03, max_leaf_nodes=15, min_samples_leaf=200)
# "finke": settings printed in arXiv:2309.13111v1 Sec. II B / III A: sklearn defaults (lr 0.1, 31 leaves,
# 255 bins), max_iter 200, early stopping patience 10, randomized 50 % validation split, no class weighting,
# ensemble of N = 50 averaged predictions (we average probabilities, as "averaging the N predictions").
FINKE = os.environ.get("LHCO_HGB") == "finke"
VALFRAC = 0.5 if FINKE else 0.2


def hgb_ensemble(X0, X1, Xtest, n=None, seed=0, w1=None):
    """Classifier X1 (label 1) vs X0 (label 0); averages n models trained on random 80/20 splits."""
    X = np.vstack([X0, X1]); y = np.r_[np.zeros(len(X0)), np.ones(len(X1))]
    sw = np.ones(len(y))
    if not FINKE:
        sw[y == 1] = (len(X0) / len(X1)) if w1 is None else w1
    n = n or NENS
    out = np.zeros(len(Xtest))
    for k in range(n):
        clf = HistGradientBoostingClassifier(**HGB, early_stopping=True, validation_fraction=VALFRAC,
                                             n_iter_no_change=10, random_state=seed * 100 + k)
        clf.fit(X, y, sample_weight=sw)
        p = clf.predict_proba(Xtest)[:, 1]
        out += p if FINKE else np.log(p + 1e-12) - np.log(1 - p + 1e-12)
    return out / n


def cwola(Xtrain, Xtest, seed=0, n=None):
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    sb = ((m > 3.1) & (m <= SR[0])) | ((m >= SR[1]) & (m < 3.9))
    return hgb_ensemble(Xtrain[sb, 1:], Xtrain[sr, 1:], Xtest[:, 1:], n=n, seed=seed)


def _cond_sample_gmm(gmm, m_vals, rng):
    """Sample x | m from a full-covariance GMM over (m, x) with m in column 0."""
    K = gmm.n_components
    mu, S, w = gmm.means_, gmm.covariances_, gmm.weights_
    mu_m, s_mm = mu[:, 0], S[:, 0, 0]
    logr = np.log(w)[None, :] - 0.5 * (m_vals[:, None] - mu_m[None, :]) ** 2 / s_mm[None, :] - 0.5 * np.log(s_mm)[None, :]
    logr -= logr.max(1, keepdims=True)
    r = np.exp(logr); r /= r.sum(1, keepdims=True)
    comp = (r.cumsum(1) > rng.random(len(m_vals))[:, None]).argmax(1)
    out = np.empty((len(m_vals), mu.shape[1] - 1))
    for k in range(K):
        idx = np.flatnonzero(comp == k)
        if len(idx) == 0:
            continue
        s_xm = S[k, 1:, 0]; s_xx = S[k, 1:, 1:]
        cmean = mu[k, 1:][None, :] + (m_vals[idx] - mu_m[k])[:, None] * (s_xm / s_mm[k])[None, :]
        ccov = s_xx - np.outer(s_xm, s_xm) / s_mm[k]
        L = np.linalg.cholesky(ccov + 1e-9 * np.eye(len(ccov)))
        out[idx] = cmean + rng.standard_normal((len(idx), len(ccov))) @ L.T
    return out


def gmmcath(Xtrain, Xtest, seed=0, n=None, ncomp=40, oversample=4):
    rng = np.random.default_rng(seed)
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    sb = (~sr) & (m > 2.8) & (m < 4.4)
    qt = QuantileTransformer(n_quantiles=2000, output_distribution="normal", subsample=10 ** 6, random_state=seed)
    zx_sb = qt.fit_transform(Xtrain[sb, 1:])
    m0, ms = m[sb].mean(), m[sb].std()
    Zsb = np.c_[(m[sb] - m0) / ms, zx_sb]
    gmm = GaussianMixture(ncomp, covariance_type="full", random_state=seed, max_iter=300, reg_covar=1e-4).fit(Zsb)
    # SR masses: resample the observed SR mjj values (CATHODE uses a KDE of the SR mjj distribution)
    msr = Xtrain[sr, 0]
    m_s = rng.choice(msr, size=oversample * len(msr), replace=True)
    zx = _cond_sample_gmm(gmm, (m_s - m0) / ms, rng)
    samp = np.c_[m_s, qt.inverse_transform(zx)]
    return hgb_ensemble(samp[:, 1:], Xtrain[sr, 1:], Xtest[:, 1:], n=n, seed=seed)


def iad(Xtrain, Xref_bkg, Xtest, seed=0, n=None):
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    return hgb_ensemble(Xref_bkg[:, 1:], Xtrain[sr, 1:], Xtest[:, 1:], n=n, seed=seed)


def supervised(Xsig, Xbkg, Xtest, seed=0, n=None):
    return hgb_ensemble(Xbkg[:, 1:], Xsig[:, 1:], Xtest[:, 1:], n=n, seed=seed, w1=len(Xbkg) / len(Xsig))


def cathode(Xtrain, Xtest, seed=0, n=None):
    """CATHODE (arXiv:2109.00546) reimplemented from the paper text; see cathode_flow.py for deviations."""
    import cathode_flow as CF
    blocks = int(os.environ.get("LHCO_FLOW_BLOCKS", "15"))
    epochs = int(os.environ.get("LHCO_FLOW_EPOCHS", "100"))
    lr = float(os.environ.get("LHCO_FLOW_LR", "1e-4"))
    batch = int(os.environ.get("LHCO_FLOW_BATCH", "256"))
    samp, kept = CF.train_and_sample(Xtrain, seed=seed, n_blocks=blocks, n_epochs=epochs, lr=lr, batch=batch,
                                     log=lambda s: print(s, flush=True))
    print("kept epochs", kept, flush=True)
    m = Xtrain[:, 0]
    sr = (m > SR[0]) & (m < SR[1])
    return hgb_ensemble(samp[:, 1:], Xtrain[sr, 1:], Xtest[:, 1:], n=n, seed=seed)
