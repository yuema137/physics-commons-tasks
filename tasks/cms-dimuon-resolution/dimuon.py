"""Shared library: correction tables, dimuon mass, peak fits. Used by check.py and reference/."""
import json
import math

import numpy as np
from scipy.signal import fftconvolve
from iminuit import Minuit

MMU = 0.1056583755
GAMMA_Z = 2.4955            # PDG 2026 edition, fixed in the Z line shape
M_Z_PDG = 91.1879           # PDG 2026 edition (used only for reporting)
M_JPSI_PDG = 3.096900
M_UPS1_PDG = 9.46040
# Scale target for the fitted BW mass parameter of the declared Z model (fit_z). The declared model
# (non-relativistic BW x Crystal Ball, no gamma*/Z interference, no parton-luminosity factor) returns a
# value below the pole mass even for a perfectly calibrated detector. The offset was measured once on
# TRAIN runs with the public Rochester UL2016 corrections applied (inclusive fit: 91.079 GeV), giving
# M_Z_TARGET = 91.08 GeV, i.e. an offset of -0.108 GeV from 91.1879 (PDG 2026). See task.md section 6.
M_Z_TARGET = 91.08

# --------------------------------------------------------------------------------------------
# Correction tables
# --------------------------------------------------------------------------------------------
TABLE_FORMAT = "cms-dimuon-resolution/correction-table/v1"
# v1.2: dxy and dz (impact parameters relative to the primary vertex) are no longer allowed. The primary vertex
# is fitted from the tracks of the event, including the partner muon, so they carry event information: on the
# training runs corr(mu1 dxy - dxybs, mu2 dxybs) = +0.18 (and +0.23 with the muons exchanged).
ALLOWED_FEATURES = ("eta", "phi", "charge", "pt", "relPtErr", "nTrackerLayers", "nStations",
                    "dxyErr", "dxybs", "dzErr", "tunepRelPt")
MAX_TABLES = 4
MAX_TOTAL_BINS = 20000
MAX_FEATURES_PER_TABLE = 4
MAX_LINEAR_PER_TABLE = 4
A_RANGE = (0.9, 1.1)        # multiplicative curvature factor
B_RANGE = (-0.01, 0.01)     # additive curvature term, 1/GeV
C_RANGE = (-10.0, 10.0)     # linear coefficients, 1/GeV per unit of the feature


def muon_features(d, i):
    """Allowed per-muon features of muon i (1 or 2) of a skim dict (lengths in cm, momenta in GeV)."""
    p = f"mu{i}_"
    f = {k: d[p + k].astype(np.float64) for k in
         ("eta", "phi", "charge", "pt", "nTrackerLayers", "nStations", "dxy", "dxyErr", "dxybs",
          "dz", "dzErr", "tunepRelPt")}
    f["relPtErr"] = (d[p + "ptErr"] / d[p + "pt"]).astype(np.float64)
    return f


