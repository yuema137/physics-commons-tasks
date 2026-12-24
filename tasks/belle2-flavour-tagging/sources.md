# Sources for `task.md`

Version 1.1, 2026-12-23. All sources were read on that date.

- **"Own"** marks our own calculation or reading of the files.
- **"Pre-publication test"** marks checks we ran before publishing. The test and validation files were read in full; of the
  training file, all rows but only 14 of 397 columns.
- **"Small network"** is the model trained in that test: a transformer with 2 blocks and width 96, using the first 10 clusters, trained for 2
  epochs on 450,000 validation events and scored on 300,000 test events. It reaches ε ≈ 0.32 and is undertrained. The reference model
  was not trained.

## Dataset: https://zenodo.org/records/19632131

| Statement | Where read |
|---|---|
| Title, authors, date 2026-04-17, DOI, CC BY 4.0, latest version | API `https://zenodo.org/api/records/19632131`: `metadata`, `relations.version.is_last` |
| MC16rd, Run 1, signal B to invisible, "10 million" / 1 million / 1 million, 27 and 6 features, q = 1 for B⁰ | same, `metadata.description` |
| File sizes and MD5 | API `https://zenodo.org/api/records/19632131/files`: `size`, `checksum`. MD5 of the test and validation files confirmed on full downloads |
| 9,795,199 / 1,000,001 / 1,000,000 rows; 397 identical columns; `qrCombined` is 0 or 1 (test file) | own: remote read of the three parquet footers |
| `dxdiff`, `dydiff`, `dzdiff` always zero for track rank 1 | own: footer minimum and maximum over all row groups |
| Label counts 499,206 (test) and 500,278 (validation) | own: read of the `qrCombined` column |
| Test index: 639,797 distinct values, correlation with label −0.0022 | own: read of the label and index columns |
| No repeats within or between test and validation | own: pairs (`ptTracksRoe`, leading-track CMS momentum), all rows of both files |
| No repeats over all track and cluster columns (test, validation); none against training in leading-track kinematics and summed pT; 13 shared leading clusters | pre-publication test: exact comparison of column values; training file covered in the 14 columns read |
| Some identification columns depend on track charge | pre-publication test: without the charge columns, boosted trees (409,600 training and 409,600 test rows) still predict the label with AUC 0.625. The charge of the leading track can be predicted from its other 26 features with AUC 0.808 |
| Lepton-like stratum holds 49% of test events | pre-publication test: count on the test file |
| 10.4 of 31 real tokens per event; 23.59M average MACs without padding | pre-publication test: count of non-padded tokens in 300,000 test events, combined with our operation count |

## Public code: https://github.com/BenjaminSchwenker/tflat

| Statement | Where read |
|---|---|
| Commit `e11fa078…` (2026-06-26), latest when checked | `https://api.github.com/repos/BenjaminSchwenker/tflat/commits` |
| MIT licence | `LICENSE` |
| Bin edges, strict comparisons, N includes all events, squared dilution, `np.ceil` flavour rule | `evaluate.py`: `rbins`, `getwtf`, `geteeff`, last lines |
| `qrCombined` is the target | `trainer.py` (call to `fit`); `evaluate.py` (`target_variable`) |
| Hyperparameters, `seed: null`, 4 event features without `isPXDOn` | `config.yaml` |
| Seed never used | `trainer.py`, `fitter.py`, `model.py` (no reference to it) |
| Python 3.11.9, TensorFlow 2.21.0, Keras 3.14.1, about 1 day on an A100 | `README.md`: Setup, Note, Hardware Requirements |
| 2,302,741 parameters (2,301,131 trainable); 73,571,712 MACs | own: hand count from `model.py` and `config.yaml`. MACs cover dense layers and attention products only; not checked with a profiler |
| Test vector 11/14 and 9/14; σ(ε) formula | own: numpy check. On 200 synthetic samples the formula gave 0.00162 and the observed spread was 0.00154 |

## Papers and talks

