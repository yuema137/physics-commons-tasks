# Electronic- vs nuclear-recoil discrimination in released XENON1T-like simulated events

## 1. Summary

| Field | Value |
|---|---|
| Task id | `xenon1t-er-nr` |
| Title | ER leakage at 50 % NR acceptance, in fixed S1 bins, on released PaX-simulated XENON1T events |
| Field | dark matter direct detection (liquid-xenon dual-phase TPC) |
| Kind | `classification` |
| Data origin | `released simulation` (Zenodo 12103135, used as released; no events are generated for this task) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.1, 2026-12-27 (the plausibility floor no longer blocks a verified result; wording; scores and scoring line unchanged; section 15); 1.0, 2026-12-18 |

## 2. Statement

A liquid-xenon time projection chamber sees each particle interaction twice: a prompt scintillation flash (S1) and
a delayed, amplified ionization signal (S2). A WIMP would scatter off a xenon nucleus (nuclear recoil, NR), while
the dominant background scatters off electrons (electronic recoil, ER). At the same S1, NR produce less charge, so
the ratio S2/S1 separates them; the residual ER events that fall into the NR region ("leakage") set the background
of the search. The task: given the detector-level record of each simulated event (pulse waveforms, PMT hit patterns,
pulse features, drift time), output a score, and we measure the fraction of ER events that pass a cut keeping 50 %
of the NR events at each S1.

**Why it matters.** At fixed exposure, the ER background in the signal region is proportional to the leakage, so a
lower leakage at the same NR acceptance directly improves WIMP sensitivity at the high-mass end, where ER
background dominates. This task asks whether information beyond the classic lifetime-corrected S2/S1 band (pulse
shapes, hit-pattern position information) reduces leakage, in the simulation released with arXiv:2406.10372.
Any result here is a statement about this PaX simulation, not about the XENON1T detector.

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo |
| Record and version | record 12103135, DOI 10.5281/zenodo.12103135 (concept 10.5281/zenodo.12103134); the record is the only version, published 2024-06-18, files last modified 2024-06-19 |
| Files used | `ER.tar.xz`, `mDM500GeV.tar.xz`, `RN.tar.xz` (and `cs1cs2.tar.xz` for context only); md5 (as on Zenodo) and SHA-256 of the archives and every extracted member in `data_manifest.json` |
| Size to download | 1.12 GB compressed (measured); 18 GB extracted (the HDF5 files contain 128x128 image renderings that the task does not need) |
| License | CC-BY-4.0 (as stated on the record) |
| Required citations | dataset DOI 10.5281/zenodo.12103135 (A. D. Perez); D. E. López-Fogliani, A. D. Perez, R. Ruiz de Austri, "Insights into Dark Matter Direct Detection Experiments: Decision Trees versus Deep Learning", arXiv:2406.10372 (JCAP version per arXiv v2); the simulator PaX, https://github.com/XENON1T/pax |
| How results may be described | "on the released simulated XENON1T-like events of López-Fogliani, Perez and Ruiz de Austri (Zenodo 12103135), generated with the public XENON1T PaX simulator". Never "XENON1T data", "a XENON measurement" or "the XENON1T ER rejection". The simulation is not used by the XENON collaboration in its analyses (stated in the paper, section 3). |
| Local footprint | archives kept (1.1 GB) plus `data/derived/*.npz` (0.5 GB, made by `reference/convert.py`); the 18 GB extraction was deleted after checking that every reference reproduces bit-for-bit from the .npz files |
| Download command | `curl -L -C - -o <f> https://zenodo.org/api/records/12103135/files/<f>/content` for `<f>` in the files above; check md5 against the Zenodo API; `tar -xJf` |
| Reference reader | `reference/convert.py` (HDF5 + feature .txt -> compact .npz, asserts row alignment), `reference/common.py` |

