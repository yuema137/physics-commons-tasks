# B-flavour tagging at Belle II on the FlavorClass dataset

Version 1.0, 2026-12-23. "Not verified" marks anything we could not confirm. "To be computed" marks a number that no source
gives and that has not been measured. Every number is traced in `sources.md`.

"Our own pre-publication test" always means the same check. A small transformer (2 blocks, width 96, first 10 clusters only) was
trained for 2 epochs on 450,000 validation events and scored on 300,000 test events. It reaches ε ≈ 0.32 and is undertrained. It
shows how the rules behave; it is not a prediction for the reference model, which we have not trained.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `belle2-flavour-tagging` |
| Title | Decide whether the other B meson was a B⁰ or a B̄⁰, on the public Belle II FlavorClass test set |
| Field | flavour physics, CP violation |
| Kind | `classification` |
| Data origin | `released simulation` (Belle II full detector simulation, used as released) |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |
| Version | 1.0, 2026-12-23 |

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
The MD5 values of the test and validation files were confirmed on full downloads.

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

One file per seed, `predictions_seed<k>.parquet`, and the same for the matched reference, `reference_seed<k>.parquet`. Each has
one row per test event:

| Column | Type | Meaning |
|---|---|---|
| `row` | int64 | zero-based position in the test file, 0 to 999,999 |
| `qr` | float64 in [−1, 1] | q·r. Positive means B⁰ (`qrCombined` = 1), negative means B̄⁰. Exactly 0 means "not tagged" |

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

In our own checks, no exact repeat was found within or between the test and validation files (all track and cluster columns), nor between
either file and the training file (leading-track kinematics and summed pT). About 13 test events share their leading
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
| GFlaT / TFlaT | 38.4 / 44.4% | collision data | slides, 2026-03-31 |

The collaboration trained TFlaT on 50 million events (slides), five times the public training set. Its samples and
event selection also differ. The slides say the performance does not depend on the signal decay, which would make a
rough comparison possible, but this has not been tested on FlavorClass.

## 7. Metrics

Notation: N = all test events; t = ±1 the true flavour; q = sign(qr); r = |qr|. An event is tagged if qr ≠ 0.

### 7.1 Main score: signed effective tagging efficiency

Use the seven standard Belle II bins in r:
[0, 0.1), [0.1, 0.25), [0.25, 0.45), [0.45, 0.6), [0.6, 0.725), [0.725, 0.875), **[0.875, 1]**.
Untagged events enter no bin but stay in N. In bin i, with nᵢ tagged events:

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

The checker reports both ε and `eps_public`, an exact copy of the public calculation. Only ε is ranked.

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

"Binomial" means √[x(1 − x)/n]. "Bootstrap" means 1000 resamples of the test events with a fixed seed.

| Metric | Definition | Uncertainty |
|---|---|---|
| ε, `eps_public` | 7.1, 7.2 | formula in 7.1; the public one as coded |
| Tagging fraction | ε_tag = (tagged events)/N | binomial |
| Per bin: fᵢ, wᵢ, Dᵢ | 7.1 | binomial; σ(Dᵢ) = 2σ(wᵢ) |
| Overall wrong-tag fraction w | wrong tags / tagged events | binomial |
| Wrong tags by true flavour | wᵢ(B⁰): true B⁰ tagged B̄⁰; wᵢ(B̄⁰): true B̄⁰ tagged B⁰. Reported separately, per bin and overall | binomial |
| Wrong-tag difference | Δwᵢ = wᵢ(B⁰) − wᵢ(B̄⁰) | the two in quadrature |
| Efficiency by true flavour | εᵢ(B⁰), εᵢ(B̄⁰): share of true B⁰ (B̄⁰) events in bin i | binomial |
| Efficiency asymmetry | μᵢ = [εᵢ(B⁰) − εᵢ(B̄⁰)]/[εᵢ(B⁰) + εᵢ(B̄⁰)] | bootstrap |
| Calibration error | C = Σᵢ fᵢ·abs(⟨r⟩ᵢ − Dᵢ)/ε_tag; also per bin, separately for q = +1 and q = −1 | bootstrap |
| Calibration line | a, b from an unregularised logistic fit logit P(B⁰) = a + b·logit(p), with p clipped as for the log loss; ideal a = 0, b = 1; `null` if the fit does not converge | fit covariance |
| AUC | probability that a random B⁰ has larger qr than a random B̄⁰, ties counting ½ | bootstrap |
| Log loss | −mean[y ln p + (1 − y) ln(1 − p)], y = `qrCombined`, p clipped to [10⁻⁷, 1 − 10⁻⁷] | bootstrap |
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

This section specifies `check.py`. The program is not written yet (section 14).

It refuses a submission, without a score, if:

