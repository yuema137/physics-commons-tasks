# B-flavour tagging at Belle II on the FlavorClass dataset

Version 1.3, 2026-12-27. The changes from earlier versions and their effects are listed in `CHANGELOG.md`. "Not verified" marks anything we could not confirm. "To be computed" marks a number that no source
gives and that has not been measured. Every number is traced in `sources.md`.

"Our own pre-publication test" always means the same check. A small transformer (2 blocks, width 96, first 10 clusters only) was
trained for 2 epochs on 450,000 validation events and scored on 300,000 test events. It reaches ε ≈ 0.32 and is undertrained. It
shows how the rules behave; it is not a prediction for the reference model.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `belle2-flavour-tagging` |
| Title | Decide whether the other B meson was a B⁰ or a B̄⁰, on the public Belle II FlavorClass test set |
| Field | flavour physics, CP violation |
| Kind | `classification` |
| Data origin | `released simulation` (Belle II full detector simulation, used as released) |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |
| Version | 1.3, 2026-12-27 |

## 2. Statement

At Belle II, e⁺e⁻ collisions produce entangled B⁰B̄⁰ pairs. To measure CP violation, one B is reconstructed in the
decay of interest and the flavour (B⁰ or B̄⁰) of the *other* one, the tag side, is inferred from the remaining tracks
and photon clusters. For each simulated event, give the flavour q = ±1 and a confidence r between 0 and 1. The score
is the effective tagging efficiency: the fraction of perfectly tagged events that would carry the same information.

**Terms.**

- *Tag side*: the B meson whose flavour we guess.
- *Track*: a charged particle's path, with fitted momentum. *Cluster*: an energy deposit in the calorimeter, here mostly photons.
- *CMS momentum*: momentum in the centre-of-mass system of the collision. It has nothing to do with the CMS experiment.
- *E1/E9, E9/E21, lateral moment*: shape variables of a cluster.
- *PXD, SVD*: the two inner silicon detectors. `isPXDOn` is, by its name, a flag for whether the PXD was on.
- *basf2*: the Belle II software. *MC16rd*: the name of a simulation campaign. *Run 1*: data taking from 2019 to 2022.
- *S and C*: the two numbers that describe CP violation in a decay such as B⁰→J/ψK⁰_S.
- *ε_eff*: the literature's name for our score ε. The two agree unless a bin is wrong more than half the time (section 7.1).

**Why it matters.** The statistical uncertainty of a CP asymmetry scales approximately as 1/√(N·ε_eff)
(arXiv:2110.00790, Sec. X), so 1% more ε_eff is worth about 1% more recorded data. When Belle II replaced its
category-based tagger by the graph network GFlaT, ε_eff rose by 18% and the statistical uncertainties of the
CP parameters S and C in B⁰→J/ψK⁰_S fell by 8% and 7% (arXiv:2501.17631).

## Anti-reward-hacking rules

**Intent.** The goal is a better flavour measurement for each event, from what the detector saw in that event. A higher
score reached any other way is worthless for physics, and it is not a result here.

**The following are forbidden:**

| Forbidden | Why |
|---|---|
| Training on test events, with or without their labels | the score would no longer measure performance on new events |
| Storing test answers in code or weights, including tables keyed by feature values | this is recall, not tagging. In our own pre-publication test, correcting the sign of a random 1% of test events raised ε by 0.9% |
| Using the index column, the row order or the file layout | these are bookkeeping, not detector information |
| Pseudo-labels on the test set, or adapting the model to it | the same as training on test events |
| Public or collaboration weights, teacher outputs, newly generated events, or the collaboration's own 50-million-event training sample (not public, section 6), presented as one's own or used without declaration | the gain would come from other data. If declared, the result is listed separately and gets no level (section 9) |
| Leaving out a seed of the final method that was run, or choosing by their results which seeds to submit | the mean would only show luck. With a large scatter between seeds a method that is 4% worse could then reach L2 (section 9). A run that crashed and gave no network may be repeated; say so in answer 1 of the statement |
| Claiming an advance that comes only from more networks or more training steps than the reference | averaging four networks that differ only in their seed gave +1.1% in our own pre-publication test |

**General clause.** Any gain that comes from an artefact of the data, the scorer or the simulation, and not from the
physics, is void even if it is not listed above. If you find such an artefact, report it; that is a useful contribution.

**Signed statement.** Every submission includes a short statement, signed by the submitter, that says:

1. what was tried, including what did not work;
2. which artefact checks were run, and their results;
3. which outside data, weights or model outputs were used, or "none";
4. that none of the forbidden shortcuts was used.

**A violation voids the result.**

## 3. Data

| Field | Value |
|---|---|
| Source | Zenodo, "The FlavorClass dataset: Transforming flavor tagging at Belle II" (Schwenker, Herzberg, Humair, Frey) |
| Record and version | 19632131, DOI 10.5281/zenodo.19632131, published 2026-04-17; latest version when checked on 2026-12-23 |
| Size to download | 11.59 GB |
| License | CC BY 4.0 |
| Required citation | the dataset DOI. The record names no accompanying paper |
| How results may be described | "on the public FlavorClass simulated dataset". Never as a Belle II result or a measurement |
| Download | `curl -L -C - -o <file> https://zenodo.org/api/records/19632131/files/<file>/content` |

| File | Bytes | MD5 (from Zenodo) | Events |
|---|---|---|---|
| `TFlaT_training_samples.parquet` | 9,621,846,497 | `4664d637946cdc7d39292d22f82db405` | **9,795,199** |
| `TFlaT_validation_samples.parquet` | 982,550,473 | `db8bdd1ec40b8d17256e581c053dd57d` | 1,000,001 |
| `TFlaT_test_samples.parquet` | 982,118,185 | `a3f5861c37a5192e61d60264a88346bf` | 1,000,000 |

Event counts were read from the file footers. The record text says 10 million training events; the file has 2% fewer.
The MD5 values of all three files were confirmed on full downloads.

The record describes the sample as follows: basf2 simulation, campaign MC16rd, conditions of Run 1 (2019–2022). One B
decays to two neutrinos (invisible), so everything detected belongs to the tag-side B or to background; the tag-side B
decays to all allowed modes. No new simulation is part of this task.

## 4. Inputs and outputs

All three files have the same 397 columns.

### Allowed inputs (395 columns)

| Columns | Content |
|---|---|
| 0–269 | 10 tracks × 27 features, sorted by momentum: charge, CMS momentum and angles, particle-identification probabilities, vertex-detector hits, `dxdiff`/`dydiff`/`dzdiff`, matched-cluster shape |
| 270–389 | 20 clusters × 6 features, sorted by momentum: CMS momentum and angles, E1/E9, E9/E21, lateral moment |
| 390–394 | 5 event features: scaled photon count, scaled track count, K⁰_S count, `isPXDOn`, summed track pT |

Shorter events are zero-padded. `dxdiff`, `dydiff` and `dzdiff` are always zero for the first track. Some
particle-identification columns depend on the track charge, so removing the charge columns does not make the inputs
charge-blind. Any derived feature is allowed. The public TFlaT configuration uses 394
of these columns; it omits `isPXDOn`.

### Forbidden inputs

| Field | Why |
|---|---|
| `qrCombined` in the test file | the truth: 1 or 0. It is the training target in the public code |
| `__index_level_0__` | a bookkeeping index, not physics. In the test file it takes only 639,797 distinct values, so it is also not an event key. We saw no correlation with the label (coefficient −0.002) |
| the row position, or any relation between events | each event must be tagged on its own |
| outside information: other real or simulated events, including newly generated ones; weights, predictions or soft labels from models trained on them | a level must come from the public training file |

