"""Reference reader: loads the pinned LHCO R&D feature files and builds the CATHODE baseline features.

Features (CATHODE convention, arXiv:2109.00546): jets ordered by jet mass, J1 = lighter jet.
  mjj [TeV], mj1 [TeV] (lighter jet mass), dmj [TeV] = m_heavy - m_light, tau21_j1, tau21_j2.
"""
import hashlib
import numpy as np
import pandas as pd

RND_FILE = "events_anomalydetection_v2.features.h5"
EXTRA_FILE = "events_anomalydetection_qcd_extra_inneronly_features.h5"
SR = (3.3, 3.7)  # TeV
FEATURES = ["mj1", "dmj", "tau21_j1", "tau21_j2"]


def baseline_features(df):
    p1 = df[["pxj1", "pyj1", "pzj1"]].to_numpy(np.float64)
    p2 = df[["pxj2", "pyj2", "pzj2"]].to_numpy(np.float64)
    m1 = df["mj1"].to_numpy(np.float64)
    m2 = df["mj2"].to_numpy(np.float64)
    e1 = np.sqrt((p1 ** 2).sum(1) + m1 ** 2)
    e2 = np.sqrt((p2 ** 2).sum(1) + m2 ** 2)
    pj = p1 + p2
    mjj = np.sqrt(np.maximum((e1 + e2) ** 2 - (pj ** 2).sum(1), 0.0))
    with np.errstate(divide="ignore", invalid="ignore"):
        t21a = np.nan_to_num(df["tau2j1"].to_numpy() / df["tau1j1"].to_numpy(), nan=0.0, posinf=0.0)
        t21b = np.nan_to_num(df["tau2j2"].to_numpy() / df["tau1j2"].to_numpy(), nan=0.0, posinf=0.0)
    light_is_1 = m1 <= m2
    out = pd.DataFrame({
        "mjj": mjj / 1000.0,
        "mj1": np.where(light_is_1, m1, m2) / 1000.0,
        "dmj": np.abs(m2 - m1) / 1000.0,
        "tau21_j1": np.where(light_is_1, t21a, t21b),
        "tau21_j2": np.where(light_is_1, t21b, t21a),
    })
    return out


def unit_hash(prefix, idx):
    """Deterministic public hash used to assign units to split pools."""
    return np.array([int(hashlib.sha256(f"{prefix}:{i}".encode()).hexdigest()[:12], 16) for i in idx],
                    dtype=np.int64)


def load(data_dir):
    rnd = pd.read_hdf(f"{data_dir}/{RND_FILE}")
    extra = pd.read_hdf(f"{data_dir}/{EXTRA_FILE}")
    f_rnd = baseline_features(rnd)
    f_rnd["label"] = rnd["label"].to_numpy().astype(np.int8)
    f_extra = baseline_features(extra)
    return f_rnd, f_extra