def validate_table_doc(doc):
    """Raise ValueError with a reason if the correction document is not well formed."""
    if not isinstance(doc, dict) or doc.get("format") != TABLE_FORMAT:
        raise ValueError(f"'format' must be '{TABLE_FORMAT}'")
    tables = doc.get("tables")
    if not isinstance(tables, list) or not (1 <= len(tables) <= MAX_TABLES):
        raise ValueError(f"'tables' must be a list of 1..{MAX_TABLES} tables")
    total = 0
    for k, t in enumerate(tables):
        if not isinstance(t, dict):
            raise ValueError(f"table {k} is not an object")
        unknown = set(t) - {"features", "a", "b", "linear", "comment"}
        if unknown:
            raise ValueError(f"table {k}: unknown keys {sorted(unknown)}")
        feats = t.get("features")
        if not isinstance(feats, list) or not (1 <= len(feats) <= MAX_FEATURES_PER_TABLE):
            raise ValueError(f"table {k}: 'features' must list 1..{MAX_FEATURES_PER_TABLE} features")
        nb = 1
        names = []
        for f in feats:
            if not isinstance(f, dict):
                raise ValueError(f"table {k}: feature entries must be objects")
            name, edges = f.get("name"), f.get("edges")
            if name not in ALLOWED_FEATURES:
                raise ValueError(f"table {k}: feature '{name}' is not an allowed input")
            names.append(name)
            if not isinstance(edges, list) or len(edges) < 2:
                raise ValueError(f"table {k}: feature '{name}' needs >= 2 edges")
            e = np.asarray(edges, dtype=float)
            if not np.all(np.isfinite(e)) or np.any(np.diff(e) <= 0):
                raise ValueError(f"table {k}: edges of '{name}' must be finite and strictly increasing")
            nb *= len(edges) - 1
        if len(set(names)) != len(names):
            raise ValueError(f"table {k}: repeated feature")
        total += nb
        checks = [("a", t.get("a"), A_RANGE), ("b", t.get("b"), B_RANGE)]
        lin = t.get("linear", {})
        if not isinstance(lin, dict) or len(lin) > MAX_LINEAR_PER_TABLE:
            raise ValueError(f"table {k}: 'linear' must map at most {MAX_LINEAR_PER_TABLE} features to coefficient lists")
        for name, v in lin.items():
            if name not in ALLOWED_FEATURES or name == "charge":
                raise ValueError(f"table {k}: linear feature '{name}' is not allowed")
            checks.append((f"linear[{name}]", v, C_RANGE))
        for key, v, (lo, hi) in checks:
            if not isinstance(v, list) or len(v) != nb:
                raise ValueError(f"table {k}: '{key}' must be a flat list of {nb} numbers (C order over bins)")
            try:
                v = np.asarray(v, dtype=float)
            except (TypeError, ValueError):
                raise ValueError(f"table {k}: '{key}' must contain numbers only")
            if not np.all(np.isfinite(v)):
                raise ValueError(f"table {k}: '{key}' contains NaN or infinite values")
            if np.any(v < lo) or np.any(v > hi):
                raise ValueError(f"table {k}: '{key}' outside the allowed range [{lo}, {hi}]")
    if total > MAX_TOTAL_BINS:
        raise ValueError(f"total number of bins {total} exceeds {MAX_TOTAL_BINS}")


def apply_tables(doc, feats):
    """Return corrected pt for one muon collection. Tables are applied in order; each maps
    q/pt -> a * q/pt + b + sum_f c_f * x_f, with (a, b, c_f) looked up in the bin of the features
    (values outside the edges use the first/last bin, as in RoccoR). Binning on 'pt' uses the pt
    corrected by the previous tables; every other feature is the reconstructed NanoAOD value."""
    pt = feats["pt"].copy()
    q = feats["charge"]
    for t in doc["tables"]:
        cur = dict(feats)
        cur["pt"] = pt
        idx = np.zeros(len(pt), dtype=np.int64)
        for f in t["features"]:
            e = np.asarray(f["edges"], dtype=float)
            nb = len(e) - 1
            i = np.searchsorted(e, cur[f["name"]], side="right") - 1
            i = np.clip(i, 0, nb - 1)
            idx = idx * nb + i
        k = np.asarray(t["a"], dtype=float)[idx] * q / pt + np.asarray(t["b"], dtype=float)[idx]
        for name, c in t.get("linear", {}).items():
            k = k + np.asarray(c, dtype=float)[idx] * cur[name]
        if np.any(k * q <= 0):
            raise ValueError("correction flips the sign of the curvature for some muons")
        pt = q / k
    return pt


def identity_doc():
    return {"format": TABLE_FORMAT, "tables": [
        {"features": [{"name": "eta", "edges": [-2.4, 2.4]}], "a": [1.0], "b": [0.0]}]}


def sinh(x):
    """sinh computed in float64 and rounded to the dtype of x (v1.2.1; see skim.py). For float64 input, which is what
    corrected_mass passes for every score, this is np.sinh itself."""
    x = np.asarray(x)
    return np.sinh(x.astype(np.float64)).astype(x.dtype)


def pair_mass(pt1, eta1, phi1, pt2, eta2, phi2):
    def p4(pt, eta, phi):
        px, py, pz = pt * np.cos(phi), pt * np.sin(phi), pt * sinh(eta)
        return np.sqrt(px**2 + py**2 + pz**2 + MMU**2), px, py, pz
    e1, x1, y1, z1 = p4(pt1, eta1, phi1)
    e2, x2, y2, z2 = p4(pt2, eta2, phi2)
    return np.sqrt(np.maximum((e1 + e2) ** 2 - (x1 + x2) ** 2 - (y1 + y2) ** 2 - (z1 + z2) ** 2, 0))