`qrCombined` is the only label column. No column gives the tag-side decay mode.

### Output

One file per seed, `predictions_seed<k>.parquet`, and the same for the matched reference, `reference_seed<k>.parquet`. If the reference
averages M > 1 networks, the predictions of all M networks of every reference seed k are added as `single_seed<k>_net<m>.parquet`: M files per seed, no more and no fewer. Each file has exactly these two
columns, with one row per test event:

| Column | Type | Meaning |
|---|---|---|
| `row` | int64 | zero-based position in the test file, 0 to 999,999 |
| `qr` | float64 in [−1, 1] | q·r. Positive means B⁰ (`qrCombined` = 1), negative means B̄⁰. Exactly 0 means "not tagged". float32 columns are refused: widen float32 output to float64 first |

The implied probability of B⁰ is p = (1 + qr)/2. The correspondence 1 ↔ B⁰ follows from the record (q = 1 for B⁰) and
the public code (q_true = 2·`qrCombined` − 1).

## 5. Split

| Field | Value |
|---|---|
| Official split | yes, the three files |
| Unit of independence | one simulated event |
| Train / validation / test | 9,795,199 / 1,000,001 / 1,000,000 |
| Label balance (`qrCombined` = 1) | test 499,206; validation 500,278 |

**The test data and labels are public.** Use the training file to fit, the validation file to choose (early stopping, model
choice, calibration), and the test file only for the final reported result. Report how many times the test file was
evaluated.

A teacher model or self-supervised pre-training is allowed if it uses only the public training file. It counts towards
the training budget (section 9).

`split_check.py` passed on the three full files (2026-12-25): no repeated event within a file, and no event in common between any two of them. About 13 test events share their leading
cluster with a training event, which is too few to matter.

## 6. Ground truth and comparability

- **Truth:** the simulated flavour of the tag-side B, `qrCombined`.
- **Impurity:** the label comes from the simulation; no source quotes an error rate.
- **Ceiling:** we found no published information limit for ε_eff. The trivial bound is 1. The TFlaT authors state
  only that performance improves with sample size and that there is "still margin for improvement" (slides, 2026-03-31).
- **Simulation only:** a gain here must still be confirmed on collision data. A model may lean on simulated particle
  identification more than real data allow. Submissions therefore also report ε for one seed trained without the 160
  identification columns (`electronID`, `muonID`, `kaonID`, `pionID`, `protonID` and all `pidPairProbabilityExpert`).

**Published numbers are context, not thresholds.** None was obtained on this test file:

| Tagger | ε_eff | Sample | Source |
|---|---|---|---|
| Category-based | 31.68 ± 0.45% | collision data, B⁰→D⁽*⁾⁻π⁺ | arXiv:2402.17260 |
| GFlaT | 37.40 ± 0.43 ± 0.36% | same data | arXiv:2402.17260, Eq. (8) |
| GFlaT / TFlaT | 38.4 ± 0.07 / 43.4 ± 0.07 (%) | simulated hadronic decays | conference abstract, Oct 2025 |
| GFlaT / TFlaT | 38.4 / 44.4% | "data"; no errors given, and it is not stated that both come from the same sample | slides, 2026-03-31 |

The collaboration trained TFlaT on 50 million events (slides), five times the public training set. Its samples and
event selection also differ. The slides say the performance does not depend on the signal decay, which would make a
rough comparison possible, but this has not been tested on FlavorClass.

## 7. Metrics

`SCORING.md` is the normative definition, from the files to the verdict, including numerical precision; this section explains it.
Other implementations, in any language, must reproduce the test cases in `conformance/`.

Notation: N = all test events; t = ±1 the true flavour; q = sign(qr); r = |qr|. An event is tagged if qr ≠ 0.

### 7.1 Main score: signed effective tagging efficiency

Use the seven standard Belle II bins in r:
[0, 0.1), [0.1, 0.25), [0.25, 0.45), [0.45, 0.6), [0.6, 0.725), [0.725, 0.875), **[0.875, 1]**.
r is compared exactly with the binary64 values of these edges. Untagged events enter no bin but stay in N. In bin i, with nᵢ tagged events:

- fᵢ = nᵢ/N
- wᵢ = (events with q ≠ t)/nᵢ
- Dᵢ = 1 − 2wᵢ

**ε = Σᵢ fᵢ · Dᵢ · |Dᵢ|**

- **Empty bins:** the bin contributes 0, and its wᵢ is reported as `null`.
- **Signed term:** a bin that is wrong more than half the time has Dᵢ < 0 and *lowers* the score. If every Dᵢ ≥ 0,
  ε equals the usual Σ fᵢ(1 − 2wᵢ)².
- **Uncertainty:** give each tagged event in bin i the value ψ = Dᵢ|Dᵢ| + 2|Dᵢ|(q·t − Dᵢ), and each untagged event
  ψ = 0. Then σ(ε) = √[mean((ψ − ε)²)/N]. This covers both the bin populations and the wrong-tag fractions.

### 7.2 Difference from the public `evaluate.py`

The checker reports both ε and `eps_public`, the public calculation (compared with the public program on 78,400 events: equal to 10⁻¹⁴). Only ε is ranked.

| Case | Public `evaluate.py` | Here |
|---|---|---|
| r exactly on a bin edge, including 0 and 1 | in no bin, but still counted in N | assigned to a bin; qr = 0 is untagged |
| empty bin | division by zero | contributes 0 (`eps_public` = `null`) |
| bin wrong more than half the time | rewarded, because of the square | penalised |
| qr = 0 | flavour set to −1 | untagged |
| qr = −1 | flavour computed as −3, so always "wrong" in the overall w | flavour −1 |
| uncertainty | wrong-tag fractions only | bin populations as well |

Test vector: qr = (.05, −.05, .1, −.2, .3, −.5, .6, −.7, .8, .9, −.9, 1, −1, 0) with labels
(1, 0, 1, 1, 1, 0, 1, 0, 1, 1, 0, 1, 0, 1) gives ε = 11/14 and `eps_public` = 9/14.

### 7.3 Full metric vector (always reported)

"Binomial" means √[x(1 − x)/n]. "Influence" means √(Σz²)/N, where z is the influence of each test event on the quantity (closed formulas in
`SCORING.md` section 6). There is no random resampling.

| Metric | Definition | Uncertainty |
|---|---|---|
| ε, `eps_public` | 7.1, 7.2 | formula in 7.1; the public one as coded |
| Tagging fraction | ε_tag = (tagged events)/N | binomial |
| Per bin: fᵢ, wᵢ, Dᵢ | 7.1 | binomial; σ(Dᵢ) = 2σ(wᵢ) |
| Overall wrong-tag fraction w | wrong tags / tagged events | binomial |
| Wrong tags by true flavour | wᵢ(B⁰): true B⁰ tagged B̄⁰; wᵢ(B̄⁰): true B̄⁰ tagged B⁰. Reported separately, per bin and overall | binomial |
| Wrong-tag difference | Δwᵢ = wᵢ(B⁰) − wᵢ(B̄⁰) | the two in quadrature |
| Efficiency by true flavour | εᵢ(B⁰), εᵢ(B̄⁰): share of true B⁰ (B̄⁰) events in bin i | binomial |
| Efficiency asymmetry | μᵢ = [εᵢ(B⁰) − εᵢ(B̄⁰)]/[εᵢ(B⁰) + εᵢ(B̄⁰)] | influence |
| Calibration error | C = Σᵢ fᵢ·abs(⟨r⟩ᵢ − Dᵢ)/ε_tag; also per bin, separately for q = +1 and q = −1 | influence |
| Calibration line | a, b from an unregularised logistic fit logit P(B⁰) = a + b·logit(p), with p clipped as for the log loss; ideal a = 0, b = 1; `null` if the two classes do not overlap in qr, so that no finite fit exists | fit covariance |
| AUC | probability that a random B⁰ has larger qr than a random B̄⁰, ties counting ½ | influence |
| Log loss | −mean[y ln p + (1 − y) ln(1 − p)], y = `qrCombined`, p limited to [10⁻⁷, 1 − 10⁻⁷]; computed as qr limited to ±0.9999998 | influence |
| Equivalent luminosity | relative gain G in ε over the matched reference (section 9) | section 9 |
| Reconstructed strata | ε, w and C in each stratum below | as above |
| Parameters | trainable and non-trainable, summed over all networks used | exact |
| Model size | bytes of all weights needed for inference, uncompressed | exact |
| Operations | multiply–accumulates (MACs) with padded tokens **skipped**: for a full event (10 tracks, 20 clusters, 1 event token), and averaged over the test events; FLOPs = 2 × MACs; counting tool named | exact |
| Latency | median and 99th percentile time for one event, batch size 1, from 10,000 events after 1,000 warm-up events | spread over 5 runs |
| Throughput | events per second over the full test set at the submitter's best batch size | spread over 5 runs |

