"""Jet-level and constituent-level features computed only from the allowed inputs (constituent four-vectors)."""
import numpy as np


def constituent_kinematics(p4):
    """p4: float32[N, C, 4] (E, px, py, pz). Returns pt, eta, phi, mask arrays of shape [N, C]."""
    E, px, py, pz = (p4[..., i].astype(np.float64) for i in range(4))
    mask = E > 0
    pt = np.hypot(px, py)
    with np.errstate(divide="ignore", invalid="ignore"):
        eta = np.where(mask, np.arcsinh(np.where(pt > 0, pz / np.where(pt > 0, pt, 1), 0)), 0.0)
    phi = np.where(mask, np.arctan2(py, px), 0.0)
    return pt, eta, phi, mask


def jet_p4(p4):
    return p4.astype(np.float64).sum(axis=1)  # [N, 4]


def jet_kinematics(p4):
    J = jet_p4(p4)
    E, px, py, pz = J.T
    pt = np.hypot(px, py)
    eta = np.arcsinh(pz / pt)
    phi = np.arctan2(py, px)
    m = np.sqrt(np.clip(E**2 - px**2 - py**2 - pz**2, 0, None))
    return pt, eta, phi, m, E


def nuisance_features(p4):
    """Variables that should carry no top/QCD information by construction of the sample: jet pT, eta, phi."""
    pt, eta, phi, _, _ = jet_kinematics(p4)
    return np.stack([pt, eta, phi], axis=1)


def high_level_features(p4, n_ecf=40):
    """Standard substructure observables: mass, multiplicity, girth, pT_D, ECF ratios C2, D2 (beta=1), e3 ratio."""
    pt_j, eta_j, phi_j, m_j, _ = jet_kinematics(p4)
    pt, eta, phi, mask = constituent_kinematics(p4)
    nconst = mask.sum(1)
    deta = eta - eta_j[:, None]
    dphi = (phi - phi_j[:, None] + np.pi) % (2 * np.pi) - np.pi
    dr = np.hypot(deta, dphi) * mask
    z = pt / pt.sum(1, keepdims=True)
    girth = (z * dr).sum(1)
    ptd = np.sqrt((z**2).sum(1))
    lead = z[:, 0]
    # energy correlation functions on the leading n_ecf constituents (beta = 1)
    zc = z[:, :n_ecf]
    ec, pc = deta[:, :n_ecf], dphi[:, :n_ecf]
    d_eta = ec[:, :, None] - ec[:, None, :]
    d_phi = (pc[:, :, None] - pc[:, None, :] + np.pi) % (2 * np.pi) - np.pi
    R = np.hypot(d_eta, d_phi)
    zz = zc[:, :, None] * zc[:, None, :]
    e2 = 0.5 * (zz * R).sum((1, 2))
    # e3 = sum_{i<j<k} z_i z_j z_k R_ij R_jk R_ki = (1/6) sum_{ijk}
    zR = zc[:, :, None] * R  # [N, i, j]
    e3 = np.einsum("nij,njk,nki,ni,nj,nk->n", R, R, R, zc, zc, zc, optimize=True) / 6.0
    with np.errstate(divide="ignore", invalid="ignore"):
        c2 = np.nan_to_num(e3 / e2**2)
        d2 = np.nan_to_num(e3 / e2**3)
    del zR
    return np.stack([m_j, nconst, girth, ptd, lead, e2, e3, c2, d2, pt_j], axis=1)


HL_NAMES = ["mass", "nconst", "girth", "ptd", "lead_frac", "e2", "e3", "C2", "D2", "jet_pt"]