Contents (verified by reading the files): each source folder holds one HDF5 file with groups `HITS_bot` (121
PMT values; S1 bottom-array hit pattern), `HITS_top` (127; S2 top-array hit pattern), `*_img` (128x128 renderings of
the two patterns), `peakS1_raw/onlyhits`, `peakS2_raw/onlyhits` (summed waveforms of the largest S1 and S2, 10 ns
samples, variable length), with keys `ev_1..ev_N`, and four text files `ppeakS1.txt`, `ppeakS2.txt` (8 features: pT0,
pA, pH, pHT, pL, pL90, pRMSW, pHTL), `pbot.txt`, `ptop.txt`, where row k-1 is `ev_k` (checked: `pbot` equals the sum
of `HITS_bot` for every event). Events: ER 35,549, WIMP 500 GeV 32,015, radiogenic neutrons 2,610.

**Which signal the hit patterns belong to.** The authors' notebook `data2024/Read-the-h5.ipynb` describes both
`HITS_bot` and `HITS_top` as "S1 hitpatterns for the bottom PMTs", which is evidently a copy-paste (the `HITS_top` line
also says 121 PMTs while the array has 127). The paper (sections 2 and 3.1) says only "bottom" and "top" hit patterns,
and states that the x-y position comes from the S2 top-array pattern. The authors' `Read-the-compressed-features.ipynb`
labels the sums as "sum(hits bot) (~s1)" and "sum(hits top) (~s2)". The data settle it: the sum of `HITS_bot` is
0.83 (5–95 %: 0.61–0.97) of the S1 area and 0.012 of the S2 area, while the sum of `HITS_top` is 0.634 (0.61–0.66)
of the S2 area for ER, with the same values for NR and neutrons (a constant top-array fraction of S2 light).
So `HITS_bot` = S1 bottom-array pattern and `HITS_top` = S2 top-array pattern. The generation code that wrote the
files is not in the public repository, so this is established from the files and the authors' labels, not from
their code. There are no
truth energies, interaction positions or corrected cS1/cS2 per event. The `cs1cs2` folder has cS1/cS2 lists with
different counts (ER 67,300, WIMP 500 GeV 35,477) and is not event-aligned with the event-level files; it is not used.

### 3a. New simulation

Not applicable. No events are generated; by project decision the task uses the released events only.

## 4. Inputs and outputs

### Allowed inputs

| Field | Shape and units | Notes |
|---|---|---|
| `HITS_bot` | float[121], PE per PMT | S1 hit pattern on the bottom array (sum ≈ 0.83 × S1 area); raw or normalized |
| `HITS_top` | float[127], PE per PMT | S2 hit pattern on the top array (sum ≈ 0.63 × S2 area; carries x-y position); raw or normalized |
| `*_img` groups | float[16384] | allowed (same information as the hit patterns) |
| `peakS1_raw`, `peakS1_onlyhits`, `peakS2_raw`, `peakS2_onlyhits` | float32[L], PE per 10 ns sample | any preprocessing |
| `ppeakS1.txt`, `ppeakS2.txt` columns pA, pH, pHT, pL, pL90, pRMSW, pHTL | PE, PE/sample, µs | |
| `pT0` (both files), drift time `dt = pT0_S2 - pT0_S1` | µs | dt is the depth coordinate; pT0 itself carries no ER/NR information (section 13) |
| `pbot.txt`, `ptop.txt` | PE | |

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `event_id`, the source folder / file name, the HDF5 key and row number | they identify the source file, i.e. the label |
| `cs1cs2/*`, other source folders (`mDM*`, `AC`, `WALL`, `CNNS`) used to look up test events | label-bearing by file; not event-aligned |
| any test or test_aux event in training or model selection | see section 5 |
| the `answer_key.csv` of this task | it is the truth |

The energy proxy (S1 area) and the charge (S2 area) are allowed: the metric removes the S1-spectrum difference by
construction (section 7), and S2 at fixed S1 is the physics being measured.

### Output

`predictions.csv`, header `event_id,score`, one row per event of `split.json["test"]` and `split.json["test_aux"]`
(29,636 rows). Higher score = more NR-like. A `training_manifest.txt` (one event_id per line, every event used for
training or model selection) is required.

## 5. Split