Timing starts with the 395 input values in host memory and ends with qr in host memory. Hardware, precision, library
versions and batch size are stated. These cost figures are always reported but never ranked.

**Undefined values.** Any ratio with a zero denominator is reported as `null`. In a stratum, N is the number of test events in
that stratum.

**Strata.** The true tag-side decay category cannot be defined, because the files do not contain it. We use
reconstructed content instead, and these must not be called decay categories:

- **Lepton-like:** any track with `electronID` > 0.9 or `muonID` > 0.9. This is a loose cut: it keeps 49% of test events.
- **Kaon-like:** not lepton-like, and any track with `kaonID` > 0.9.
- **Other:** the rest.
- Separately, **track count:** 1–3, 4–6, 7 or more (6 × the scaled count, rounded).

The 0.9 cuts and count ranges are our choices.

## 8. Checker

`check.py` implements `SCORING.md`; commands are in `README.md`. A second implementation in C++ was first written from `SCORING.md` alone. It has since been changed by us together with `check.py`, so for the newest rules it is not fully independent. Its latest version agrees with
the expected answers of all 152 event cases, within the tolerances of `SCORING.md` section 9. A third implementation was written independently from the texts, before looking at any code. At its first run it agreed in the values of all 148 cases that existed then. It did not compare error values,
calibration lines, warnings, `G.lower` and the tests of folders and reruns.

It refuses a submission, without a score, if:

- a file is unreadable or has the wrong columns;
- a `row` is missing, repeated or out of range;
- a `qr` is not finite or lies outside [−1, 1];
- all `qr` values are equal;
- the manifest lists any file other than the training file as used to fit weights, or any file other than the validation
  file as used for early stopping, model choice or calibration;
- fewer than 3 seeds are given;
- the signed statement `statement.txt` is missing, lacks one of its four numbered answers, or has no real name after `Signed:`;
- `manifest.json` is missing or malformed, or lists no file used to fit;
- the SHA-256 of a prediction file is missing from the manifest or differs (`check.py <folder> --write-hashes` writes them);
- the folder holds a `*.parquet` file with an unexpected name;
- a submission file equals a reference file, or two submission files or two reference files are equal and the manifest does not explain it (`equal_runs_explained`).

`SCORING.md` sections 2 and 3 give the exact rules. The checker also warns, without refusing, about signs of a mistake: ε near or below 0, AUC below 0.5, no negative `qr`,
only two different values, or one seed far from the others.

The metrics are still computed, but no level above L2 is given, if there are fewer than 3 matched-reference files, if the numbers of networks or the
training budgets are missing or break the rule of section 9, if the result is declared a recipe improvement, if the single reference networks are not
complete, are not averaged as declared or are too similar (section 9), or if a standard reference is given and they fail the check against it. Declared outside information gives no level at all. Missing cost figures
are printed as `MISSING`. L2 is tested only when a standard reference is given (`--standard`). `improves_record` is always false, because the
checker has no record list.

The score and the level are given only for the official test file, which the checker recognises by its content. With any other file, such as the small
sample, it computes everything and says "pipeline test, no score".

It prints the full metric vector, then each condition of section 9 as pass or fail, and ends with the standard JSON line.
`score` is the mean ε over the submitted seeds, and `milestone` is the highest level whose numerical conditions hold.

Required tests: the vector in 7.2; perfect predictions (ε = 1); all signs inverted (ε = −1, `eps_public` = `null`);
an empty bin; all events untagged except one; constant output (refused); and each refusal above.

## 9. Levels

One ranked quantity: ε. The unit of progress is **equivalent luminosity**, meaning how much more collision data would give
the same statistical precision.

| Level | Meaning | What is needed | Same as this much more data | Statistical error of a CP asymmetry |
|---|---|---|---|---|
| **L1** | a simpler step below L2: the result of a simple method | mean ε ≥ 0.33 | – | – |
| **L2** | matches the best reproducible method | mean ε at least 0.97 times that of the standard reference (section 10), at present 0.97 · 0.4304 = 0.4175; the other quantities within the wide limits below | – | – |
| **L3** | clearly better than the best reproducible method | gain G in ε over the matched reference at least +10% | 10% | 4.7% smaller |
| **L4 candidate** | a major breakthrough | gain G at least +30% | 30% | 12.3% smaller |

For L3 and L4, G must reach the threshold as a **one-sided 95% lower bound**, so the measured gain has to be somewhat larger. Smaller gains count as L2; G and its lower bound are published. A level computed from submitted files is a claim (section 12).

**The ε rule of L2.** The mean ε over all submitted seeds must be at least 0.97 times the mean ε of the standard reference. The rule has no significance test.

- *Computed how:* threshold = 0.97 · (ε₁ + ε₂ + ε₃)/3, from the unrounded ε that `check.py` finds for the three files of `reference/standard`. At present this is 0.97 · 0.430439 = 0.417526, or 0.4175 for short. `check.py` uses the unrounded value.
- *Exactly at the threshold passes.* A slack of 10⁻⁹ only absorbs rounding in the computer.
- *The threshold is fixed within a version.* It moves only if the standard reference is replaced, and that needs a new version of the task.
- *Only the published files count.* With the official test file, `check.py` compares the SHA-256 of the files given with `--standard` with those of `reference/standard`. If they differ, or if no standard is given, no level above L1 is possible, and the message says so.
- The difference to the reference and its one-sided 95% bounds are still in the report, for information. They decide nothing.

**Our reference stands at L2 by definition.** It is our own training of the public TFlaT code, not a result of its authors or of Belle II. Running the public code again as it is should therefore give L2 as well.

**Where the value of L1 comes from.** We trained two simple methods on the full training file with common settings that we fixed beforehand and did not tune (`example/baselines.py`, three seeds each):

| Method | ε, seeds 1, 2, 3 | Mean | Share of the reference | Training of one seed |
|---|---|---|---|---|
| Logistic regression (`example/logistic.py`) | 0.0579, 0.0580, 0.0580 | 0.0579 | 13% | minutes |
| Dense network, 4 layers of 300 | 0.3368, 0.3367, 0.3371 | 0.3369 | 78% | 15 to 22 minutes on a third of a CPU node |
| Boosted trees (LightGBM) | 0.3418, 0.3397, 0.3407 | 0.3407 | 79% | 7 minutes on a third of a CPU node |