- a file is unreadable or has the wrong columns;
- a `row` is missing, repeated or out of range;
- a `qr` is not finite or lies outside [−1, 1];
- all `qr` values are equal;
- the manifest lists any file other than the training file as used to fit weights, or any file other than the validation
  file as used for early stopping, model choice or calibration;
- fewer than 3 seeds are given, or the signed statement is missing.

Without at least 3 matched-reference files the metrics are still computed, but no level above L1 is given.

It prints the full metric vector, then each condition of section 9 as pass or fail, and ends with the standard JSON line.
`score` is the mean ε over the submitted seeds, and `milestone` is the highest level whose numerical conditions hold.

Required tests: the vector in 7.2; perfect predictions (ε = 1); all signs inverted (ε = −1, `eps_public` = `null`);
an empty bin; all events untagged except one; constant output (refused); and each refusal above.

## 9. Levels

One ranked quantity: ε. The unit of progress is **equivalent luminosity**, meaning how much more collision data would give
the same statistical precision.

| Level | Relative gain G in ε over the matched reference | Same as this much more data | Statistical error of a CP asymmetry |
|---|---|---|---|
| **L1** | reproduce or exceed the reference (section 10) | – | – |
| **L2** | at least +3% | 3% | 1.5% smaller |
| **L3** | at least +10% | 10% | 4.7% smaller |
| **L4 candidate** | at least +30% | 30% | 12.3% smaller |

For L2 and above, G must reach the threshold as a **one-sided 95% lower bound**, so the measured gain has to be somewhat larger.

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
  architecture is a "recipe improvement". It is recorded but earns no level above L1.

**How the matched reference is trained.** In short: take the public code, train as many networks as the submission used, and
give them at least as much training. For one seed of the submission, let M be its number of networks and B its training budget.

1. Train M networks exactly as in section 10, with early stopping, changing only the seeds.
2. If each has processed at least B/M events, stop here.
3. Otherwise train each again for S = B/(512·M) steps, rounded up, without early stopping or the 200-epoch limit, and with
   `decay_steps` = max(2,000,000, S). For each network keep the weights with the best validation loss from either run.
4. Average the M predicted probabilities. This is one seed of the matched reference.

The submitter runs the matched reference and submits its predictions too. Published reference runs may be reused.

**What shows that it was trained properly.** For every reference network the submitter reports the training and validation
loss after each epoch, the step at which the best weights were taken, and the final validation loss and ε on
the validation and test files. These are compared with the published standard reference (section 10):

- The curves must show that training ended by early stopping, or that all S steps were run.
- The single networks must not lie significantly below the standard reference in ε (the L1 test).

If either check fails, the matched reference is trained again or replaced by published runs with the same M and at least the same
budget. Until then no level above L1 is given. If no standard reference has been published yet, the step 1 networks of the first
submission are checked by the evaluator and become it.

Results that declare outside data, weights or model outputs are listed separately and receive no level.

### Statistical test

Submission (S) and matched reference (R) each have at least 3 seeds, scored on the same test events. One "seed" is one
run of the whole method, including all its networks. For a threshold g (0.03, 0.10 or 0.30):

- d = mean ε_S − (1 + g)·mean ε_R
- σ_d² = σ_stat² + s_S²/n_S + (1 + g)²·s_R²/n_R, where σ_stat is the paired bootstrap error of d (the same resampled
  events for all runs), s the standard deviation over seeds and n the number of seeds
- **passed if d ≥ t₀.₉₅(ν)·σ_d**, with the Welch number of degrees of freedom
  ν = σ_d⁴ / { (s_S²/n_S)²/(n_S − 1) + [(1 + g)²·s_R²/n_R]²/(n_R − 1) }

If s_S = s_R = 0, use t = 1.645. G and its lower bound may be negative.
Student's t is used because few seeds make a Gaussian limit too optimistic. More seeds may be run if all are disclosed.
G = mean ε_S/mean ε_R − 1 is reported with its lower bound, the largest g that passes.

### Conditions for L2 and above

A higher ε must not hide a loss elsewhere. Compared with the matched reference, **all** must hold:

| Quantity | Must hold |
|---|---|
| Log loss | does not rise |
| AUC | falls by no more than 0.001 |
| Calibration error C | at most 0.01, or no larger than the reference's |
| B⁰/B̄⁰ differences | in every bin, abs(Δwᵢ) and abs(μᵢ) grow by no more than 0.01 |
| Strata of section 7.3 | ε in each falls by no more than 1% of its reference value |

Each quantity, including abs(Δwᵢ) and abs(μᵢ), is computed for each seed and then averaged over seeds. A condition fails if
the change exceeds its tolerance and the change itself differs from zero at one-sided 95%, with uncertainties built as above. A bin
in which a quantity is `null` for either side is skipped and named in the report.

