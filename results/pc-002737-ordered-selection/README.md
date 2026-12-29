# PC-2737 — an ordered selection, not global uniqueness

Read **PC-2737-r37.txt first**, then **PC-2737-r36.txt**, with the numbered mathematical extracts in **APPENDIX.txt** (Chinese, UTF-8). These are edited for presentation and privacy, not raw research records. The result concerns every real parameter in [0, 1/2]. Uniqueness inside a contraction ball only glues the branch. The argument does not classify all solutions.

**Correction.** The old AQ adjacent-cell sum, its pass judgment and the combined two-direction minimum are withdrawn. In r34 §3, r35 §3 and all references to them, use r37. With output i fixed, sum over legal input j; the input projection uses 2 T(F_i) p_{e,1}(G_j), restoring c_j/c_i. Do not transpose i,j. See `2737_direction-r37.log` for the two underestimates. The obsolete projection checker is not distributed. The sole import change in `2737_recheck.py` points its table and interpolation helpers at `2737_bcheck_r37`; its historical log predates this change. Treat older filenames, trial estimates and hashes in the extracts as historical, not current instructions.

## Recheck the fixed data

Tested on macOS arm64, Python 3.9.6, NumPy 2.0.2, python-flint 0.6.0 (Arb), Apple clang 21. Use a separate working copy, with the two Python packages installed in your environment. `2737_deps` in the notes just denotes a local package directory. Keep assertions enabled; do not use `-O`. From this directory:

```sh
python3 -B 2737_sign.py 2737_surface44.dat
python3 -B 2737_fullcheck_r37.py
python3 -B 2737_envelope.py
for n in bins dct inverse; do
  clang++ -std=c++20 -O3 -dynamiclib -ftrapv "2737_$n.cpp" -o "2737_$n.dylib" || exit 1
done
python3 -B 2737_bcheck_r37.py tensor
python3 -B 2737_recheck.py
```

Read both directions on both segments, not just the exit code:

| s | QA margin | AQ margin | low matrix row difference | eighth feedback |
|---|---:|---:|---:|---:|
| [0,.8] | .010014827901118536 | .010188966886541492 | 5.028732e-7 or less | .334891935 |
| [.8,1] | .010024927900599070 | .010355874994228898 | 5.023880e-7 or less | .784045583 |

Each margin must exceed .007; the feedback bounds are .47 and .82 respectively. Check the stronger printed estimates used by r37, including the factor masses and degree-32 residuals. With the stated allowances the smallest margin exceeds .006044 after subtraction. Tensor peak magnitudes: 563595 and 367643. Fixed reciprocal product defect: 46 units of 1e-16. Historical timestamps are not expected to match.

The three tables below are inputs, not outputs to overwrite. SHA256 is over raw files concatenated in ascending zero-padded order, without separators.

| Files | SHA256 |
|---|---|
| `2737_samples/row000.npy` through `row240.npy` | `6bbc77057a8206a40c07fc83ef2536b56e521585bfb48e6a3d86bf20c0385cc1` |
| `2737_btable/m000.npz` through `m224.npz` | `a9f3bcf721f4f5acf517d02d20215f19e07b7cc966e63df6c4f79dbd303da2ea` |
| `2737_dnodes/d000.npy` through `d224.npy` | `1fad886b9e396f40280a591fa07ed8784712e71f0903d47df645dddddd884529` |

For the other analytic estimates and supporting computations use the r36 index and the appendix, especially r12–22, r24–35. The checks above neither regenerate the data nor verify the analytic argument automatically. Do not run generators over the supplied tables. In particular `2737_inverse.py` is imported, not executed. Exploratory generation paths such as `2737_proxy.py generate` depend on unbundled `2737_low.py`; they are not needed to check the fixed proxy. No native binaries or third-party packages are included.

## Credit and disclosure

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-002737/); [Huang, Tong and Zheng](https://arxiv.org/abs/2608.13134); [Xinglang Zhang and Zhiqing Cui, PCR-9735](https://openrsi.foundation/openrsi-physics/commons/r/PCR-9735/) and [their proof, including the diagonal correction](https://github.com/DelicateNorman/pc-2737/blob/3089381c0cb8cf80853e1e842220ff26632b7588/submission/proof.md). We use their local wedge calculation, not a selection from their connected family.

AI-generated research, proof and code with AI-assisted review and preparation. `trace/research.jsonl` contains eight selected timestamped tool pairs, with shortened excerpts and paths removed. It is not a complete transcript. Numerical logs are supporting calculation records, not a substitute for the trajectory.