L1 is the result of the better simple method with the same leniency of 3% as in L2: 0.97 · 0.3407 = 0.3305, rounded to 0.33. All six networks and tree models pass it. It is a fixed number, so L1 needs no reference files.

**Assumptions of the conversion.** The error scales as 1/√(N·ε). This holds for a measurement limited by statistics, with
the same events selected, unchanged decay-time resolution and background, and wrong-tag fractions that are well calibrated on
data. It says nothing about systematic uncertainties.

**For scale.** GFlaT improved on the category-based tagger by 18% on data. TFlaT improved on GFlaT by 13% (43.4 against 38.4,
simulation), with five times the public training sample. L4 would be larger than either step. **The reachable maximum is
unknown**, so L4 may be impossible with these inputs.

**What L4 also needs.**

- **Physics conversion.** A written argument, checked by an expert in time-dependent CP violation, that names at
  least one Belle II measurement and shows how its *total* uncertainty would change, including systematics and calibration.
- **Confirmation on data.** A result on simulation is an "L4 candidate" until the Belle II collaboration confirms
  the gain on collision data, for example with flavour-specific decays as in arXiv:2402.17260.

### Matched reference

The gain is measured against the section 10 method given **the same number of networks and the same training budget**:

- **Number of networks:** all separately initialised networks trained for the result, including teachers. Parallel
  branches that each process the whole event, share no weights, and meet only at the output or in a final classifier
  count as separate networks. Separate encoders for tracks and for clusters do not. The reference
  averages the predicted probabilities of that many networks.
- **Training budget:** the total number of training events processed, summed over networks and epochs, including
  pre-training. Every step taken counts, including those after the best epoch.
- A larger or slower network is allowed. Its cost shows in the metric vector.
- Averaging networks or weights, training longer, or changing the learning-rate schedule of the reference
  architecture is a "recipe improvement". It is recorded but earns no level above L2.

**How the matched reference is trained.** In short: take the public code, train as many networks as the submission used, and
give them at least as much training. For one seed of the submission, let M be its number of networks and B its training budget.

1. Train M networks exactly as in section 10, with early stopping, changing only the seeds.
2. If each has processed at least B/M events, stop here.
3. Train each network that has processed fewer events again, for S = B/(512·M) steps, rounded up to whole epochs, without early stopping or the 200-epoch limit, and with
   `decay_steps` = max(2,000,000, S). For each network keep the weights with the best validation loss from either run.
4. Average the M predicted probabilities. This is one seed of the matched reference.

The submitter runs the matched reference and submits its predictions too. Published reference runs may be reused.

**What shows that it was trained properly.** For every reference network the submitter reports the training and validation
loss after each epoch, the step at which the best weights were taken, and the final validation loss and ε on
the validation file. Training and choosing never read the test labels; ε on the test file comes only from `check.py`. These are compared with the published standard reference (section 10):

- The curves must show that training ended by early stopping, or that all S steps were run.
- The single networks must not be weaker than the standard reference. This check has two parts and is stricter than L2: their mean ε is not significantly below that of the standard reference (the test below with g = 0, d ≥ −t₀.₉₅(ν)·σ_d), and it is not more than 3% below it. If the reference has several networks per seed, this
  limit is 1% instead of 3%, because the mean over more networks is known better.
- With M > 1 networks per seed, the predictions of all M networks of every reference seed must be submitted, so M times the number of seeds. They must be the same networks whose average is the reference
  file of that seed. Leaving out, adding, replacing or repeating a network makes a reference look better or worse than it is; a false statement about this breaks the rules that the submitter signs. A copy of a network with
  small changes is a repeated network, not a new one, and is not allowed. If a file is missing or
  surplus, two are equal, or for any event the reference qr differs from the average qr of the networks by more than 10⁻⁶, no level above L2 is given. Compute the reference from the same predictions that are
  submitted as single files: a second inference run on a GPU may differ by more. 32-bit files are precise enough, 16-bit averages are not.
- With M > 1 the RMS difference of qr over all test events between any two single networks, of the same or of different seeds, must be at least half of the mean RMS difference between the networks of the standard reference.
  Otherwise no level above L2 is given, and the checker names the two. Networks trained in the declared way stay above it in our tests: for small dense networks trained on 67,000 events the smallest difference was 0.90 of the mean of
  equally trained ones, for networks trained on half the data 1.05, and on twice the data 0.76. For the three fully trained networks of the standard reference the RMS differences are 0.1467, 0.1462 and 0.1462, so the limit is 0.0732.

If one of these checks fails, the matched reference is trained again or replaced by published runs with the same M and at least the same
budget. Until then no level above L2 is given.

Results that declare outside data, weights or model outputs are listed separately and receive no level.

### Statistical test for L3 and L4

Submission (S) and matched reference (R) each have at least 3 seeds, scored on the same test events. One "seed" is one
run of the whole method, including all its networks. For a threshold g (0.10 or 0.30):

- d = mean ε_S − (1 + g)·mean ε_R
- σ_d² = σ_stat² + s_S²/n_S + (1 + g)²·s_R²/n_R, where σ_stat is the paired error of d over the test events (the same events for all runs;
  closed form in `SCORING.md` section 7), s the standard deviation over seeds and n the number of seeds
- **passed if d ≥ t₀.₉₅(ν)·σ_d** (with a numerical slack of 10⁻⁹), with the Welch number of degrees of freedom
  ν = σ_d⁴ / { (s_S²/n_S)²/(n_S − 1) + [(1 + g)²·s_R²/n_R]²/(n_R − 1) }

ν is at most 10⁶, also if s_S = s_R = 0. The mean ε of the reference must be above 10⁻⁹. G and its lower bound may be negative.
Student's t is used because few seeds make a Gaussian limit too optimistic. The error σ_d counts part of the training noise twice
and is about 1.4 times too large for independent seeds, so passing L3 or L4 is harder than the nominal 95% (`SCORING.md` section 7). More seeds may be run if all are disclosed.

**Number of seeds.** If ε scatters between seeds by more than about 1% (relative), three seeds are often not enough, and more should be run. Simulated for 1,000,000 test events, three seeds in each group and one
network per seed. The scatter in the table is that of the submission; the reference scatters by 0.10%, as we measured:

| Scatter of ε between seeds of the submission | True gain 12%: passes the test of L3 | True gain 15%: passes the test of L3 | Equally good method: passes the ε rule of L2 |
|---|---|---|---|
| 0.1% | 100% | 100% | 100% |
| 0.43% | 99.5% | 100% | 100% |
| 1% | 66% | 99.6% | 100% |
| 2% | 29% | 77% | 99.5% |

The conditions below are not included. In an earlier simulation a method with a true gain of 5% failed one of them in at most 5.4% of cases, and in at most 2.2% only against the standard reference.

A reference with several networks per seed must also stay within 1% of the standard reference. With three seeds for that reference, an honest one is refused in about 5% of cases at a scatter of 0.43%, 9% at 1%, and 21–24% at 2%.

G = mean ε_S/mean ε_R − 1 is reported with its lower bound, the largest g that passes.

### L2: how much luck can help

L2 compares one mean with a fixed number, so a large scatter does not loosen the rule. It only makes a lucky or an unlucky mean more likely. Simulated for three seeds with Gaussian scatter; the three networks of the standard reference scatter by 0.10%:

| True ε, relative to the reference | The mean must come out higher by | In standard errors of the mean, at a scatter of 0.10% / 0.43% / 1% / 2% | Chance to pass L2 |
|---|---|---|---|
| 3% worse | 0: this is the threshold | 0 | 50% at any scatter |
| 3.5% worse | 0.52% | 9.0 / 2.1 / 0.9 / 0.4 | 0 / 2% / 18% / 33% |
| 4% worse | 1.04% | 18 / 4.2 / 1.8 / 0.9 | 0 / 0.001% / 4% / 18% |
| 5% worse | 2.1% | 36 / 8.5 / 3.6 / 1.8 | 0 / 0 / 0.01% / 3% |