| Field | Value |
|---|---|
| Official split exists | no. The paper uses random 60/15/25 splits with unspecified seeds (repository notebooks use `random_state=42` on a combined array); not reproducible as a fixed list. Defined here. |
| Unit of independence | the simulated event |
| Why this unit | PaX events are generated independently; there is no run, detector or calibration structure in the release. Checked: no duplicated event (hash of hit patterns and waveforms) within or across ER, NR500, RN. |
| Train | 33,781 events (ER 17,774, NR 16,007), 50 % of each class, seed 20261218 (`reference/make_split.py`) |
| Validation | 6,757 (ER 3,555, NR 3,202); participants may re-split train+validation freely |
| Test | 27,026 (ER 14,220, NR 12,806); scored after selection: ER 10,142, NR 11,524 |
| Test aux | all 2,610 radiogenic-neutron events (secondary only; never trained on) |
| Test labels public | **yes**. The event_id names the source file, and the released files are public. Every test event is also uniquely identified by its feature content, so a model could store a feature-to-label table built from the public files. Therefore milestones and records are given only at verification level 2 (section 12). |

`split_check.py` checks sizes, id-disjointness, content-disjointness (`--data data/derived`), and fails on a planted
leak (a train id replaced by a test id, sizes unchanged).

## 6. Ground truth

- **Source:** simulation truth: the source file of each event (`ER` folder = electronic recoil; `mDM500GeV` =
  WIMP-nucleus NR, m = 500 GeV, SI, standard halo; `RN` = radiogenic-neutron NR).
- **Definition:** scored population = test events with 3 ≤ pA_S1 < 70 PE and dt > 0 (S2 after S1).
- **Known impurity:** label impurity is zero by construction, but the S1/S2 pairing is not: 0.45 % of ER and 0.77 %
  of NR events have dt < 0 (the largest S2 precedes the largest S1, a mis-paired or mis-identified peak); they are
  removed by the dt > 0 selection. Mis-paired events with dt > 0 cannot be identified and remain.
- **Nuisance variables:** S1 area (energy): the populations differ strongly (ER roughly flat, NR falling), removed
  by setting the threshold separately in ten S1 bins. Drift time and x-y position: both populations are uniform in
  the fiducial volume in the generator; pT0 (trigger placement) has identical distributions (median 207.2 vs
  207.3 µs).
- **Can a model reach the truth without the physics?** Not from nuisances: an XGBoost on S1 area, dt, pT0_S1 and the
  brightest top and bottom PMT indices leaks 0.419 ± 0.008, S1 alone 0.467 ± 0.010, against 0.00503 for the simple
  reference. Within-bin S1 shape still carries a little information (0.467 instead of 0.5), so a model can exploit
  the NR spectrum inside a bin; this is small at the working point and is the same prior any likelihood analysis
  uses. The real non-physics route is copying public labels (section 13).

## 7. Metric