The thresholds 3% and 10% and these tolerances are our choices. The 30% threshold is our
definition of a significant advance: the same precision as 30% more collision data.

## 10. Baseline

**No score on the public test file has been published, as far as we could find** (Zenodo record, repository,
Belle II documentation, INSPIRE and web searches, 2026-12-23). The baseline is therefore a method, and
**its value has not been measured**.

| Item | Setting |
|---|---|
| Code | github.com/BenjaminSchwenker/tflat (MIT), commit `e11fa078193fd9b695d179bbf32685bb31b8bbf9` |
| Data | full training file for fitting, validation file for early stopping |
| Configuration | the repository's `config.yaml`, unchanged: 6 transformer blocks, 4 heads, embedding 128, dropout 0.1, AdamW, learning rate 10⁻⁴ with cosine decay to 10⁻⁵ over 2,000,000 steps, weight decay 10⁻⁴, batch 512, at most 200 epochs, patience 20 on validation loss |
| Environment | Python 3.11.9, TensorFlow 2.21.0, Keras 3.14.1 (README) |
| Seeds | at least 3 (1, 2, 3, …). **Our one change:** call `keras.utils.set_random_seed(seed)` before the model is built. The configuration has `seed: null`, and the public trainer never uses it |
| Output | `qr = 2·model(x) − 1` in float64 on the test file, scored with section 7 |

| Quantity | Value |
|---|---|
| ε and all accuracy metrics | to be computed by this procedure |
| Parameters | 2,302,741, of which 2,301,131 trainable (our count from `model.py`; the slides say about 2 million) |
| MACs per event | about 73.6 million for a full event; 23.6 million on average with padding skipped, because an event has 10.4 of 31 real tokens on average (counted in 300,000 test events; our count of dense and attention products from `model.py`) |
| Latency, throughput | to be computed by this procedure |
| Training cost | about 1 day on one NVIDIA A100 per run (README) |

GPU training may not be bit-reproducible even with fixed seeds, so the weights of the first accepted L1 runs are published
with their hashes, training curves and scores, and become the common (standard) reference. A later result reaches L1 if its
mean ε is not significantly below the common reference: with g = 0 in the test of section 9, d ≥ −t₀.₉₅(ν)·σ_d. A result that is better than the reference but does not
reach L2 is therefore L1, and its gain G is published. If a rerun of the unchanged section 10 method lies significantly
above the common reference, it is still L1, but the cause is looked for before either value is reused.

The first L1 submission should also run one seed with twice the number of steps that this seed took before early stopping,
using the rule for S in section 9. If ε rises by more than 0.3% (relative), the longer
schedule becomes the reference.

**Simple reference:** logistic regression on the 395 inputs, to be computed. **Freeze date:** 2026-12-23. TFlaT weights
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

| `verification` | What is done | Label |
|---|---|---|
| 0 | `check.py` is run on the predictions | Self-reported |
| 1 | inference is rerun from the submitted weights, without the label and index columns | Inference-verified |
| 2 | the evaluator retrains from the submitted code with new seeds; the levels are then judged on those runs | Reproduced |

The evaluator may ask for either rerun before announcing a record. These numbers describe checking and are separate from
levels L1–L4.

## 13. Limits of the task

- Accuracy may be limited more by the number of public events than by the model.
- The size of the seed spread is unknown for TFlaT. In our own pre-publication test, 5 seeds of the small
  network scattered by 0.43% of ε. With 3 + 3 such seeds, a measured gain of about 3.8% would be needed to pass L2.
- The sample is simulation only, and we found no published information limit.

## 14. Not yet available

- **Checker:** `check.py` is specified in section 8 but not written.
- **Split check:** `split_check.py` is not written. It should confirm the event counts, search for identical rows within and
  between the files, and fail when one test row is planted in the training file.
- **SHA-256:** not yet recorded. MD5 values are in section 3.
- **Reference value:** the score of the section 10 method has not been measured.
- **Seed spread:** not known for the reference method.

## 15. References

- FlavorClass dataset: doi:10.5281/zenodo.19632131
- TFlaT code: github.com/BenjaminSchwenker/tflat; documentation: training.belle2.org/analysis/doc/TransformerFlavorTagger.html
- Belle II, tagging definitions and first results: arXiv:2110.00790, Eur. Phys. J. C (2022), doi:10.1140/epjc/s10052-022-10180-9
- Belle II, GFlaT: arXiv:2402.17260, Phys. Rev. D 110, 012001 (2024); proceedings arXiv:2501.17631
- TFlaT abstract: agenda.linearcollider.org/event/10594/contributions/57307
- TFlaT slides: indico.cern.ch/event/1658909/contributions/7005457