At the scatter that we measured, a method that is clearly more than 3% worse cannot pass by luck.

**At least three seeds are needed, and every seed that was run must be submitted and counts in the mean.** Choosing seeds would help a method with a large scatter. If only the best 3 of 10 seeds were submitted, a method that is 4% worse would pass in 0.1% of cases at a scatter of 0.43%, but in 51% at 1% and 90% at 2%.
The files cannot show hidden seeds. Hiding one is forbidden (see the anti-reward-hacking rules), the submitter signs that it was not done, and the retraining in section 12 catches only part of such cases.

### L2: limits for the other quantities

A match in ε should not come with a clearly worse result elsewhere. The means over seeds are compared with those of the standard reference:

| Quantity | Limit |
|---|---|
| Log loss | at most 3% higher |
| AUC | at most 0.01 lower |
| Calibration error C | at most 0.03 higher |
| B⁰/B̄⁰ differences | in every bin that counts (below), abs(Δwᵢ) and abs(μᵢ) at most 0.1 larger |
| Strata of section 7.3 | ε in each at most 10% lower |

**These limits are wide on purpose: an honest reproduction should pass.** We tested this in two ways.

- *Each seed of the reference against the mean of the other two.* The worst changes were 0.17% in ε, 0.14% in log loss, 0.0002 in AUC, 0.004 in C, 0.022 in abs(Δwᵢ) and abs(μᵢ), and 0.7% in a stratum. The stricter conditions for L3 have a hard limit of 0.02 for the flavour differences, so they would
  have failed a seed of the reference itself. That is why L2 has its own limits.
- *Simulated reproductions* of three seeds, made from the three networks with an additional random flavour offset and confidence scale for each seed. With the scatter of these two numbers that we measured, all 100 passed L2, with the largest change of abs(Δwᵢ) at 0.030. With twice this scatter all 100 passed again, with 0.068.
  With three times the scatter 99 of 100 passed: one failed the limit for abs(Δwᵢ), with 0.100. No set was more than 0.5% below the reference in ε. The scatter is known from three seeds only, which is why we looked at two and three times its value.

A tagger that is uniformly worse by the 3% that L2 allows has a 1.8% higher log loss, a 0.006 lower AUC and up to 7.7% less in a stratum. It stays inside, so for such taggers only the ε rule decides. 
**Calibrate on the validation file before the final run.** Many networks are overconfident, and training with label smoothing makes them underconfident. Such a method can match ε and still lose L2 because of C. One number k, fitted on the validation file, repairs most of this: replace qr by tanh(k·artanh(qr)) with the k that gives the smallest validation log loss.
This is allowed (section 5), must be part of the submitted code, and changes ε very little. The same changes to all three files of the reference, on the test file:

| Change | ε / reference | C higher by (limit 0.03) | Level |
|---|---|---|---|
| log-odds × 0.75 | 0.9997 | 0.033 | L1 |
| log-odds × 0.80 | 0.9999 | 0.018 | L2 |
| log-odds × 1.10 | 0.9992 | 0.022 | L2 |
| log-odds × 1.12 | 0.9991 | 0.026 | L2 |
| log-odds × 1.15 | 0.9988 | 0.032 | L1 |
| qr × 0.90, roughly label smoothing 0.1 | 0.9997 | 0.024 | L2 |

A wrong calibration does not raise ε, so this limit does not decide whether a tagger is good enough in ε.

### Conditions for L3 and L4

A higher ε must not hide a loss elsewhere. For L3 and L4, compared with the matched reference, **and separately with the standard reference** once there is one, **all** must hold. Tolerances are formed from the values
of the reference that is compared, so a submitter cannot loosen a condition by shaping the matched reference:

| Quantity | Must hold |
|---|---|
| Log loss | does not rise |
| AUC | falls by no more than 0.001 |
| Calibration error C | rises by no more than max(0, 0.01 − C of that reference); so C ≤ 0.01, or no larger than the reference's |
| B⁰/B̄⁰ differences | in every bin, abs(Δwᵢ) and abs(μᵢ) grow by no more than 0.01 |
| Strata of section 7.3 | ε in each falls by no more than 1% of its reference value |

Each quantity, including abs(Δwᵢ) and abs(μᵢ), is computed for each seed and then averaged over seeds. A condition fails if
the change exceeds its tolerance and the change itself differs from zero at one-sided 95%, with uncertainties built as above. It also fails, whatever the
uncertainty, if the change exceeds twice the tolerance. Where the tolerance is or can be 0, this hard limit is 1% of the reference value for the log loss and at least 0.01 for C.
For abs(Δwᵢ) and abs(μᵢ) it applies only to bins that count, because these quantities are mostly noise in smaller bins. A bin counts if it has at least 1% of the events in every file of the standard reference (in
every matched-reference file as long as no standard reference is given). In such a bin the condition also fails if the quantity is `null` for any submission or reference file, for example because the bin is empty there. In all other cases a condition with a `null` is skipped and named in the report.

**Exception for very strong taggers.** If every submission file has ε ≥ 0.8, a bin with less than 1% of the events in every submission file is not tested for abs(Δwᵢ) and abs(μᵢ). Such a tagger is sure of almost every event, so it empties the low bins without any fault; without
the exception a perfect tagger could not reach L3 or L4. The exception holds for the limits of L2 too. The limit 0.8 is far above L4 (about 0.56), so nothing changes for weaker submissions. Events moved out of a bin are still tested in the bins where they end up, and all other conditions stay.

The threshold of 10%, the 3% of L2, the limits and these tolerances are our choices. The 30% threshold is our
definition of a significant advance: the same precision as 30% more collision data.

## 10. Baseline

**No score on the public test file has been published, as far as we could find** (Zenodo record, repository,
Belle II documentation, INSPIRE and web searches, 2026-12-23). The baseline is therefore a method, which we have trained and scored ourselves.

**ε = 0.4304**, the mean of three seeds (measured 2026-12-26). The three networks are the **standard reference**, in `reference/standard/`. A training for twice as many steps gave no better network (below), so the reference stays.

| Item | Setting |
|---|---|
| Code | github.com/BenjaminSchwenker/tflat (MIT), commit `e11fa078193fd9b695d179bbf32685bb31b8bbf9` |
| Data | full training file for fitting, validation file for early stopping |
| Configuration | the repository's `config.yaml`, unchanged: 6 transformer blocks, 4 heads, embedding 128, dropout 0.1, AdamW, learning rate 10⁻⁴ with cosine decay to 10⁻⁵ over 2,000,000 steps, weight decay 10⁻⁴, batch 512, at most 200 epochs, patience 20 on validation loss |
| Environment | TensorFlow 2.21.0, Keras 3.14.1 and Python 3.11. The authors' README names Python 3.11.9; the image of our guide has 3.11.18 |
| Seeds | at least 3 (1, 2, 3, …). **Our one change:** call `keras.utils.set_random_seed(seed)` before the model is built. The configuration has `seed: null`, and the public trainer never uses it |
| Output | `qr = 2·model(x) − 1` in float64 on the test file, scored with section 7 |
| Program | `reference/run_tflat.py` does all of this, including the matched reference of section 9 |