def corrected_mass(d, doc):
    f1, f2 = muon_features(d, 1), muon_features(d, 2)
    p1 = apply_tables(doc, f1) if doc is not None else f1["pt"]
    p2 = apply_tables(doc, f2) if doc is not None else f2["pt"]
    return pair_mass(p1, f1["eta"], f1["phi"], p2, f2["eta"], f2["phi"]), p1, p2


# --------------------------------------------------------------------------------------------
# Fits (binned Poisson likelihood)
# --------------------------------------------------------------------------------------------
def _cb_bw_shape(x, M, sigma, alpha, n, gamma, grid):
    """Breit-Wigner (non-relativistic, width gamma) convolved with a Crystal Ball resolution
    (Gaussian core sigma, low-side power-law tail alpha, n). Evaluated numerically on grid."""
    # Crystal Ball in t = (x - mu) / sigma
    dx = grid[1] - grid[0]
    u = np.arange(-25, 25 + 1e-9, dx)  # resolution kernel support in GeV, centred at 0
    t = u / sigma
    A = (n / alpha) ** n * np.exp(-alpha**2 / 2)
    B = n / alpha - alpha
    with np.errstate(over="ignore", invalid="ignore", divide="ignore"):
        cb = np.where(t > -alpha, np.exp(-t**2 / 2), A * np.power(np.maximum(B - t, 1e-300), -n))
    cb /= cb.sum()
    bw = (gamma / 2 / np.pi) / ((grid - M) ** 2 + gamma**2 / 4)
    conv = fftconvolve(bw, cb, mode="same")
    return np.interp(x, grid, conv)


class PeakFit:
    """Fit of a dimuon mass peak.

    shape 'z'  : BW(Gamma_Z fixed) x Crystal Ball + exponential background, window [75, 105] GeV.
                 Free: M, sigma, alpha, n, signal fraction, slope.
    shape 'onia': Gaussian + Crystal-Ball-free core is not needed for scale checks; a Gaussian
                 signal plus linear background, used only for the peak position.
    """

    def __init__(self, m, lo, hi, nbins, shape, start, weights=None, counts=None):
        self.lo, self.hi = lo, hi
        if counts is not None:
            self.counts = np.asarray(counts, dtype=float)
            edges = np.linspace(lo, hi, nbins + 1)
            self.n_events = int(round(self.counts.sum()))
        else:
            sel = (m > lo) & (m < hi)
            self.n_events = int(sel.sum())
            w = None if weights is None else weights[sel]
            self.counts, edges = np.histogram(m[sel], bins=nbins, range=(lo, hi), weights=w)
        self.centres = 0.5 * (edges[1:] + edges[:-1])
        self.width = edges[1] - edges[0]
        self.shape = shape
        self.start = start
        if shape == "z":
            self.grid = np.arange(lo - 30, hi + 30, 0.02)

    def expected(self, p):
        N = self.counts.sum()
        x = self.centres
        if self.shape == "z":
            M, s, al, n, fs, sl = p
            sig = _cb_bw_shape(x, M, s, al, n, GAMMA_Z, self.grid)
            sig = sig / (sig.sum() * self.width)
            bkg = np.exp(sl * (x - self.lo))
            bkg = bkg / (bkg.sum() * self.width)
            return N * self.width * (fs * sig + (1 - fs) * bkg)
        M, s, fs, sl = p
        sig = np.exp(-0.5 * ((x - M) / s) ** 2)
        sig = sig / (sig.sum() * self.width)
        bkg = 1 + sl * (x - 0.5 * (self.lo + self.hi))
        bkg = np.maximum(bkg, 1e-9)
        bkg = bkg / (bkg.sum() * self.width)
        return N * self.width * (fs * sig + (1 - fs) * bkg)

    def nll(self, *p):
        mu = np.maximum(self.expected(p), 1e-12)
        c = self.counts
        return 2 * np.sum(mu - c + np.where(c > 0, c * np.log(np.where(c > 0, c, 1) / mu), 0))

    def fit(self):
        if self.shape == "z":
            names = ("M", "sigma", "alpha", "n", "fsig", "slope")
            m = Minuit(self.nll, *self.start, name=names)
            m.limits["M"] = (self.lo + 5, self.hi - 5)
            m.limits["sigma"] = (0.2, 6)
            m.limits["alpha"] = (0.3, 5)
            m.limits["n"] = (1.01, 50)
            m.limits["fsig"] = (0.5, 1.0)
            m.limits["slope"] = (-0.5, 0.2)
        else:
            names = ("M", "sigma", "fsig", "slope")
            m = Minuit(self.nll, *self.start, name=names)
            m.limits["M"] = (self.lo, self.hi)
            m.limits["sigma"] = (0.002, 1.0)
            m.limits["fsig"] = (0.0, 1.0)
            m.limits["slope"] = (-2 / (self.hi - self.lo), 2 / (self.hi - self.lo))
        m.errordef = Minuit.LIKELIHOOD * 2  # nll is -2 log L
        m.strategy = 1
        m.migrad()
        if not m.valid:
            m.migrad()
        self.minuit = m
        self.values = dict(zip(names, m.values))
        self.errors = dict(zip(names, m.errors))
        self.chi2 = float(self.nll(*m.values))
        self.ndf = len(self.counts) - len(names)
        self.valid = bool(m.valid)
        return self


