"""Reference reader: convert one source folder of Zenodo record 12103135 into a compact .npz.

Usage: python -I reference/convert.py <extracted_source_dir> <h5_name> <source_tag> <out.npz>

Reads only the public files (HDF5 + the four feature .txt files); never executes downloaded code.
The 128x128 *_img groups are skipped (they are a re-rendering of HITS_bot / HITS_top).

Output arrays (row i corresponds to event key ev_{i+1}; row i of the .txt files):
  event_id      str   "<source_tag>/ev_<k>"
  hits_bot      float32[N,121]   S1 bottom-array hit pattern (PE per PMT)
  hits_top      float32[N,127]   S2 top-array hit pattern (PE per PMT)
  s1_raw, s2_raw, s1_hits, s2_hits   float32 concatenated waveforms, 10 ns samples
  s1_off, s2_off  int64[N+1]     offsets into the concatenated waveforms
  ppeakS1, ppeakS2  float64[N,8] pT0, pA, pH, pHT, pL, pL90, pRMSW, pHTL
  pbot, ptop    float64[N]
"""
import sys
import numpy as np
import h5py


def main(src, h5name, tag, out):
    g = h5py.File(f"{src}/{h5name}", "r")
    n = len(g["HITS_bot"])
    keys = [f"ev_{i}" for i in range(1, n + 1)]
    assert set(keys) == set(g["HITS_bot"].keys()), "unexpected event keys"
    p1 = np.loadtxt(f"{src}/ppeakS1.txt")
    p2 = np.loadtxt(f"{src}/ppeakS2.txt")
    pb = np.loadtxt(f"{src}/pbot.txt")
    pt = np.loadtxt(f"{src}/ptop.txt")
    assert len(p1) == len(p2) == len(pb) == len(pt) == n, (len(p1), n)
    hb = np.stack([g["HITS_bot"][k][()] for k in keys]).astype(np.float32)
    ht = np.stack([g["HITS_top"][k][()] for k in keys]).astype(np.float32)
    # row alignment check: sum of hit patterns equals pbot / ptop
    assert np.allclose(hb.sum(1), pb, rtol=1e-4, atol=1e-3)
    assert np.allclose(ht.sum(1), pt, rtol=1e-4, atol=1e-3)
    outd = dict(event_id=np.array([f"{tag}/{k}" for k in keys]), hits_bot=hb, hits_top=ht,
                ppeakS1=p1, ppeakS2=p2, pbot=pb, ptop=pt)
    for grp, name in [("peakS1_raw", "s1_raw"), ("peakS2_raw", "s2_raw"),
                      ("peakS1_onlyhits", "s1_hits"), ("peakS2_onlyhits", "s2_hits")]:
        w = [g[grp][k][()].astype(np.float32) for k in keys]
        off = np.zeros(n + 1, np.int64)
        off[1:] = np.cumsum([len(x) for x in w])
        outd[name] = np.concatenate(w)
        outd[name[:2] + "_off" if name.endswith("raw") else name + "_off"] = off
    np.savez(out, **outd)
    print(tag, n, "events written to", out)


if __name__ == "__main__":
    main(*sys.argv[1:5])