| Field | Value |
|---|---|
| Name | `er_leakage_50nr` |
| Direction | `lower` |
| Definition | S1 bins with edges [3.0, 6.99, 10.204, 13.512, 17.067, 21.165, 25.975, 32.168, 39.787, 50.836, 70.0] PE (deciles of training NR). In bin b, t_b = median score of scored test NR. Leakage = Σ_b [#(ER score > t_b) + ½ #(ER score = t_b)] / (number of scored test ER). |
| Computed on | the scored test population (section 6) |
| Statistical uncertainty | bootstrap over events, stratified by class, 1000 resamples, seed 12103135; thresholds are recomputed in each resample |
| Reported precision | 5 decimals, rounded up |

Secondary (never scored): acceptance of the radiogenic-neutron events at the same per-bin thresholds (should be ≈
0.5 if the model learned "NR" rather than "the 500 GeV WIMP spectrum").

## 8. Validity checks

`check.py` refuses, with reason and no score, when:

- [x] the prediction file is missing, unreadable, has the wrong header or wrong column count;
- [x] an `event_id` is missing, duplicated, or not in test/test_aux;
- [x] any score is NaN or infinite;
- [x] scores take a single value, or fewer than 10 distinct values on the scored NR events;
- [x] every scored ER is below every scored NR (perfect separation: copied labels);
- [x] the training manifest is missing or lists any test / test_aux event.

Verification gating: `check.py --verification N` takes the level already passed (set by the evaluator, default 0).
At N < 2 it computes the leakage but always returns `milestone: null` and `improves_record: false`, and says in
`message` what the result would reach once verified. Milestones and records are given only at N = 2.

Recorded but not refusing: leakage below the plausibility floor 0.001 gives a WARNING, because public labels make such a
result suspicious. It counts for milestones and records once level 2 has been passed, like any other result (v1.1;
in v1.0 `check.py` withheld both at every level, against this section).

Output: last line `{"valid", "level", "verification", "milestone", "score", "improves_record", "message"}`. `level`
(evidence grade) is `null` (this checker does not grade); `verification` echoes `--verification` (0 for a local check).

## 9. Scoring

| Field | Value |
|---|---|
| Points | not defined for this example; milestones `below-simple-reference` (< 0.00503) and `strong-target` (< 0.0025) |
| Improvement threshold | paired bootstrap (same resamples) of Δ = L_record − L_submission on the test set; improves if Δ > 2 σ_Δ. With the current statistics σ_Δ ≈ 0.0006, so a new record needs roughly L < 0.0024. |
| Ties | differences within the threshold are ties; earlier submission first |

## 10. Baselines

| Baseline | Metric value ± uncertainty | Source |
|---|---|---|
| Best public result as of the freeze date | none on this metric. Published numbers on this record are AUCs (WIMP 500 GeV vs all backgrounds, random 25 % test): best 0.982 ± 0.002 (TabTransformer, C2/C3), 0.980 ± 0.001 (XGBoost, D = cS1,cS2; C2), arXiv:2406.10372v2 Table 2 (2025-01-16). Context only (different metric, background mix and split). Its XGBoost-C2 recipe, retrained by us on our split against electronic recoils only (50 % of the events for training; the paper trains against all backgrounds on 60 %): **0.00463 ± 0.00069** (AUC 0.9812). Hyperparameters are those of the authors' notebook (learning rate 0.1, 1500 trees, L2 0); with those printed in the paper (0.01, 2500, 0.01) we get 0.00473 ± 0.00069, or 0.00493 ± 0.00074 without early stopping. | `reference/public_rerun.py c2` |
| Simple reference | **0.00503 ± 0.00075** (lifetime-corrected log10(S2/S1) band; fitted lifetime 430 µs on training ER). Uncorrected log10(S2/S1): 0.04654 ± 0.00278 | `reference/ref_s2s1.py dt` / `plain` |
| Internal pilot | **0.00365 ± 0.00063** (XGBoost on C2 + corrected log10(S2/S1) + normalized hit patterns, NR reweighted to the ER S1 spectrum); paired Δ vs band 0.00138 ± 0.00062 (2.2σ), vs public rerun 0.00099 ± 0.00063 (1.6σ) | `reference/pilot.py final C` |
| Strong target | 0.0025 (leakage below half the simple reference, i.e. half the ER background in the NR median region). We have no evidence that it can be reached | |

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | **0.00365** (internal pilot; no public result exists on this metric) |
| Cost to retrain the reference model | 81 s wall, 0.39 GB RAM, Apple M5 (10 cores), CPU only; CV selection 5.5 min. Class CPU-small. |

## 11. Submission

As in the template: predictions for test + test_aux, code with commit hash, model, seeds, training manifest,
environment lock (reference lock: `reference/requirements.lock`, Python 3.12.0, xgboost 3.4.1), declared resources,
key figure (score distributions of ER and NR in each S1 bin), complete attempt log.

## 12. Verification

| Level | What we do | Label |
|---|---|---|
| 0 | `check.py` on submitted predictions | **not listed**: number computed locally only, never shown as a score or milestone |
| 1 | rerun inference on **10 % of test + test_aux events (2,964 events)**, drawn by HMAC-SHA256(secret, commit hash); inputs are passed as arrays with shuffled opaque ids so that code cannot look up the source file; scores must agree within 1e-4 absolute for ≥ 99.9 % of events | Inference-verified |
| 2 | retrain from the submitted code, seeds and training manifest; leakage must agree within 1 σ of the bootstrap; plus an audit of the inference code: no stored per-event table or lookup keyed on event content, and no test or test_aux event read during training | Reproduced |

SHA-256 of the level-1 secret: `e62a606a83239fc0a7e11082b093db44e5ff6c5507142347ef713f532ee5f58f` (secret held
outside the task folder). Test labels are public (the event id reveals the class) and every test event is uniquely identified by its feature
content, so a model could carry a feature-to-label table built from the public files; a level 1 inference rerun cannot
exclude this. Therefore milestones and records are given only at verification level 2 (retraining plus the
inference-code audit above). Levels 0 and 1 are checks of a submission, not listed results. `check.py` enforces this
(milestone and improves_record only with `--verification 2`). Sandbox: no network, 4 cores, 16 GB, 3 h.

## 13. Pre-publication checklist

- [x] Data downloaded from Zenodo; md5 of all four used archives match the record; SHA-256 in `data_manifest.json`.
- [x] `split_check.py` passes and fails on the planted leak.
- [x] Best public result searched (section 10, REPORT.md); none on this metric; the published XGBoost recipe retrained on our split.
- [x] Internal pilot (~1 h including the CV) entered.
- [x] Retrain cost measured (CPU-small).
- [x] SHA-256 of level-1 secret above.
- [x] `tests/` (run `python -I tests/run_tests.py`; also checks that the reference gets no milestone at
  verification 0 and 1 and gets `below-simple-reference` at verification 2): reference accepted with expected score; malformed, bad header,
  missing, duplicated, unknown, NaN refused; leakage just below, at and above the 0.001 floor at verification 1 and 2; constant refused; copied labels (exact, and with 1e-6 noise) refused;
  manifest with a test unit refused; missing manifest refused; copied labels with large noise accepted **with
  warning**, milestone and record withheld (not blockable at level 0).
- [x] Nuisance-only test: 0.419 (nuisance set) and 0.467 (S1 only), far worse than 0.00503.
- [ ] Measurement/fit tasks: not applicable.
- [x] Shortcut review: REPORT.md.
- [x] Citations and wording (section 3).
- [x] Download size and compute measured.

## 14. Sources

- Zenodo record 12103135, https://zenodo.org/records/12103135 (API checked 2026-12-17).
- D. E. López-Fogliani, A. D. Perez, R. Ruiz de Austri, arXiv:2406.10372v2 (2025-01-16), Table 2 and sections 3–4.
- Code: https://github.com/AndresDanielPerez/Insights-into-Dark-Matter-Direct-Detection-Experiments (last commit
  2024-06-20), notebooks read as text only.