| Statement | Source | Where read |
|---|---|---|
| CP uncertainty ∝ 1/√(N·ε_eff); ε_eff = Σ εᵢ(1 − 2wᵢ)² | https://arxiv.org/abs/2110.00790 | Sec. X, Results |
| Definitions of Δw and μ = Δε/(2ε); w(B⁰) is the share of true B⁰ tagged as B̄⁰ | same | page 21 and Eq. (1), page 22 |
| Seven bins and edges | https://arxiv.org/abs/2402.17260 | text around Eq. (3) |
| GFlaT 37.40 ± 0.43 ± 0.36%; category-based 31.68 ± 0.45% | same | Eq. (8) and the summary; also the abstract of arXiv:2501.17631 |
| 18% relative gain; S and C errors smaller by 8% and 7% | https://arxiv.org/abs/2501.17631 | main text, after the S and C results |
| TFlaT 43.4 ± 0.07, GFlaT 38.4 ± 0.07, simulated hadronic decays | https://agenda.linearcollider.org/event/10594/contributions/57307/ | abstract. It gives no percent sign; we read the values as percent |
| TFlaT 44.4% and GFlaT 38.4% on data; 50 million events; about 2 million parameters; gain with sample size; "margin for improvement"; independence of the signal decay | https://indico.cern.ch/event/1658909/contributions/7005457/ (PDF, 2026-03-31) | slides 5, 9, 10 and 14 |
| Architecture; index of inputs; basf2 distributes TFlaT | https://training.belle2.org/analysis/doc/TransformerFlavorTagger.html | "Algorithm", "How to use" |

## Levels and pre-publication test

| Statement | Where from |
|---|---|
| 1.5%, 4.7%, 12.3% smaller errors | own arithmetic: 1 − 1/√1.03, 1 − 1/√1.10, 1 − 1/√1.30, from the 1/√(N·ε_eff) scaling |
| TFlaT over GFlaT: 13% | own arithmetic: 43.4/38.4 from the conference abstract |
| 30% as the L4 threshold | choice made for this task, not a published value |
| 3% and 10% thresholds, all tolerances | choices made for this task, not published values |
| Correcting 1% of events gives +0.93% | pre-publication test: the sign of a random 1% of test events was set to the truth in the small network's predictions, 5 runs |
| Four averaged networks give +1.09% | pre-publication test: averages of 4 small networks against 5 single ones, 300,000 test events, paired bootstrap. The averages share members |
| Seed spread 0.43% of ε | pre-publication test: 5 seeds of the small network |
| About 3.8% measured gain needed for L2 | own estimate: 3% + 2.13 × 0.43% × √(2/3), seed term only, t for 4 degrees of freedom |
| 160 identification columns | own count from `config.yaml`: 16 per track × 10 tracks |

## Search for newer results

- INSPIRE, papers citing arXiv:2402.17260 (record 2762190): 41 results, titles read. No TFlaT or FlavorClass paper.
  Of four recent Belle II papers opened, arXiv:2612.04684, 2606.20797 and 2612.22334 use GFlaT; a search of the
  extracted text of 2611.40150 found no tagger mention.
- INSPIRE title searches and four web searches: no published score on the public test file.
- INSPIRE full-text search for "TFlaT" returned unrelated papers, so it is not evidence either way.

## Not verified

- Duplicates between the training file and the other files in the 383 training columns that were not read.
- Whether the 50-million-event collaboration sample contains the public test events.
- Agreement between published values and the FlavorClass sample; size of the seed spread; any information ceiling.
- A TFlaT value of 44.3% appears in search summaries of a student talk (Siegen, 2026). We could not open the PDF, so
  it is not used.

## Added in version 1.1

| Statement | Source |
|---|---|
| SHA-256 of the test and validation files | computed on full downloads whose MD5 equals the Zenodo value |
| Counts, label sums, no repeats in or between test and validation | `split_check.py --skip-training` on the full files. The training file was only checked on its last row group |
| Content digest, class counts of the test file | `check.py` on the full test file |
| `eps_public` agrees with the public program | public `evaluate.py` at the pinned commit against `check.py`, last 78,400 test events, random predictions with and without values on bin edges |
| Closed-form against bootstrap errors | our test, `CHANGELOG.md`; a small version is in `tests/test_check.py` |
| 2,302,741 parameters, 2,301,131 trainable | also printed by the public trainer in the smoke test of `reference/run_tflat.py` |