def fit_z_window(m, lo=75.0, hi=105.0, nbins=120, start=None, weights=None, counts=None):
    """Version 1.0 Z fit: only masses inside [lo, hi] enter. Kept for reference/pilot.py (reproducibility of
    the pilot table); NOT used for scoring since v1.1 (a correction could push pairs out of the window)."""
    start = start or (91.0, 1.5, 1.5, 3.0, 0.98, -0.05)
    return PeakFit(m, lo, hi, nbins, "z", start, weights, counts).fit()


# ---- v1.1 scoring fit -----------------------------------------------------------------------
# The scored pair set is fixed independently of the submission (Z_SET_WINDOW on the Rochester-corrected
# mass, see check.py). ALL pairs of that set enter the fit: masses in [75, 105] GeV in 120 bins, masses below
# and above in one underflow and one overflow bin, whose expectations are the model integrals outside the
# window. The model is normalised on the set window [70, 110] GeV (the convolution itself is computed on
# [45, 135]); pairs whose corrected mass leaves [70, 110] stay in the underflow/overflow counts. Pushing pairs
# out of the window therefore has to be explained by the line shape instead of disappearing.
Z_HIST = (75.0, 105.0, 120)
Z_SET_WINDOW = (70.0, 110.0)
_ZG_STEP = 0.025
_ZG = np.arange(Z_HIST[0] - 30 + _ZG_STEP / 2, Z_HIST[1] + 30, _ZG_STEP)          # grid centres, 45..135
_ZG_BIN = np.floor((_ZG - Z_HIST[0]) / ((Z_HIST[1] - Z_HIST[0]) / Z_HIST[2])).astype(np.int64)
_ZG_BIN = np.clip(_ZG_BIN, -1, Z_HIST[2]) + 1                                   # 0 = under, nb+1 = over
_ZG_IN = (_ZG > Z_SET_WINDOW[0]) & (_ZG < Z_SET_WINDOW[1])


def z_counts(m, weights=None):
    lo, hi, nb = Z_HIST
    ib = np.floor((m - lo) / ((hi - lo) / nb)).astype(np.int64)
    ib = np.clip(ib, -1, nb) + 1
    return np.bincount(ib, weights=weights, minlength=nb + 2).astype(float)


# v1.2: tail parameters (alpha, n) of the Crystal Ball kernel, fixed per max|eta| category for the SCORING fits.
# Fitted once on the TRAIN runs with the public Rochester correction (reference/derive_tails.py). With free tails
# the core width could be traded against the tails; n sat at its lower bound 1.01 for every table we fitted.
Z_TAILS = ((1.7391, 1.0100), (1.7775, 1.0100), (1.6494, 1.4310))