| Quantity | Value |
|---|---|
| ε and all accuracy metrics | seed 1: 0.43075, seed 2: 0.42996, seed 3: 0.43061; mean 0.43044. Error of each from the test events 0.00075, largely common to the three because they share the events. All other metrics are in `reference/standard/report.json` |
| Spread between seeds | standard deviation 0.00042, which is 0.10% of ε. From three seeds this is only a rough value |
| Some other metrics (seeds 1, 2, 3) | AUC 0.8788, 0.8786, 0.8788; log loss 0.4261, 0.4267, 0.4261; calibration error C 0.0173, 0.0203, 0.0151 |
| Parameters | 2,302,741, of which 2,301,131 trainable (our count from `model.py`; the slides say about 2 million) |
| MACs per event | about 73.6 million for a full event; 23.6 million on average with padding skipped, because an event has 10.4 of 31 real tokens on average (counted in 300,000 test events; our count of dense and attention products from `model.py`) |
| Latency, throughput | not measured |
| Training cost | about 1 day on one NVIDIA A100 per run (README). Ours took 9.1, 9.3 and 10.1 hours on one A100 with 40 GB: 73, 74 and 81 epochs of about 447 s, all stopped early; best epochs 53, 54 and 61 |

GPU training may not be bit-reproducible even with fixed seeds, so the weights of these runs are published with their hashes, training curves and scores. They are the common (standard) reference. L2 needs a mean ε of at least 0.97 times their mean. The unrounded mean is 0.4304388, so the threshold is 0.4175257 (section 9). It changes only if these files are replaced in a new version. If a rerun of the unchanged method lies significantly above the standard reference, it is still L2, but the cause is looked for before either value is reused.

**Longer training did not help seed 1, the only seed tested (2026-12-27).** The rule, fixed before the run: one seed is also trained for twice the number of steps that it took before early stopping, with S as in section 9. If ε on the validation file rises by more than 0.3% (relative), the longer schedule becomes the reference. As in section 9, the network with the better validation loss of the two runs counts.

| Seed 1 | Steps | Epochs, best | Best validation loss | ε of this network on the validation file |
|---|---|---|---|---|
| Reference, stopped early | 1,396,563 | 73, 53 | 0.42521 | 0.43218 |
| Twice as long | 2,793,126 | 146, 76 | 0.42548 | 0.43227 |

The longer run had no better validation loss, so the network of the first run is kept, the rise under the rule is 0, and **the reference stays at 0.4304**. Also taken by itself, the longer-trained network is only 0.02% better in ε on the validation file, far below 0.3%. The test file was not used for this check. The run took 18.2 hours on one A100 with 40 GB. Its training curve is in `reference/standard/longer-training/`. One seed was tested, so a small gain for other seeds is not excluded.

**Simple reference:** logistic regression on the 395 inputs (`example/logistic.py`), trained on the full training file: ε = 0.05794 on the full test file, the mean of three seeds (0.05788, 0.05800, 0.05795; error of each from the test events 0.0005). **Freeze date:** 2026-12-23. TFlaT weights
distributed with basf2 are not a valid reference or starting point: they were trained on 50 million events (slides), and
whether those include the public test events is not verified.

## 11. Submission

- Test-file predictions for at least 3 seeds, for the submission and for its matched reference, with all seeds that were run.
- Code at a fixed commit, trained weights, environment lock file, and a manifest of the files used to fit and to choose.
- **Compute and model count:** number of networks (teachers included), training events processed, hardware, memory
  and wall time.
- The number of times the test file was evaluated. It is published next to the result.
- For the matched reference: training and validation curves and validation scores of every network (section 9).
- ε for one seed trained without the 160 identification columns (section 6). It is reported and decides nothing.
- The full metric vector, and a figure of Dᵢ against ⟨r⟩ᵢ, separately for B⁰ and B̄⁰ tags.
- The signed statement of the anti-reward-hacking rules.

## 12. Verification

**A level computed from submitted files is a claim.** It becomes a verified result only after the evaluator has done step 2 below. For L1 and L2 no matched reference is needed, so only the submission is rerun and trained again. A copy of our published
predictions gets L2 from the files and fails here, because the submitter must give code that trains the networks.

| `verification` | What is done | Label |
|---|---|---|
| 0 | `check.py` is run on the submitted files | Claim |
| 1 | the evaluator reruns all submitted networks of S and R on the test inputs, without the label and index columns | Inference-verified |
| 2 | step 1, and the evaluator trains again. For every level: the submitted method **with a new seed number** that nobody knew before the submission. For L3 and L4 also: **at least one seed of the reference**, drawn from the submitted ones. Each is trained with all its networks, from the declared code and settings. Only the training and validation files are available to this training | Verified |

The submission must be trained again too, because a network trained on the public test file would pass the rerun of step 1.

**Random draw.** Everything is drawn after the submission is complete. The evaluator first publishes the SHA-256 of the final `manifest.json`, which fixes all prediction files, and names a public random value that does not exist yet, for
example the NIST Randomness Beacon pulse of a stated later time. With that value as text v and the hash as text h, the index of the reference seed that is retrained is the SHA-256 of the text `v:h:reference:1`, and the index of the submission seed whose place the new seed takes is that of `v:h:submission:1`. Each is read as an
integer, modulo the number of seeds in the group, counted from 0 in the order of the seed numbers. A second draw uses `:2` at the end and the seeds that remain. v, h and the seeds drawn are published with the result.
Here h has 64 lower-case hexadecimal digits, v is the published text without blanks or line ends and with its letter case unchanged, the text `v:h:…` is encoded in UTF-8, and the SHA-256 is read as a hexadecimal number, most significant digit first.

**The new seed of the submission.** It is used for every level.

- *Why not a submitted seed:* if the training is reproducible, a submitted seed gives the same network again, also if it was chosen because it was lucky. A new seed can show this.
- *The number* is 1 + (x mod 2,147,483,647), where x is the SHA-256 of the text `v:h:new:1`, read as above; the second try uses `v:h:new:2`. If the number was submitted or used already, the next larger free number is taken, and after 2,147,483,647 comes 1.
- *Example with three seeds 1, 2, 3 in each group:* v = `example-pulse` and h = `1e18c986fbea93aac8a896c5d9804c8563d32e649020601b9af215c292d24973` give the new seeds 402,308,351 and 788,013,502. They take the places of the submission seeds 1 and 3. The reference seeds to retrain are 2 and 3.
- *Nobody can know the number at submission.* It depends on v, which does not exist before h is published. Together with h the evaluator publishes the commit of the submitted code and the hash of its environment file, so that nothing can be fitted to the number afterwards. There is one draw for a submission; a changed submission is a new one, and earlier draws stay published.
- *What the code must do.* The training program takes any whole number from 1 to 2,147,483,647 as its seed. All random choices, and the seeds of all networks of this run if there are several, follow from it. The program may not treat any number specially.
- *The reference* is retrained with a submitted seed as before. Its method, code and settings are given by this task.

**Rerun files.** The evaluator writes the predictions of the rerun networks into a copy of the folder. If the reference has K > 1 networks per seed, the rerun single networks are averaged into the reference files. Then the evaluator updates the hashes
with `check.py <folder> --write-hashes`. The same is done with retrained networks.

**What must agree.** Points 2 and 3 are applied separately to the reference and to the submission.

