"""Scan for non-physics differences between background and signal files (format artifacts)."""
import sys, os, numpy as np, h5py
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reader
for name in ["background"] + reader.SIGNALS:
    with h5py.File(os.path.join(reader.DATA, reader.FILES[name]), "r") as f:
        p = f["Particles"][:300000]
    x = p[:, :, :3]
    f32 = np.mean(x.astype(np.float32).astype(np.float64) == x)
    f16 = np.mean(x.astype(np.float16).astype(np.float64) == x)
    occ = (p[:, :, 3] > 0)
    # padding consistency: empty slot must be all zeros
    padbad = np.mean(np.any(x[~occ] != 0, axis=-1)) if (~occ).any() else 0
    zero_pt_occ = np.mean(p[:, :, 0][occ] == 0)
    met_eta = np.unique(p[:, 0, 1])[:5]
    # sorting of objects by pT within type
    def sorted_frac(a, b):
        pt = p[:, a:b, 0]; return np.mean(np.all(np.diff(pt, axis=1) <= 0, axis=1))
    print(f"{name:12s} n300k f32-exact={f32:.4f} f16-exact={f16:.4f} pad-nonzero={padbad:.2e} occ-pt0={zero_pt_occ:.2e} "
          f"MET-eta={met_eta} sorted e/mu/j={sorted_frac(1,5):.4f}/{sorted_frac(5,9):.4f}/{sorted_frac(9,19):.4f} "
          f"phi[min,max]=[{x[:,:,2][occ].min():.4f},{x[:,:,2][occ].max():.4f}] "
          f"eta e max={np.abs(x[:,1:5,1]).max():.3f} mu={np.abs(x[:,5:9,1]).max():.3f} j={np.abs(x[:,9:,1]).max():.3f} "
          f"minpt e/mu/j={x[:,1:5,0][occ[:,1:5]].min():.2f}/{x[:,5:9,0][occ[:,5:9]].min():.2f}/{x[:,9:,0][occ[:,9:]].min():.2f} "
          f"maxlep={np.mean(np.maximum(x[:,1:5,0].max(1),x[:,5:9,0].max(1))>=23):.4f} "
          f"mean n_e/mu/j={occ[:,1:5].sum(1).mean():.3f}/{occ[:,5:9].sum(1).mean():.3f}/{occ[:,9:].sum(1).mean():.3f}")