- Citing works checked (Semantic Scholar, 2026-12-17): arXiv:2407.21008 (TMNRE parameter inference, no classifier
  numbers on this record), arXiv:2610.01266 (review, cites the paper, no new numbers), arXiv:2509.15121 (LHC review),
  "Model-independent searches of new physics in DARWIN with deep learning" (EPJC, DOI 10.1140/epjc/s10052-025-15161-2;
  per its abstract a DARWIN simulation and an anomaly score, not this record; full text not read).
- Not found: any leaderboard or other paper reporting ER leakage or AUC on this record (search: Semantic Scholar
  citations, web search, 2026-12-17). Semantic Scholar coverage is incomplete; Google Scholar was not queried.
- PaX: https://github.com/XENON1T/pax.

## 15. Change note, v1.1 (2026-12-27)

- **Fault.** Section 8 says that a leakage below 0.001 requires level 2 verification. `check.py` v1.0 instead gave it no
  milestone and no record at any level, so a verified result below 0.001 could never have counted.
- **Repair.** The floor now only adds a warning. Milestones and records need level 2 for every result, as before.
- **Effect.** No reference score, milestone or threshold changes. No submission has been made to this task so far.
- **Tests.** Two new submissions, with 10 and 11 leaking events (0.00099 and 0.00108), at verification 1 and 2, and the rule
  itself just below, at and just above 0.001.
- **Wording.** The rerun of the published XGBoost recipe is described with its differences from the paper, and the strong
  target is stated to be without evidence that it can be reached.