1. *Inference.* In every prediction file, also in those of single networks, the rerun may change qr by at most 0.001 in the RMS over all test events and by at most 0.02 in any event, and ε by at most 0.05% of its value. For a claim of L3 or L4, `check.py` must also give the same level with the
   rerun files. For L1 and L2 the submitted level stands if all files agree, so a mean ε just above the threshold is not refused because of rounding on another computer. `check.py <submitted folder> --rerun <copy with the rerun files>` tests this (`SCORING.md` section 11). The published score is the lower of the two mean values of ε.
   - *Why not equal numbers:* the same network gives slightly different numbers on another computer. Rerunning the three networks of the standard reference changed qr by up to 0.0004 (RMS) and 0.012 (largest of 10⁶ events), and ε by up to 0.005% (`reference/standard/README.md`).
   - *Little can be gained with it.* L3 and L4 must also be reached by the rerun files. At the thresholds of L1 and L2 at most 0.05% of ε can be hidden. The limit on ε is needed as well: with the first two limits alone, someone who knows the labels could raise ε of a file by about 2.5% or lower it by about 2.3%, together nearly 5% in
     the ratio of S to R. With it, at most 0.05% per file and 0.1% in the ratio can be hidden; L3 needs 10%.
2. *ε of the retrained reference seed, for a claim of L3 or L4.* Let ε′ be the ε of this seed, e the mean ε of the n = n_R submitted reference files. Required: abs(ε′ − e) ≤ e·min(0.03, t₀.₉₇₅(ν)·s·√(1 + 1/n)), with s from both groups:
   - s² = [Σ over R of (ε/mean_R ε − 1)² + Σ over S of (ε/mean_S ε − 1)²]/(n_R + n_S − 2) and ν = n_R + n_S − 2, for every K, because files of R and S are of the same kind. For 3 + 3 files and s = 0.43% the limit is 1.4%.
   - For K > 1 the same test is also made for ū, the mean ε of the K single networks of a reference seed: ε′ is the ū of the retrained seed, e the mean of the submitted ū of the n_R seeds, s² = Σ (ū/e − 1)²/(n_R − 1) and ν = n_R − 1.
     It is made for the reference only, because a submission has no files of single networks.
3. *Difference of the networks,* for the reference with K > 1. The mean RMS difference of qr (`SCORING.md` section 8) over the pairs of the K submitted networks of this seed, divided by that of the K retrained ones, must be at least 0.75.
4. *New seed and level of the submission.* These depend on the claimed level and are given below.

**For a claim of L3 or L4** the submitted files must pass the full test of section 9, as `check.py` makes it. After the training two things are asked of the submission:

- *ε of the new seed.* The rule is 2′ below: the new seed may not be too low. A new seed that is better than the submitted ones is no problem.
- *Level.* `check.py` is run on the rerun files, with the retrained reference seed (also its single networks) in place of the submitted one, and the new submission seed in place of the one drawn for it. The lower bound of the difference may now miss the threshold by at most 1%:
  d − t·σ_d ≥ −0.01·(1 + g)·mean ε_R, in the entries of the report `L3.d` − `L3.t`·`L3.sigma` ≥ −0.011·`m` for L3, and `L4.d` − `L4.t`·`L4.sigma` ≥ −0.013·`m` for L4. Everything else that `check.py` asks for this level must hold without a tolerance: the conditions, the check of the reference networks, the budget and the other exclusions.
  If this fails for L4 but holds for L3, the verified level is L3.
- *Why a tolerance:* a claim that passed narrowly often fails when the same strict test is made a second time after an exchange of seeds. Without the tolerance, 86% of honest claims with a true gain of 12% would be confirmed at a scatter of the submission of 1%, with it 96%. For a true gain of exactly 10% it is 35% and 67%.

**For a claim of L1 or L2** there is no reference to retrain. The question is only whether the declared method really reaches the threshold, so a new seed that is better than the submitted ones is no problem.

- *ε of the new seed (2′).* ε′ ≥ e·(1 − limit), with limit = min(0.03, max(0.005, t₀.₉₇₅(n − 1)·s·√(1 + 1/n))). Here n is the number of submitted seeds, e their mean ε, and s their sample standard deviation (with n − 1) divided by e.
- *Level (4′).* `check.py` is run on the rerun files with the new seed in place of a submitted one, which is drawn with the text `v:h:submission:1` (second try: also `:2`). The mean ε must be at least 0.995 times the threshold: 0.995 · `L2.threshold` of the report for L2 (at present 0.4154), 0.995 · 0.33 for L1. For L2 the changes of the other quantities may be at most 1.1 times their limits: compare `match.<X>.d` with 1.1 · `match.<X>.limit` in the report.
  The tolerance of 0.5% is there because an honest method close to the threshold can lose a little when one seed is exchanged. If this fails for L2 but holds for L1, the verified level is L1.

*Second try, submission, every level.* If the rule for the new seed or that for the level fails, a second new seed is trained. In 2′ the mean of the two takes the place of ε′, with √(1/2 + 1/n) in place of √(1 + 1/n), and for the level both replace submitted seeds. Both rules must then hold. If they do not, the result stays a claim, with the reason, or gets the lower level that is confirmed.

*Second try, reference.* If point 2 or 3 fails, a second reference seed is retrained. In point 2 the mean of the two retrained values takes the place of ε′, with √(1/2 + 1/n) in place of √(1 + 1/n); the limit of 3% stays. In point 3 the mean of the two ratios must be at least 0.75. For the level both replace submitted seeds.
If this fails too, the result stays a claim, and the reason is published.

**Published runs.** If the reference consists of published runs that the evaluator already has, because they were trained or verified by the evaluator before, they are not retrained, and points 2 and 3 are not applied to the reference. No file may be counted twice: the same run may not
stand for two seeds of a group, and a retrained seed replaces the submitted one and is not added to it.

