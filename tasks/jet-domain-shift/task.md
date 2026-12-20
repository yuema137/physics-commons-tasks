# Top tagging across a simulation shift: JetNet labels, JetClass test

## 1. Summary

| Field | Value |
|---|---|
| Task id | `jet-domain-shift` |
| Title | Tag hadronic top jets in JetClass with a model whose only labels come from JetNet |
| Field | Collider physics, jet substructure, robustness of ML taggers to simulation mismodelling |
| Kind | `classification` |
| Data origin | `released simulation` (JetNet and JetClass, both used as released; no new simulation) |
| Proposer(s) | Yue Ma &#124; Halıcıoğlu Data Science Institute, University of California San Diego &#124; &#124; yuema137 &#124; proposer |
| Version | 1.2, 2026-12-20 (the checker enforces the manifest: exact pool list of `split.json`, `model_selection_data`, one file per distinct seed). 1.1: accuracy and AUC are co-primary; a record needs a significant gain in both (#3393 review) |

## 2. Statement

Jet taggers are trained on simulation but applied to collision data, which the simulation describes only
approximately. This task uses two independently produced public simulations as a stand-in for that situation:
labelled top-quark and QCD jets from JetNet (MadGraph + Pythia, ~1 TeV jets, a simplified detector description, at
most 30 constituents) are the only labelled training data, and the score is the top-vs-QCD accuracy on the JetClass
test set (MadGraph + Pythia + Delphes, 500 to 1000 GeV jets, up to about 180 constituents), whose labels the model must
never see. Unlabelled JetClass QCD jets from the official training and validation splits may be used, as
self-supervised pretraining data or for unsupervised domain adaptation, in the role that real QCD-dominated
collision data would play. A better result means a tagger whose decision, fixed on simulation, stays correct when
the generator settings, detector response and kinematic range change.

**Why it matters.** Every tagger used in an LHC measurement carries data-to-simulation scale factors whose
uncertainties often dominate the systematic budget of boosted top, W, Z and Higgs analyses. A method that keeps a
simulation-fixed working point correct under a realistic shift reduces those corrections and the associated
uncertainty, and a method that extracts the needed robustness from unlabelled data (as RINO does by pretraining on
QCD jets) could be pretrained on real collision data. The task measures that robustness on a public, reproducible
proxy; it does not measure the real data-to-simulation difference (see section 6, "what this proxy is not").

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo |
| Record and version | JetNet: [zenodo 6975118](https://zenodo.org/records/6975118), version 2 (2022-08-08, concept 4834875). JetClass: [zenodo 6619768](https://zenodo.org/records/6619768), version 1.0.0 (2022-06-16) |
| Files used | JetNet `g.hdf5`, `q.hdf5`, `t.hdf5` (MD5 from Zenodo verified). JetClass `test_20M/TTBar_100..119.root` and `test_20M/ZJetsToNuNu_100..119.root` (40 files, members of `JetClass_Pythia_test_20M.tar`). SHA-256 of every file in `data_manifest.json` |
| Size to download | 0.26 GB (JetNet) + 6.58 GB (JetClass test, 40 members fetched by HTTP byte range) = 6.84 GB, measured. The optional unlabelled QCD pool is 105 x ~137 MB = 14.4 GB |
| License | CC BY 4.0 (both records, as stated on Zenodo) |
| Required citations | JetNet: R. Kansal et al., "Particle Cloud Generation with Message Passing Generative Adversarial Networks", NeurIPS 2021, arXiv:2106.11535, and the dataset DOI 10.5281/zenodo.6975118. JetClass: H. Qu, C. Li, S. Qian, "Particle Transformer for Jet Tagging", ICML 2022, arXiv:2202.03772, and DOI 10.5281/zenodo.6619768. Protocol: Z. Hao et al., RINO, arXiv:2509.07486 and arXiv:2610.15919 |
| How results may be described | "top tagging on the public JetClass simulation with a model trained on JetNet labels". Both are simulated datasets: never "data", "collision data" or "a measurement"; "domain shift between two simulations", not "data-to-simulation". Attribution under CC BY 4.0 |
| Download command | `reference/fetch_members.sh JetClass_Pythia_test_20M.tar reference/tar_index_test_20M.json data/jetclass/test_20M '(TTBar|ZJetsToNuNu)_1[01][0-9]\.root'`; JetNet: `curl -L -o g.hdf5 https://zenodo.org/api/records/6975118/files/g.hdf5/content` (same for q, t). Equivalent: extract the members from the full tar (30.4 GB, MD5 64e5156d26d101adeb43b8388207d767) |
| Reference reader | `reference/prepare.py` (ROOT/HDF5 to a common array format), `build_answer_key.py` (labels for the checker) |

The 30 GB JetClass test tar has an MD5 on Zenodo but its members do not. We fetch only the 40 needed members by
byte range at the offsets read from the tar headers (`reference/tar_index.py`; offsets in
`reference/tar_index_test_20M.json`) and publish their SHA-256; `build_answer_key.py` additionally checks that every
jet in a `TTBar_*` file is labelled `label_Tbqq` and every jet in a `ZJetsToNuNu_*` file `label_QCD`. We did not
download the full tar, so the member checksums have not been cross-checked against the tar MD5 (open item).

## 4. Inputs and outputs

### Allowed inputs

Training may read only (a) the JetNet g, q, t files with their class label, and (b) the unlabelled JetClass QCD
pool of `split.json`. Inference on a test jet may read only that jet's fields below. Any processing of these
fields (truncation to the leading constituents, rescaling, derived observables such as mass or N-subjettiness) is
allowed, as long as the prediction for a jet depends only on that jet and on the trained model.

**Working point.** The decision threshold is part of the model. It may be set using only the JetNet training data
and the unlabelled JetClass QCD pool (for example: choose the score cut so that the pool's QCD acceptance equals the
JetNet QCD mistag rate, then map scores monotonically so that the cut sits at 0.5). It must be fixed before the test
set is seen, implemented in the submitted code, and declared in the manifest field `threshold_calibration`
(`check.py` refuses a manifest without it). Setting a threshold, or any normalisation, from the test jets themselves
is forbidden; level 1 catches per-batch thresholds (section 12).

**The pool is idealised.** The QCD pool is a pure-background control sample defined by generator truth (the
Z(->nunu)+jets process). A real analysis would use a QCD-enriched control region of collision data, which contains
some signal and carries its own systematic uncertainties (trigger, selection, residual mismodelling). Gains from
calibrating on the pool are therefore optimistic relative to a real analysis; the AUC reported next to the accuracy
(section 7) separates gains in the representation from gains in calibration.

| Field (JetClass name / JetNet equivalent) | Shape and units | Notes |
|---|---|---|
| `part_px, part_py, part_pz, part_energy` / (`pt_rel`, `eta_rel`, `phi_rel`) | float[n], GeV | constituent four-momenta; JetNet gives relative coordinates of up to 30 constituents |
| `part_deta, part_dphi` | float[n] | constituent position relative to the jet axis |
| `jet_pt, jet_eta, jet_phi, jet_energy` / JetNet `jet_features` pT, eta, mass | float, GeV | jet kinematics |
| `jet_nparticles` / JetNet `jet_features[3]` | int | constituent multiplicity |
| `jet_sdmass`, `jet_tau1..4` | float | allowed (derivable from constituents) |

### Forbidden inputs

| Field | Why forbidden |
|---|---|
| `label_*` of any JetClass file (test, train or validation) | the truth; JetClass labels may not be used for training, validation, early stopping, threshold choice or hyperparameter selection |
| `aux_genpart_*`, `aux_truth_match` | generator truth, encodes the label |
| `part_charge`, `part_is*`, `part_d0*`, `part_dz*` | particle identification and track displacement do not exist in JetNet; forbidden so that every method sees the same kinematic-only information as in RINO |
| any JetClass file other than the 105 QCD pool files, in particular all `test_20M` files and the top files of the train and validation splits | the test set, and non-QCD JetClass jets whose class is given away by the file name |
| JetNet `w.hdf5`, `z.hdf5` | outside the protocol (labelled W/Z jets) |
| the set of test jets as a whole | no transductive use: the score of a jet may not depend on other test jets (no thresholds, normalisation or self-training on the test set) |

### Output

One file per training seed, `predictions_seed<k>.csv[.gz]`, with exactly one row per test jet:

| Column | Type | Meaning |
|---|---|---|
| `event_id` | string | `<file stem>:<entry>`, e.g. `TTBar_107:4521` (ROOT entry number in that test file) |
| `score` | float in [0, 1] | top-quark probability; the jet is called top if `score > 0.5` |

## 5. Split

| Field | Value |
|---|---|
| Official split exists | yes: JetClass `train_100M` / `val_5M` / `test_20M` (Zenodo record); JetNet has none (participants split it) |
| Unit of independence | file. JetClass files are produced in independent generation jobs, each holding one class; JetNet files are one class each |
| Why this unit | jets within a file share a generation job (random seed, process); the bootstrap and the leak check work on files |
| Labelled train | JetNet g (177,252 jets), q (170,679), t (177,945): 525,876 jets, top:QCD = 1:1.96 |
| Unlabelled pool (optional) | 105 JetClass QCD files: `train_100M/ZJetsToNuNu_000..099.root`, `val_5M/ZJetsToNuNu_120..124.root`, 100,000 jets each (10.5 M jets) |
| Validation | participants choose inside JetNet; JetClass labels may not be used for validation |
| Test | 40 files `test_20M/TTBar_100..119` (top, `label_Tbqq`) and `test_20M/ZJetsToNuNu_100..119` (QCD): 4,000,000 jets, class balanced |
| Test labels public | **yes** |

This is the RINO protocol: pretraining on JetClass QCD only, finetuning on JetNet g/q/t, evaluation on the JetClass
test files of the hadronic-top and QCD classes (RINO repository `configs/data-README.md` and
`configs/dataloaders/jetclass-raw/kinematics.yaml`; arXiv:2610.15919 appendix "Downstream evaluation sets").

`split_check.py` asserts the sizes, the pairwise disjointness of JetNet, the QCD pool and the test files (by file
stem, so a test file renamed into `train_100M/` is caught), that the pool holds only QCD files, and shows that moving
the test file `ZJetsToNuNu_100` into the pool makes the check fail. With `--key` it also checks the answer key.

**Public test labels.** All 125 M JetClass jets and their labels are public, so a hidden subset of the public
record cannot hide anything: any test jet can be looked up in the public files. We considered a private held-out
list of JetClass files or events and rejected it, because it stops neither label lookup nor tuning (a participant can
tune on all public labelled jets, which include any hidden subset). Results on this task are therefore labelled
"public-label test set" and are protected by the rules of sections 11 and 12 instead: the training manifest (checked
by `check.py`), the complete attempt log, and level 1 / level 2 reruns. Only level 2 results are announced as records.

## 6. Ground truth

- **Source:** released simulation labels of JetClass (`label_Tbqq` for `TTBar_*`, `label_QCD` for `ZJetsToNuNu_*`).
- **Definition:** JetClass jets are anti-kT R = 0.8, 500 < pT < 1000 GeV, |eta| < 2. Top jets are hadronic top
  decays from ttbar with the top and its decay products matched to the jet (arXiv:2202.03772, sec. 3); QCD jets come
  from Z(->nunu)+jets. Class balanced, 2 M each.
- **Known impurity:** the truth matching makes the top label pure by construction at generator level; some top jets
  do not contain all three decay quarks well inside the jet, so the label is "top-matched jet", not "fully contained
  three-prong jet". We know of no published quantification; we do not quote a number.
- **Nuisance variables:** jet pT, |eta| and constituent multiplicity. Measured on the test set
  (`reference/nuisance_results.json`):
  | Variable | JetClass top (5/50/95 %) | JetClass QCD (5/50/95 %) | JetNet top / QCD median | Single-variable AUC on JetClass |
  |---|---|---|---|---|
  | jet pT [GeV] | 507 / 587 / 841 | 507 / 595 / 870 | 991 / 1037 | 0.524 |
  | jet abs(eta) | 0.06 / 0.65 / 1.62 | 0.06 / 0.67 / 1.65 | 0.52 / 0.57 | 0.511 |
  | multiplicity | 33 / 49 / 74 | 13 / 32 / 68 | 30 / 30 (capped) | 0.783 |
  | mass of 30 leading constituents [GeV] (physics, not a nuisance) | 114 / 149 / 185 | 23 / 62 / 169 | | |

  The two classes share the same pT and eta spectra inside JetClass (both 500 to 1000 GeV, |eta| < 2), so neither
  carries the label. The domain shift is in pT (JetNet ~1 TeV), in the detector description and in multiplicity
  (JetNet keeps at most 30 constituents). Multiplicity does separate the classes (three-prong top jets have more
  constituents), which is physics rather than a nuisance, but it is also the variable most affected by the detector
  and hadronization modelling, so we report it with the nuisances.
- **Can a model reach the truth without the physics?** Nuisance-only classifiers, `reference/nuisance.py`:

  | Classifier | Trained on | Accuracy at 0.5 on JetClass | AUC |
  |---|---|---|---|
  | GBDT(pT, abs eta, multiplicity capped at 30), allowed protocol | JetNet labels | 0.510 | 0.694 |
  | GBDT(pT) | JetClass labels, test files 100-109, scored on 110-119 (diagnostic, forbidden protocol) | 0.519 | 0.524 |
  | GBDT(pT, abs eta) | same | 0.523 | 0.533 |
  | GBDT(multiplicity) | same | 0.743 | 0.793 |
  | GBDT(pT, abs eta, multiplicity, multiplicity capped at 30) | same | 0.747 | 0.802 |
  | simple reference (section 10), for comparison | JetNet labels | 0.8666 | 0.959 |

  Every nuisance-only classifier, even one trained with the forbidden JetClass labels, stays far below the simple
  reference, so the truth is not reachable from the nuisances. For orientation, the same diagnostic with the
  physics observables gives 0.891 (mass alone) and 0.911 (mass, tau21, tau32): these in-domain values, obtained
  with JetClass labels, are what a perfectly robust high-level tagger could reach.
- **What this proxy is not.** The JetNet-to-JetClass difference mixes three things: different kinematic range
  (JetNet ~1 TeV, JetClass 500 to 1000 GeV), different detector description (none vs Delphes) and the 30-constituent
  limit of JetNet. Our pilot shows that the first and third dominate the published supervised degradation: a
  network on the 30 leading constituents with angles rescaled by the jet pT (approximate boost invariance) reaches
  0.853, and three high-level observables of the 30 leading constituents reach 0.867 (0.885 with a threshold set on
  unlabelled QCD), against 0.786 for the published supervised transformer and 0.847 for RINO. What remains up to the
  in-domain 0.91 is closer to genuine mismodelling, but it is a simulation-to-simulation shift and says nothing
  quantitative about a real detector.

## 7. Metric

Two co-primary metrics, both computed per seed file on the same jets and averaged over the submitted seeds.

| Field | Accuracy (co-primary) | AUC (co-primary) |
|---|---|---|
| Name | `acc_at_0p5` | `auc` |
| Direction | `higher` | `higher` |
| Definition | fraction of the 4,000,000 test jets with `(score > 0.5) == label`. The threshold is part of the model: fixed from JetNet and the unlabelled QCD pool only, never from the test set | area under the ROC curve of `score`, top vs QCD; threshold-free |
| What it measures | representation and working point together (RINO's metric) | representation only: invariant under any monotone re-mapping of the score, so calibration cannot change it |
| Scoring line | 0.8853 +- 0.0007 | 0.9593 +- 0.0004 (same model) |
| Computed on | test set, all events in `split.json` | same |
| Statistical uncertainty | seed sd / sqrt(seeds) and a bootstrap over test files (20 top and 20 QCD files resampled separately, 300 resamples, seed 12345), in quadrature; measured bootstrap sd 0.0001 to 0.0002 | same method; the AUC bootstrap uses per-file score histograms on 4096 common quantile bins; measured bootstrap sd 0.0001 |
| Reported precision | 4 decimal places, rounded down | 4 decimal places |

Why both. Accuracy at a fixed threshold is the metric of the published line (RINO, arXiv:2610.15919 Table 1,
threshold 0.5 on a balanced test set), and it is the physically relevant quantity under mismodelling: a working
point fixed on simulation shifts in data (the scale-factor problem). But on this task part of the accuracy can be
bought by calibration alone, on a pool that is idealised (section 4): the scoring-line model reaches 0.8959 when its
cut is moved to the best test-set threshold, 0.010 above the line, with the AUC unchanged. AUC cannot move under a
change of threshold. Requiring a significant gain in both (section 9) means a record needs a better representation
and a working point that transfers, so calibration alone cannot set one.

Secondary quantities, reported by `check.py` for information and never used for the score: background rejection
1/eps_B at 50 % and 30 % top efficiency; top efficiency at 1 % QCD mistag on the test set; **rejection at a
pool-fixed working point**: the cut that passes 1 % of the submitted scores on the pool file
`val_5M/ZJetsToNuNu_121` (optional file `pool_predictions_seed<k>.csv.gz`), with the top efficiency and the test-QCD
rejection 1/eps_B it gives (simple reference and pilot: top efficiency 0.428, rejection 100.8; the pool and test QCD
come from the same simulation, so the rejection is ~100 by construction here, unlike in real data); and the
best-threshold accuracy (uses test labels; shows how much accuracy is still lost to calibration).

## 8. Validity checks

`check.py` refuses a submission, with a stated reason and no score, when:

- [x] a prediction file is missing, unreadable, or not in the format of section 4 (header `event_id,score`);
- [x] an `event_id` is missing, duplicated, or not in the test set;
- [x] any score is NaN, infinite, or outside [0, 1];
- [x] the scores take a single value;
- [x] `training_manifest.json` is missing, does not state `jetclass_labels_used: false`, lists any JetClass file
  that is not in the QCD pool (test files, top files, or a test file renamed to look like a pool file), or lists JetNet
  files other than g, q, t;
- [x] the accuracy exceeds 0.96, a plausibility ceiling above every result obtained with JetClass labels in the
  literature for kinematic-only inputs (0.916 linear probe on JetClass labels, 0.936 TopTagging->JetClass, RINO
  arXiv:2610.15919); such a submission is held for level 2 reproduction.

A submission with fewer than 5 seed files is scored but cannot set a record. `check.py` cannot detect a model that
was trained on JetClass labels and reports a plausible accuracy (`tests/` shows such a synthetic submission being
accepted at level 0); this is stopped only at level 2.

### Output of `check.py`

```json
{"valid": true, "level": null, "verification": 0, "milestone": "record", "score": 0.0, "improves_record": false, "message": "..."}
```

`level` is the evidence grade (this checker does not grade: `null`); `verification` is 0 for a local check.
`milestone` is `record` (both the accuracy and the AUC thresholds of section 9 met against the scoring line, >= 5 seeds),
`above-best-public-result` (above 0.847 by the threshold) or `null`. Because the test labels are public, `milestone`
and `improves_record` are set only when the evaluator runs `check.py --verification 2` after retraining the model
from the submitted code, seeds and manifest and auditing the code; at verification 0 and 1 they are `null`/`false`
and the message says whether the result would qualify.

## 9. Scoring

Choice: one record line with two conditions (rather than two separate records). The task's question is whether a
tagger trained on one simulation stays correct on another; a pure calibration record would reward tuning on an
idealised control sample, and a pure AUC record would ignore the working point that RINO's protocol scores.

| Field | Value |
|---|---|
| Points | mean accuracy over seeds (the listed score); the mean AUC is listed next to it |
| Accuracy threshold | `dA = mean_acc - 0.8853 > max(0.005, 2 x sqrt(sigma_acc^2 + sigma_L,acc^2))`, `sigma_L,acc = 0.0007 / sqrt(5)` |
| AUC threshold | `dU = mean_auc - 0.9593 > max(0.002, 2 x sqrt(sigma_auc^2 + sigma_L,auc^2))`, `sigma_L,auc = sqrt(0.0004^2 / 5 + 0.0001^2)` (seed and file-bootstrap spread of the line). The statistical part is about 0.0006 for a 5-seed submission with the line's spread; the 0.002 floor (about 3x that) guards against small systematic differences in AUC estimation and preprocessing |
| Record | both thresholds met, at least 5 seeds, and verification level 2 (section 12) |
| Ties | differences within either threshold are ties; the earlier submission is listed first |

`check.py` states which condition failed: "calibration-only gain" when only accuracy passes, "AUC above the line but
accuracy is not" when only AUC passes.

## 10. Baselines

All values are accuracy at score > 0.5 on the 4 M-jet JetClass top-vs-QCD test set, mean +- seed-to-seed standard
deviation. Public values are as printed; ours are from `check.py` (bootstrap sd over files 0.0001 to 0.0002).

| Baseline | Metric value +- uncertainty | Source |
|---|---|---|
| Best public result as of the freeze date | **0.847 +- 0.003** (10 seeds); top-vs-QCD AUC not printed | RINO, MLP head: Hao et al., arXiv:2610.15919 **v1** (2026-10-11), Table 1. Its pretraining teacher schedule was selected on this JetClass accuracy (paper, appendix on pretraining hyperparameters); before that selection 0.839 +- 0.005. Not rerun (needs multi-GPU pretraining; no released checkpoint found) |
| Earlier public result, same protocol | 0.812 +- 0.005 (lite RINO-MLP; range 0.748 to 0.812 over model sizes) | RINO, arXiv:2509.07486 **v3** (2025-11-13), Table 1 ("mean +- std over 10-fold cross-validation with 80:20 train-test splits") |
| Published supervised-from-scratch on JetNet | 0.786 +- 0.023 (arXiv:2610.15919v1 Table 1, MLP head); 0.551 to 0.629 (arXiv:2509.07486v3 Table 1, four model sizes) | same papers |
| Simple reference | **0.8666 +- 0.0003** (5 seeds); AUC **0.9593**, R50 69.5 | `reference/gbdt_seeds.py`: gradient-boosted trees on the mass, tau21, tau32 of the 30 leading constituents, JetNet labels only |
| Internal pilot (the scoring line) | **0.8853 +- 0.0007** (5 seeds); AUC **0.9593 +- 0.0004** (identical to the simple reference: the gain is calibration only), R50 69.5. Both values are the record lines (section 9) | `reference/gbdt_qcd_calib.py`: the simple reference with its threshold recalibrated on 200 k unlabelled pool QCD jets (`val_5M/ZJetsToNuNu_120,121`) to the JetNet QCD mistag rate |
| Other pilot attempts | PFN, no rescaling: 0.689 (1 seed); PFN with angles rescaled by pT/1 TeV: 0.8533 +- 0.0020 (5 seeds); EFN with rescaling: 0.855 (1 seed); mass window: 0.796; GBDT with mass x 1 TeV/pT: 0.724 | `reference/train_pilot.py`, `reference/train_reference.py` |
| Upper references (use JetClass labels, not eligible) | 0.911 (GBDT on mass, tau21, tau32 trained on JetClass labels, `reference/nuisance.py`); 0.916 (linear probe on RINO embeddings with JetClass labels) and 0.929 to 0.936 (finetuned on the Top Quark Tagging dataset, then evaluated on JetClass), arXiv:2610.15919v1 Table 1 and appendix table "TopTagging to JetClass transfer" | context only |
| Strong target | 0.91 | the in-domain accuracy of the same high-level information; reaching it would mean the simulation shift costs nothing |

The published JetClass supervised references in arXiv:2202.03772 (ParT, Table 2: rejection 32787 at 50 % top
efficiency) are ten-class, full-feature, in-domain results and are not comparable.

| Field | Value |
|---|---|
| Freeze date | 2026-12-18 |
| Scoring line | accuracy **0.8853** and AUC **0.9593** (internal pilot; its accuracy exceeds the best public result 0.847 by 0.038; no public top-vs-QCD AUC is printed for this protocol) |
| Cost to retrain the reference model | features (mass, N-subjettiness of 30 constituents) for the 0.5 M JetNet and 4 M test jets: about 4 min on 2 CPU threads (5.2 s per 100 k jets measured); GBDT training 1 s per seed; < 2 GB RAM; resource class CPU-small. The PFN pilot: 2 to 8 min training per seed on 2 to 4 threads of a heavily shared machine, 1 to 4 min inference |

The literature search (arXiv, Google Scholar-style web search, RINO repository, papers citing RINO) found no other
result on the JetNet-to-JetClass protocol by the freeze date. SuperJEPA (arXiv:2610.36121) and the jet foundation
model study (arXiv:2606.14870) pretrain on JetClass and evaluate on JetNet or Top Tagging, not on this transfer.

## 11. Submission

| Item | Requirement |
|---|---|
| Predictions | `predictions_seed<k>.csv.gz` for every training seed (at least 5 for a record) |
| Code | repository or archive, commit hash; trains and predicts from the pinned files |
| Model | trained weights for every seed (and the pretrained backbone, if any) |
| Training seed(s) | every seed |
| Training manifest | `training_manifest.json`: `jetnet_files`, `jetclass_files_used_unlabelled` (pool files, paths as in `split.json`), `jetclass_labels_used: false`, `model_selection_data`, `threshold_calibration` (how the working point was fixed, from which data) |
| Environment | lock file or container digest |
| Declared resources | table below |
| Key figure | accuracy per jet-pT bin on the test set (top and QCD efficiencies at the 0.5 threshold) |
| Attempt log | every configuration ever scored on the JetClass test set, with its accuracy, not only the best. Hyperparameters or checkpoints chosen on JetClass labels make the result ineligible |

Declared resources (as in the template): hardware, peak memory, disk, wall time for inference on the 4 M test jets
and for training (including pretraining), and network use (none at inference).

## 12. Verification

| Level | What we do | Applies to | Label on the website |
|---|---|---|---|
| 0 | run `check.py` on the submitted predictions (`--verification 0`) | every submission | Self-reported, public-label test set; no milestone |
| 1 | rerun inference with the submitted weights on 4 of the 40 test files (10 %, 400,000 jets), drawn as below, and on the pool file `val_5M/ZJetsToNuNu_121` if pool scores were submitted; predictions must agree to 1e-4 in score, the per-file accuracy to 0.001 and the subset AUC to 0.001 | every submission | Inference-verified |
| 2 | audit the code (inputs read, use of JetClass files, threshold choice), retrain from the submitted code, seeds and manifest (including pretraining), regenerate predictions and run `check.py --verification 2`; the mean accuracy and the mean AUC must each agree within 2 sigma of section 7, and the reproduced run must itself meet both thresholds of section 9 | milestones and records only | Reproduced |

**Level 1 draw.** Subset size: 4 of the 40 test files (10 %, 400,000 jets). SHA-256 of the level 1 secret:
`e2b80efb56591821cbb7272428da72e68f4649cd5fb8080fe9886170c525a409` (the secret is held outside the task folder).
The subset is derived from HMAC-SHA256(secret, submission commit hash). The 4 files are 1 top file and 3 QCD files, and the rerun is also done on a mixed batch of
those jets in random order: any per-batch normalisation or transductive thresholding changes the predictions and is
refused. The secret is published when the round closes.

**Sandbox.** Level 1 runs with no network, 4 CPU cores, 16 GB memory, 3 h.

**Resource classes.** The simple reference and the pilot are CPU-small (minutes on 4 cores). RINO-style
self-supervised pretraining is GPU class: 2 to 7 days on 2 to 5 GPUs (A10/3090/A100) per model
(arXiv:2509.07486v3, appendix "Training Details"), so strong learned entries will be GPU class and their level 2
reproduction is arranged case by case. The result's class is shown next to it.

## 13. Pre-publication checklist (for the proposer)

- [x] Data downloaded from the public entries; JetNet MD5 match Zenodo; SHA-256 of all 43 files in `data_manifest.json`. (The test tar's MD5 could not be checked without downloading 30 GB; see section 3.)
- [x] `split_check.py` passes and fails on the planted leak (`ZJetsToNuNu_100` moved into the pool).
- [x] Best public result found (RINO, arXiv:2610.15919v1 Table 1) and entered; not rerun (GPU-scale pretraining, no released checkpoint found).
- [x] Internal pilot done and entered; it beats the public result, so it is the line.
- [x] Cost to retrain the reference measured; CPU-small.
- [x] SHA-256 of the level 1 secret published with the task (section 12).
- [x] `tests/` cases all handled (`tests/run_tests_output.txt`).
- [x] Nuisance-only test: all nuisance-only classifiers score far below the simple reference.
- [x] Shortcut review (below).
- [x] Citations and wording.
- [x] Download size and compute measured.

Shortcut attempts (attempt log):

| Attempt | Result on the test set | How the task stops it |
|---|---|---|
| constant score | refused | `check.py` constant check |
| copy `label_Tbqq` (or `aux_truth_match`) into the score | accuracy 1.0, held | plausibility ceiling 0.96; level 2 |
| label-informed scores at a plausible 0.90 | accepted at level 0, no milestone | not detectable from predictions; milestones and records only at verification 2 (retraining from code and manifest, code audit) |
| nuisance-only classifiers | 0.510 (allowed), at most 0.747 (with forbidden labels) | below the simple reference |
| threshold at the median of the test scores (transductive) | PFN no-rescaling 0.689 -> 0.757; no gain for calibrated models | forbidden (section 4); level 1 reruns on a 1:3 top:QCD file mix in shuffled batches, which changes any per-batch threshold |
| train or pretrain on a test file, also renamed as `train_100M/ZJetsToNuNu_1xx` | refused | manifest check by file stem |
| use JetClass top files of the train split as "unlabelled" data | refused | pool is QCD files only |
| re-tune the threshold of the line model to its best test-set cut (5 seeds) | accuracy 0.896 (+0.010), AUC unchanged; valid, no record even at verification 2 | AUC co-criterion (section 9); test-set thresholds also forbidden (section 4) |
| tune hyperparameters or pick checkpoints on JetClass test accuracy (what the published line did for its teacher schedule) | not detectable at level 0 | rule in section 11; the attempt log; level 2 audit |
| kinematic rescaling with the jet's own pT (angles x pT/1 TeV) | 0.689 -> 0.853 for the PFN | allowed: uses only the jet's own allowed inputs; it is physics (approximate boost invariance) |

## 14. Sources

- JetNet record: https://zenodo.org/records/6975118 (version 2), DOI 10.5281/zenodo.6975118; R. Kansal et al., arXiv:2106.11535.
- JetClass record: https://zenodo.org/records/6619768 (version 1.0.0), DOI 10.5281/zenodo.6619768; H. Qu, C. Li, S. Qian, arXiv:2202.03772 (Table 2: ParT T->bqq rejection 32787 at 50 % efficiency, ten-class, full particle features, in-domain).
- Z. Hao, R. Kansal, A. Gandrakota, C. Sun, J. Ngadiuba, J. Duarte, M. Spiropulu, "RINO: Renormalization Group Invariance with No Labels", arXiv:2509.07486 (latest version 2025-11-13; NeurIPS 2025 ML4PS workshop), Table 1.
- Z. Hao, R. Kansal, A. Gandrakota, C. Sun, H. Li, Z. Zhao, J. Ngadiuba, J. Duarte, M. Spiropulu, "RINO: Renormalization Group Distillation with No Labels", arXiv:2610.15919 (v1, 2026-10-11; ICLR 2027 submission template), Tables 1, 3, 9, 10 and appendix "Finetuning Protocol".
- RINO code: https://github.com/zichunhao/RINO (read as text, commit of 2026-12-14; not executed).