class ZTailFit:
    """BW(Gamma_Z fixed) x Crystal Ball + exponential background, binned Poisson likelihood on 120 bins in
    [75, 105] GeV plus underflow and overflow bins. Free: M, sigma, alpha, n, fsig, slope; with tails=(alpha, n)
    the two tail parameters are fixed (v1.2 scoring fits)."""

    def __init__(self, counts, start, tails=None):
        self.counts = np.asarray(counts, dtype=float)
        self.start = list(start)
        self.tails = tails
        if tails is not None:
            self.start[2], self.start[3] = tails
        self.n_events = int(round(self.counts.sum()))

    def expected(self, p):
        M, s, al, n, fs, sl = p
        sig = _cb_bw_shape(_ZG, M, s, al, n, GAMMA_Z, _ZG)
        sig = np.maximum(sig, 0)[_ZG_IN]
        sig = sig / sig.sum()
        bkg = np.exp(sl * (_ZG[_ZG_IN] - Z_HIST[0]))
        bkg = bkg / bkg.sum()
        dens = fs * sig + (1 - fs) * bkg
        return self.counts.sum() * np.bincount(_ZG_BIN[_ZG_IN], weights=dens, minlength=Z_HIST[2] + 2)

    def nll(self, *p):
        return PeakFit.nll(self, *p)

    def fit(self):
        names = ("M", "sigma", "alpha", "n", "fsig", "slope")
        m = Minuit(self.nll, *self.start, name=names)
        m.limits["M"] = (80, 100)
        m.limits["sigma"] = (0.2, 6)
        m.limits["alpha"] = (0.3, 5)
        m.limits["n"] = (1.01, 50)
        m.limits["fsig"] = (0.5, 1.0)
        m.limits["slope"] = (-0.5, 0.2)
        if self.tails is not None:
            m.fixed["alpha"] = True
            m.fixed["n"] = True
        m.errordef = Minuit.LIKELIHOOD * 2
        m.strategy = 1
        m.migrad()
        if not m.valid:
            m.migrad()
        self.minuit = m
        self.values = dict(zip(names, m.values))
        self.errors = dict(zip(names, m.errors))
        self.chi2 = float(self.nll(*m.values))
        self.ndf = len(self.counts) - len(names) + (2 if self.tails is not None else 0)
        self.valid = bool(m.valid)
        return self


def fit_z(m, start=None, weights=None, counts=None, tails=None):
    """Fit of the masses m of a FIXED pair set (all of them enter, see ZTailFit). tails=(alpha, n) fixes the
    Crystal Ball tail (v1.2 scoring fits use Z_TAILS of the category); tails=None leaves it free."""
    start = start or (91.0, 1.5, 1.5, 3.0, 0.97, -0.05)
    c = counts if counts is not None else z_counts(m, weights)
    return ZTailFit(c, start, tails).fit()


def z_hist_by_unit(m, unit_index, n_units):
    """Underflow + window bins + overflow of m for every unit (row) -> array [n_units, nbins + 2]."""
    lo, hi, nb = Z_HIST
    ib = np.clip(np.floor((m - lo) / ((hi - lo) / nb)).astype(np.int64), -1, nb) + 1
    H = np.zeros((n_units, nb + 2))
    np.add.at(H, (unit_index, ib), 1.0)
    return H


def correction_size(doc, d, i):
    """Per-muon size of the correction of muon i: |delta(q/pt)| / |q/pt| and the same in units of relPtErr."""
    f = muon_features(d, i)
    pc = apply_tables(doc, f) if doc is not None else f["pt"]
    k0 = f["charge"] / f["pt"]
    dk = np.abs(f["charge"] / pc - k0)
    r = dk / np.abs(k0)
    return r, r / f["relPtErr"]


RESPONSE_STEP = 0.05


def response_slope(doc, d, i, h=RESPONSE_STEP):
    """Local response of the correction for muon i: d ln pt' / d ln pt, by a central difference with the
    reconstructed pt scaled by exp(+-h) and every other feature held at its value. A correction that uses only
    other measurements of the muon has slope 1 up to terms that average out; a momentum prior does not."""
    f = muon_features(d, i)
    up, dn = dict(f), dict(f)
    up["pt"] = f["pt"] * math.exp(h)
    dn["pt"] = f["pt"] * math.exp(-h)
    return (np.log(apply_tables(doc, up)) - np.log(apply_tables(doc, dn))) / (2 * h), f["pt"]


def fit_onia(m, lo, hi, M0, s0, nbins=80, weights=None):
    return PeakFit(m, lo, hi, nbins, "onia", (M0, s0, 0.6, 0.0), weights).fit()


def skim_digest(d):
    """Content hash of a skim dict (independent of the npz container)."""
    import hashlib
    h = hashlib.sha256()
    for k in sorted(d):
        h.update(k.encode())
        h.update(str(d[k].dtype).encode())
        h.update(np.ascontiguousarray(d[k]).tobytes())
    return h.hexdigest()


def load_skim(path):
    with np.load(path) as z:
        return {k: z[k] for k in z.files}


def subset(d, mask):
    return {k: v[mask] for k, v in d.items()}


def load_json(path):
    with open(path) as f:
        return json.load(f)