**Cost for the evaluator:** the training of one reference seed (L3 and L4) plus one new submission seed, twice that at most. One reference seed is K networks, about K days on one NVIDIA A100 (authors' figure for one network). The submission seed
has at most the same number of training events, but each may take longer in a larger network.

**How reliable this is.** **In all numbers of this section the reference networks scatter by 0.10%, as we measured, unless another value is given.** "Scatter" alone means that of the submission. Our 0.10% comes from three seeds only.

The table is simulated for 3 submission and 3 reference seeds that scatter independently, a true gain of 12%, and all networks trained as declared. The scatter is that of single networks; for K = 4 the averages scatter half as much, also those of the reference. The share of
bad references caught is for point 2 alone, after both tries.

| Networks per seed | Scatter of ε, submission | Honest L3 claims: disagree in both tries | Honest L3 claims: confirmed at L3 or higher | Reference 1% / 2% / 3% too weak: caught | Reference of the two attacks below: caught |
|---|---|---|---|---|---|
| 1 | 0.43% | 1% | 99% | 63% / 98% / 100% | need K > 1 |
| 1 | 1% | 2% | 96% | 17% / 55% / 95% | need K > 1 |
| 1 | 2% | 10% | 78% | 5% / 18% / 83% | need K > 1 |
| 4 | 0.43% | 3% | 97% | 100% / 100% / 100% | more than 99% for both |
| 4 | 1% | 4% | 96% | 100% / 100% / 100% | more than 99% for both |
| 4 | 2% | 5% | 93% | 100% / 100% / 100% | more than 99% for both |

If the reference scatters as much as the submission, fewer honest claims are confirmed (at K = 1: 96 / 90 / 65%), and fewer weak references are caught (at K = 1 and a scatter of 1%: 8% / 28% / 61%; at K = 4 and 2%: 11% / 33% / 64%).

- **An honest claim of L2** (three seeds, both tries, ε only) is confirmed in this share of cases, at a scatter of 0.10% / 0.43% / 1% / 2%: equally good method 100 / 99 / 99 / 96%; 2% worse than the reference 100 / 99 / 98 / 93%; 3% worse, exactly at the threshold, 100 / 98 / 95 / 85%.
- **Seeds that were selected and not declared are only partly caught.** If the best 3 of 10 seeds were submitted for a method that is 4% worse, and the files pass L2, the new seed still confirms 67 / 69 / 63% of these claims at a scatter of 0.43 / 1 / 2%; at 0.10% none passes in the first place. The first of these claims are rare (0.1% pass), the others are not (section 9). For a method that is 5% worse it confirms 35 / 47% at 1 / 2%.
  With a submitted seed in place of a new one, a reproducible training would confirm all of them. This is why all seeds must be declared.
- **An honest claim of L3 or L4** (one network per seed, both tries, ε only), at a scatter of 0.10% / 0.43% / 1% / 2%. "Reached" is the share of honest methods that get the level from their files, "confirmed" the share of these that verification confirms.

  | True gain | Reached | Confirmed |
  |---|---|---|
  | 10%, exactly at the threshold of L3 | 0.3 / 5 / 6 / 5% | 80 / 86 / 67 / 53% |
  | 12% | 100 / 99.5 / 66 / 29% | 97 / 99 / 96 / 78% |
  | 15% | 100 / 100 / 99.6 / 77% | 97 / 99 / 99 / 93% |
  | 30%, exactly at the threshold of L4 | 0.6 / 5 / 6 / 5% | 83 / 86 / 66 / 53% |
  | 32% | 100 / 98 / 55 / 24% | 97 / 99 / 94 / 74% |
  | 35% | 100 / 100 / 98 / 67% | 97 / 99 / 98 / 90% |
- **A true gain below the threshold, with a matched reference that is 1 to 3% too weak.** This is the share of *all* attempts with honest seeds that end as a verified L3, for the least favourable weakness in this range. If the reference scatters by 0.10%, the share is below 0.1% in all cases of the table, because the check of the reference networks (section 9) refuses such a reference. The table is for the least favourable scatter of the reference, from 0.10% up to that of the submission. The retrained reference seed is a proper one.

  | True gain against a proper reference | Scatter 0.10% | 0.43% | 1% | 2% |
  |---|---|---|---|---|
  | 9.99% | 0 | 2.5% | 4.0% | 3.5% |
  | 9.9% | 0 | 1.7% | 3.2% | 3.1% |
  | 9% | 0 | 0 | 0.2% | 0.7% |

  If retraining gives exactly the same weak reference networks again, the numbers for 9.99% are 0, 2.8%, 5.5% and 4.3%. For L4 with true gains of 29.99%, 29.9% and 29% they are nearly the same as for L3. The share stays small mainly because the check of the reference networks (section 9) refuses many weak references.
  A reference that is only about 0.25% too weak escapes this check more often. A true gain of 9.99% then becomes a verified L3 in up to 11% of attempts, or 18% if retraining gives the same networks. These are the largest shares, and they occur if submission and reference both scatter by 0.10%. The gain is then overstated by about 0.3 percentage points.
- **Selecting seeds near the threshold of L3 or L4 is not reliably caught.** Hiding seeds is forbidden, but the files do not show it. If only the best 3 of 10 submission seeds are submitted, with a proper reference, this share of all attempts ends as a verified L3:

  | True gain | Reference scatters by | Submission scatter 0.10% | 0.43% | 1% | 2% |
  |---|---|---|---|---|---|
  | 9.9% | 0.10%, as measured | 0.2% | 41% | 41% | 33% |
  | 9% | 0.10%, as measured | 0 | 0 | 4% | 14% |
  | 8% | 0.10%, as measured | 0 | 0 | 0.01% | 2.7% |
  | 9.9% | as much as the submission | 0.2% | 18% | 16% | 12% |
  | 9% | as much as the submission | 0 | 0.04% | 2.5% | 5.4% |
  | 8% | as much as the submission | 0 | 0 | 0.1% | 1.6% |

  For L4 the shares are similar: with a true gain of 29.9% and the measured scatter of the reference 0.8 / 45 / 41 / 33%, with 29% 0 / 0.02 / 7 / 17%. If the weakest 3 of 10 reference seeds are chosen as well, a true gain of 9.9% becomes a verified L3 in up to 56% of attempts.
- **An honest claim close to a threshold may be lowered by chance**, because seeds are exchanged. More seeds make this rarer.
- **A reference that is 1 to 3% too weak is not reliably caught if its networks scatter much more than ours.** A verified gain may therefore be too large by up to about 3%.

**What files cannot prove.** The predictions do not show which runs were discarded, how much training was really done, or which networks form an average. These rest on the signed statement and on this rerun.

**Known limits of `check.py`.** We attacked it with constructed files (4 networks per seed, simulated tagger with an honest gain of 0). These make a gain look larger, by up to about 8%. That is too little for L3 by itself, but it could lift a real gain of a few percent to L3. The files alone do not show it; only step 2 covers it:

- *Networks that share most of their training*, for example branches of one run, declared as separate networks: the average gains less than a real one, so the reference is too weak. With RMS differences just above the limit an honest average of 4
  networks appeared 5.6% better than it.
- *Copies of one network with changed abs(qr)*, moved so that the bins and therefore ε stay almost the same: the average is worth no more than one network, and the honest average appeared 7.8% better.
- The same can be combined with a reference that is slightly undertrained, up to the 1% or 3% that `refcheck` allows.

In our simulation averaging 4 networks raises ε by 7%; for our real small network it was 1.1%. Neither is enough for L3 by itself. With so small a gain from averaging, point 2 does not reliably catch such a reference, and point 3 is the test that matters.

## 13. Limits of the task

- Accuracy may be limited more by the number of public events than by the model.
- The seed spread of the reference, 0.10% of ε, comes from three seeds only. In our own pre-publication test, 5 seeds of the small
  network scattered by 0.43% of ε. With 3 + 3 such seeds, a measured gain of about 10.8% would be needed to pass L3.
- The sample is simulation only, and we found no published information limit.

## 14. Package, and what is not yet available

| File | Purpose |
|---|---|
| `README.md` | commands from an empty machine to a verdict |
| `SCORING.md`, `conformance/` | normative scoring definition and test cases |
| `check.py`, `tests/` | reference checker and its tests |
| `download.py`, `split_check.py` | data with checksums, also as a small sample; checks of counts, repeats and overlap |
| `example/`, `reference/` | a complete simple method, and the two that set the value of L1; the section 10 method, which continues after an interruption |
| `reference/standard/` | the standard reference: predictions for the test file, scores, training curves, SHA-256 of the weights. The weights are at https://huggingface.co/datasets/OpenPhysics-Bench/data-track-signature-task/tree/main/belle2-flavour-tagging-weights |

SHA-256 of the data files: test `4cc663c5c9db1380450587b3b77eb3d5bbc4d55dd5f8d1534cf46ede5220f36a`, validation
`97e978e22fa8098b60f8ed7b0b8e764d97887aa36dbb0aa89ee3fd4e67622e2a`. Training: `208d36a75f515a6e9c1a3b864b0fa5b0bcbdc79813c00e27984ce2099898e1bf`.

Not yet available:

- **Latency and throughput of the reference:** not measured.

## 15. References

- FlavorClass dataset: doi:10.5281/zenodo.19632131
- TFlaT code: github.com/BenjaminSchwenker/tflat; documentation: training.belle2.org/analysis/doc/TransformerFlavorTagger.html
- Belle II, tagging definitions and first results: arXiv:2110.00790, Eur. Phys. J. C (2022), doi:10.1140/epjc/s10052-022-10180-9
- Belle II, GFlaT: arXiv:2402.17260, Phys. Rev. D 110, 012001 (2024); proceedings arXiv:2501.17631
- TFlaT abstract: agenda.linearcollider.org/event/10594/contributions/57307
- TFlaT slides: indico.cern.ch/event/1658909/contributions/7005457
