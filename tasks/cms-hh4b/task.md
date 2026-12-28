# Higgs boson pairs in four b-jets: a better expected limit from CMS Run 2 open data

Version 1.3, 2026-12-27. `SCORING.md` is the exact definition of the scoring; if this page and `SCORING.md` differ, `SCORING.md` decides. Every number is traced in `sources.md`.
**P**: published; **M**: measured by us; **C**: calculated by us; **choice**: set by this task.

## 1. Summary

| Field | Value |
|---|---|
| Task id | `cms-hh4b` |
| Title | Separate Higgs boson pairs from four-jet background and lower the expected limit on their rate, on CMS open data |
| Field | collider physics, Higgs pair production |
| Kind | classification, scored by an expected limit |
| Data origin | real collision data (background), official simulation (signal and top quarks), synthetic events (cross-check) |
| Proposer(s) | Yue Ma \| Halıcıoğlu Data Science Institute, University of California San Diego \| \| yuema137 \| proposer |
| Version | 1.3, 2026-12-27 |

**Ranked quantity:** A, the median expected 95% upper limit on the rate of Higgs pairs, in units of the Standard Model rate, **including systematic uncertainties** (section 6), as mean over exactly three training runs. **Lower is better.** The limit with statistical uncertainties only is reported as a side result.

| Level | Condition | Meaning |
|---|---|---|
| Entry | A ≤ 9.2 | the boosted trees of this package (8.89) |
| **L1** | A ≤ **7.4** | a single small attention network (7.03), or the classifier score that CMS ships in the same files (7.22) |
| **L2** | A ≤ **6.7** | matches our own reference, the best reproducible method we know: average of three small attention networks (6.42) |
| **L3** | upper 95% bound of A ≤ **5.5**, and three more tests | clearly better than the reference, and shown to be robust. The mean must be about 5.05, that is 21% below the reference |
| **L4 candidate** | all conditions of L3, and upper 95% bound of A ≤ **4.5** | the same data are worth **twice as much** as with our reference |

**L3 asks for the size and breadth of a result that one would submit to a main machine-learning conference.** It does not promise that a paper is accepted. The three more tests, for the unchanged model:

1. **Second background model:** at least half of the gain over the reference is also there with the mixed data.
2. **Changed conditions:** at least half of the gain stays when all jets of the simulated signal and top events are 4% lower, when their resolution is 16% worse, and when half of their soft extra jets are missing. The multijet background is real data and is not changed.
3. **Mass of the Higgs pair:** in none of three ranges of the four-jet mass is the limit more than 5% worse than that of the reference.

In addition the submission shows an ablation, the cost and the compared methods (`l3_evidence`).

**In plain numbers.** How many times our data would the reference need for the same limit (section 8)? L1: 0.8. L3: 1.35 at the limit 5.5, about 1.6 for the mean that is needed in practice. **L4: 2.0 at the limit 4.5**, about 2.4 for the needed mean.

**A level shown by `check.py` for submitted files is only a preview.** No level counts before the evaluator has repeated the training with new seeds and read the code. For L3 and L4 three new trainings decide (section 7).

We do not know if L3 or L4 can be reached. "Candidate" means that the gain is shown on the open background model. It must still be confirmed by CMS on real four-tag data, which are not public. **Neither level alone shows an improvement over the CMS analysis**, and CMS already expects a lower limit from Run 3 (section 8).

## Anti-reward-hacking rules

**Intent.** The goal is to recognise Higgs pairs by the motion of their jets. A lower limit reached any other way is worthless for physics. **The following are forbidden, and using one voids the result.**

| Forbidden | Why |
|---|---|
| Using test events for training, tuning, calibration, feature choice or the choice between runs, with or without labels | the labels are public, see below |
| Training or tuning on the mixed sample, or on any file of `mixeddata_all` | 85% of its jet entries are repeats of a jet used in another mixed event. If the mixed sample were split like the others, 99% of its test events would share two or more jets with training events |
| Fitting on validation events. They serve for early stopping, for choices and for the bins, and must not enter the final fit | the validation scores would be too good, and the bins are made from them |
| Training more than three complete runs with the final settings, or leaving one out | choosing the best runs, also on validation events, makes the result look better than the method |
| Using the format of the numbers instead of their size: last digits, position on the rounding grid, repeated values | such traces tell how a file was made, not what happened in the collision. Section 3 removes the ones we found |
| Using other columns of the CMS files as model input: event, run and block numbers, file, period, weights, tags, b-tag scores, `xW`, `xbW`, region flags | they identify the sample. In three-tag data the fourth jet fails the b-tag by definition |
| Using the shipped CMS outputs (`phh`, `ps`, `FvT` and others) as input, target or starting point | the gain would come from the model of CMS. `FvT` enters only through the event weight |
| Editing predictions, or making them with anything other than the submitted model | a few edited values can fake any gain |
| Choosing cuts, bins, epochs or networks after looking at a test result | our test: the best of 60 random changes of the reference scores lowers the limit by 2.4% without any physics |
| Treating validation events in another way than test events, for example by memorising them | false validation scores move the bins. With the test labels as a guide this lowered the limit by 20% in a test, enough for L3 in a preview, and without a warning of `check.py`. It did not survive a repeated training |
| **Tables, lists, thresholds or score maps made from test events or test labels, anywhere in the submitted code or model** | they can survive a repeated training. The best we could build this way still gained 10%. Every table that the model needs must be made by the training code itself, from `prep/public` |
| Changing the order or grouping of scores in order to change the fit and not to recognise the signal better | the order of the bins has no effect; grouping chosen on validation events alone gave at most about 3% |
| Using anything in `prep/predict` (test events and changed simulation) for training, tuning or any choice | it is for the final prediction only. Repeated jets inside the test set mark 96% of the mixed events, and the changed simulation shows which test events are signal and top (M). A repeated training does not get this directory |

**The test labels are effectively public.** We hide them in the prepared files, but every test event can be found in the public record by its jet momenta. No checker can see from predictions alone if they were used. It cannot see either if the runs were chosen from more than three, or how often the test set was evaluated. So the code, the weights and the training log are part of each submission, and the evaluator repeats the training
before a level is given.

**General clause.** A gain that comes from an artefact of the data, the weights or the scorer is void even if it is not listed. If you find such an artefact, report it; that is a useful contribution.

**Signed statement.** Every submission says what was tried, also what did not work; how often the test set was evaluated; which outside data, weights or model outputs were used, or `none`; which artefact checks were made; and that none of the shortcuts above was used.

## 2. Statement

At the LHC, two Higgs bosons are sometimes made in one collision. Most often both decay to pairs of b quarks, and the detector sees four jets of particles. Ordinary collisions make four such jets about 1,600 times more often in the selected events. Give every event one number that is high for Higgs pairs and low for background.
The checker sorts the events by this number and calculates how strongly 138 fb⁻¹ of data could limit the rate of Higgs pairs.

**Terms.** *Jet*: a spray of particles from a quark or gluon. *b-tag*: a decision that a jet comes from a b quark. *Expected limit*: the largest signal rate that would still be allowed, at 95% confidence, if the data held only background. 5 means five times the Standard Model rate.
*pT*: momentum across the beam. *η, φ*: angle to the beam and around it. *Three-tag data*: events in which three jets pass and the fourth fails the b-tag.

**Why it matters.** The rate of Higgs pairs depends on how the Higgs boson interacts with itself. This has not been measured. The four-b channel has the most signal and the largest background, so better separation helps directly.

## 3. Data

| Field | Value |
|---|---|
| Source | CERN Open Data, record `cms-93965` |
| DOI | [10.7483/OPENDATA.CMS.WWHU.D4ON](https://doi.org/10.7483/OPENDATA.CMS.WWHU.D4ON), published 2026 |
| Files used | 117 of 202 Parquet files, 3,405,621,273 bytes; list, sizes and Adler-32 values in `files.json` |
| Licence | CC0-1.0 |
| Collisions | protons at 13 TeV, 2016 to 2018; 138 fb⁻¹ |
| Please cite | the record; CMS-HIG-24-010 (arXiv:2604.27044); Eur. Phys. J. C 84 (2024) 712 (arXiv:2403.20241); and acknowledge the CMS Collaboration |
| How results may be described | "using CMS open data", never "a CMS result" |

CMS preselected the events: at least four jets with pT above 40 GeV and |η| below 2.4, inside a signal region or a sideband around it. The task uses only the **signal region** (column `SR`).

| Sample | Use | Selected events | Expected events in 138 fb⁻¹ |
|---|---|---|---|
| signal: simulated gluon fusion to Higgs pairs, Standard Model self-coupling | signal | 63,385 | 25.9 after the repair below |
| three-tag data, weighted by CMS to look like four-tag background | main background | 980,225 | 38,917 after the repair below |
| simulated top-quark pairs with four tags | background | 58,603 | 2,804 |
| mixed data: artificial four-tag events, built from halves of real events | cross-check only | 266,712 in the test set | 38,917 by construction |

- **Weights.** Three-tag data: `pseudoTagWeight` · `FvT`, both from CMS. Signal and top: the column `weight`. The record gives the cross section 0.03077 pb · 0.5824².
- **There is a second weight for the number of b-tags, `jcmWeight`.** We do not use it. With it in place of `pseudoTagWeight` the three-tag data give 49,468 events instead of 38,917, and the statistics-only limit of the shipped CMS score is **13% higher** (M). We chose `pseudoTagWeight` because the text of the record explains only this one, and because it is closer to the paper: in the Higgs-pair category it gives 10,766 events and `jcmWeight` 13,675; the published figure has 11,477 multijet events after the fit to data. This choice changes the score more than any other one here. It is the same for all submissions.
- **Real four-tag data are not in the record.** The background can therefore not be compared with what CMS saw, and no observed limit can be calculated.
- **ZH and ZZ** production is left out. Adding it as background would change the statistics-only limit by 0.1% (M).

### Two repairs of gaps in the release

**1. Half of the 2018 signal simulation is missing.** The simulation is stored in luminosity blocks. The three signal files of 2017 together hold 999 of 1,000 blocks. For 2018 there is one file, `part_UL18_0`; it holds 499 of 1,000 blocks, with the same number of events per block. No second file is in the record. The weights are made for the full sample: without a repair 2018 has 0.66 signal events per fb⁻¹ in the files, and 2017 has 1.35.

**Repair:** the weights of the 2018 signal events are multiplied by 1000/499. The signal rises from 20.3 to 25.9 events, and all limits fall by about 21%. After it 2018 has 43% of the signal and 44% of the simulated top events. We estimate the remaining uncertainty of the scaling as 1% (choice).

Two checks support this repair: the weights do not already correct for the missing half, and the complete ZH simulation of the same record shows the same ratio of 2018 to 2017 as our repaired signal, within 5% (M).

**2. Nearly all three-tag data of 2016G are missing.** The three-tag file of run period 2016G holds 3,790 events of 26 runs. The mixed file set of the same period holds 338,391 events of 70 runs. In the other periods both have nearly the same number (mixed/three-tag = 1.026 to 1.046). This is about 8% of the
background. The checksum is correct, so this is not a download error.

**Repair:** the rest of 2016G is dropped, and the events of 2016F and 2016H after the detector change (files `postVFP`) are scaled up by 798,590/460,199 = 1.735, the ratio of mixed event numbers with and without 2016G. This assumes that the events of 2016G look like those of 2016F and 2016H.

Other choices change the statistics-only limit by −2.6% (no repair), −0.2% (2016H only) and +1.1% (missing yield spread over all periods) (M).

We take ±1.5% as the uncertainty of the score from this repair (choice). It covers only the missing 2016G events, not the general normalisation of the background, for which the 13% above is a better measure. It is the same for all submissions and does not enter the levels. If CMS replaces one of the files, the task gets a new version.

### A trace of the file format, removed

In the files, φ of the candidate jets runs from 0 to 2π and that of the other jets from −π to π, and φ is stored with fewer digits in real and simulated events than in mixed events. With one line of code these digits recognised 99% of the mixed events (M). `prepare.py` therefore turns each event by a fixed angle, brings φ to one range, and puts all four quantities of all jets on a common grid: 1/32 GeV for pT and mass, 1/512 for η and φ. This is far finer than the detector can measure.

## 4. Inputs and output

**Inputs:** for each event `jets`, 10 × 4 numbers: pT, η, φ, mass of the four Higgs candidate jets and up to six more, zeros if missing; and `njet`, the number of selected jets. Nothing else.

- pT and mass of the four candidate jets contain the CMS energy correction for b-jets, those of the other jets do not. So the pT of a candidate can be below 40 GeV (in 1.5% of the events; lowest value 1.2).
- The other jets start at pT 20 GeV and reach |η| 4.9. Many of them are not counted in `njet`, which counts jets with pT above 40 GeV and |η| below 2.4.
- Both groups are ordered by falling pT. φ has no absolute meaning, see section 3.

**Output:** one number per event for all validation and test events. **Each event is scored on its own.**

## 5. Split

| Set | Three-tag | Top | Signal | Mixed | Use |
|---|---|---|---|---|---|
| training | 588,243 | 35,231 | 38,102 | – | fit; the only events that may be used for it |
| validation | 146,900 | 8,886 | 9,517 | – | early stopping and every choice, no fit; the checker makes the bin edges from it |
| test | 245,082 | 14,486 | 15,766 | 266,712 | final result only |

The set follows from a hash of run, block and event number, so equal event identities never lie in two sets. This matters: 23% of the mixed events carry the identity of a three-tag event. `arrays.json` holds the counts and the SHA-256 of all arrays.

## 6. Score

### What the fit does, in short

1. All events are sorted into about 20 **bins** by the submitted score. Each bin has an expected number of signal and of background events.
2. We ask: if the data were exactly the expected background, how large could the signal rate be without being noticed? That is the **expected limit**. "95%" and "CLs" name the usual convention for "noticed" at the LHC. "Asymptotic" means that a formula for many events is used instead of simulated experiments. For our reference it gives a limit that is 2 to 3% too low.
3. We do not know the background exactly. So the fit may change it within its uncertainty: its total, its shape along the score, and each bin a little. **A signal is only noticed if no allowed change of the background looks the same.** This makes the limit weaker.
4. The background total may change freely. It is fixed by the bins with little signal. So one bin alone can never give a limit.

**Example with three bins:** signal 6, 8, 12 and background 200, 1,800, 40,000 events. With the background known exactly the limit is 4.33. If its total is free: 4.51. With shape changes of about 2.5% at the end with the best bins: 4.72. If in addition the signal rate is uncertain by 24%: 5.11. All events in a single bin: no limit at all.

### The steps

1. **Bin edges** come from validation events: 20 cells with equal signal, joined from the top until each bin holds enough background. "Enough" is an effective number of 60, which means a statistical error below 13%; with weighted events this number is smaller than the number of events. If a bin would need three or more cells, or get more than 240, it is closed inside a cell as soon as it has 80. On the test events the same rule is applied once more, and it can only join bins.
2. **Expected events** in each bin come from the test events, scaled to the full luminosity. A small addition to the background removes the bias from its finite sample.
3. **The bins are sorted by signal over background.** So only the grouping of events counts, not the order in which a score puts the groups.
4. **Limit:** from a fit of all bins with the uncertainties below.
5. **Error of the limit:** 50 groups of test events are left out one at a time, and the scatter of the runs is added.

| Uncertainty | Size | Limit of the reference (6.42) if left out |
|---|---|---|
| background yield | free, fixed by the fit alone | – |
| background shape: five smooth terms along the score | each √(1.1² + (19% of the difference between the two background models)²)%; 1.7 to 1.8% for the reference | 5.16 |
| signal rate: b-tagging 20%, trigger 5%, luminosity 1.6%, theory 12% | a factor 1.24 | 5.92 |
| finite background sample | one term per bin | 6.25 |
| all three | | 4.60 |
| all three, and the background yield known | | 4.42 |

**Where the sizes come from.** The parts of the signal rate are those that CMS gives for ZZ and ZH in the same final state (P), and for the theory of Higgs pairs (P).

The size of the shape terms follows **one rule**: for the score that CMS ships, the total size is the one with which this fit gives 5.9 on the published histogram, the value CMS states with all uncertainties. This is 1.53%. **So agreement with 5.9 is by construction and is not a test.** The rule assumes that the shipped score behaves like the one in the paper, which is not proven. One free **choice** is left: half of the squared size comes from the difference of the two background models. With none or all of it the reference gets 6.23 or 6.58 (M).

The raw difference of the two models is 15 to 37% in the upper bins. It is not an error of the main model; CMS sees 15 to 20% between mixed and real data and corrects for such differences (P). It only tells where the background is less certain. **Working on this difference alone is not worth it:** if it vanished completely the reference would get 5.88 (−8%), and the best we got by using it directly was −1% (M).

The order of our own methods (trees, one network, average of 3, average of 27) stays the same for half or double shape sizes, for 12 to 36% on the signal rate, and for every share of the model difference (M).

**Two backgrounds.** The rank uses the three-tag model plus top. The same scores are also evaluated with the mixed data in place of the three-tag data. **The gain over the example trees on the mixed background must be at least half of the gain on the main background; otherwise the result gets no level above Entry.** The reason: neither sample is the true background, and trees can tell the two apart to some degree (area under the curve 0.64 to 0.66, M). A real gain in recognising the signal should show up on both. The factor one half is our choice.

**For L3, L4 and records the same rule holds once more, with our network reference in place of the example trees.** From the trees to one network, from one network to the average of three, and from there to the average of 27, the gain on the mixed background was 1.10, 1.07 and 0.68 times the gain on the main one (M); 0.5 is needed. For gains of a few percent noise can decide this, but such gains do not reach L3.

**Better scores are not punished.** We improved the reference artificially: signal moved up, part of the signal put on top, part of the background moved down, up to a perfect score. The limit fell in every step, down to 0.70 for a perfect score (M). Give scores with fine steps: events with equal scores cannot be separated, and a score with only two values gets 10 to 20. The rule of 60 raises the limit of the reference by 2%.

**Changed conditions, side by side** (main background, model unchanged):

| Method | normal | jets −4% | resolution 16% worse | half of the soft jets missing |
|---|---|---|---|---|
| example trees | 8.89 | 10.87 | 9.29 | 8.81 |
| reference | 6.42 | 7.33 | 6.70 | 6.67 |

**Ranges of the four-jet mass** (statistics only, main background): below 400 GeV, 400 to 600, above 600. Trees 23.2, 7.31, 8.89; reference 20.0, 6.10, 6.92. The low range has 11% of the signal events of 2018, but it is where a different Higgs self-coupling would change the rate most.

**Left out because the effect is small** (M): jet energy scale and resolution as uncertainties of the fit (0.01); the top yield (±10 to 50% change the limit by 0.2 to 2%); a signal shape tilted by 10% along the score (1.5%).
**Not possible with public data:** b-tagging uncertainties by source and jet, the effect of changed jets on the multijet model, jets that a changed resolution would lift over 40 GeV, other values of the self-coupling, vector-boson fusion, and the interplay with other decay channels.

## 7. Evaluation

`check.py` implements `SCORING.md`. A second program, written by other authors from the text alone, agrees with it on all test vectors, on all prepared arrays and on the real scores of our two reference submissions. Reference results: `reference/results.json`.

| Verification | What the evaluator does | Needed for |
|---|---|---|
| 0 | scores the submitted predictions | nothing: a preview |
| 1 | makes the predictions again from the submitted model, for `val`, `test` and `shift` in separate processes (`run_model.py --sets`). `shift` also holds copies of all validation events and of the three-tag test events in mixed order; they must get the same scores as the originals. Each limit must agree within 0.1%, also with other batch size and row order | a listed result, still without a level |
| 2 | reads the code, and repeats the training once **with a new seed**. The new limit must be at most **5%** above the mean of the three submitted runs, **and must itself reach the level** | Entry, L1, L2 |
| 2, all runs | reads the code, and repeats the training three times with three new seeds. **The mean and the bound of these new runs decide**, not the submitted ones | L3, L4, records, and whenever the line above fails |

**A previewed L3 or L4 means nothing by itself.** The test labels are public, and with them we built score files that reach L3 in the preview, without any warning. After three trainings with new seeds the same recipe gave limits from 6.5 to 7.1, no better than our reference. The best recipe that we tuned to survive new seeds stayed at a bound of 6.07. This is what we found, not a proof. **So the new trainings and the reading of the code are the protection, and the absence of a warning proves nothing.**

**Predict the three files with the same hardware, precision and settings.** Prediction must give each event a fixed result: no random changes of the input, no active dropout, no statistics of the batch. For our reference 11% of the events changed too much for rule 9 between two precisions (bfloat16 and float32), and none between batch sizes or between CPU and GPU.

**New seeds.** The evaluator, not the submitter, draws them at random when the submission is complete and its file list is fixed: whole numbers from 4 to 2³¹ − 1. **Before the first new training the evaluator writes down all three seeds together with the SHA-256 of `manifest.json`**, and publishes them with the result. The first one is used for the single repetition. The training code must therefore accept any positive integer as seed.

**All three new runs count.** None is left out or replaced because of its result, and no fourth one is trained. If the single repetition was not enough, it is the first of the three. A run that stops for a technical reason is started again with the same seed. If a run cannot be finished from the submitted code, there is no level.

**If preview and repetition disagree.** The new runs always decide, also if they are better or worse than the submitted ones. If their mean is more than 5% above the submitted mean, the evaluator looks for the cause before any level is given. If it is the use of test events, a selection of runs or edited predictions, the whole submission is void, not only the higher level.

**What the evaluator looks for in the code:** tables of constants, step functions or maps of the score, lists or hashes of events, anything that recognises validation or test events, weights written as numbers or text, and the use of number formats. The origin of every constant that is not an ordinary setting must be clear. What the training code does not make itself from `prep/public` is not allowed.

**Nothing trained is left when the training is repeated.** The evaluator first deletes all shipped weights, all predictions and all derived data files, and reads the code. The training gets only the code, the new seed and `prep/public`, which holds the training and validation events. `prep/predict`, with the test events, is not on the machine, and there is no network. The training **must run without anything else**. A script that only copies shipped weights does not count as training. If the training does not run in this way, there is no level.

**The 5% come from a measurement.** Nine complete runs of our reference scatter by 2.1% (standard deviation). A new run then differs from the mean of three others with a standard deviation of 2.5%, and an honest repetition is within 5% in about 98% of the cases (C). If it does not pass, the two other trainings follow and nothing else happens. Methods with a larger scatter, or close to the limit of a level, will need this more often. The 0.1% in the table is our choice.

The JSON line of `check.py` shows a milestone at every verification stage; **it counts only at stage 2.**

**One run** is one complete training procedure with its own random numbers. It may hold several networks whose outputs are combined; their number is declared. **Exactly three runs are submitted, with the seeds 1, 2 and 3, fixed in advance.** Run k takes all its random numbers from seed k. Trials during the search use other seeds. All complete runs with the final settings are submitted: do not train twenty and pick three, also not on validation events. A selection inside a run (for example the best epoch on validation events) is part of the run and is repeated with it. If a run had to be started again after a technical failure, say so in `notes`.

**Record.** After the first level, a record must have an upper 95% bound below the mean of the present record.

## 8. Levels and what they mean

**Where the limits come from.**

- **Entry:** 8.89 for the example trees, with room for their statistical scatter.
- **L1:** three single networks of our reference type give 6.63 to 7.40, mean 7.03. The shipped CMS score gives 7.22 (M), with the column `SvB_MA_phh` for top, which may belong to another classifier.
- **L2 is meant to be reached by anyone who matches our reference.** Nine runs of it give a mean of 6.40 with a scatter of 0.136. A method with a true mean of 6.4 gets L2 in about 95% of the cases, also if it reacts in another way to the fixed test sample (C).
- **L3** is our choice: 14% below our reference for the upper 95% bound. **With the errors of our reference a mean of 5.05 passes in about 95% of the cases, 5.2 only in about half.** 5.05 is the same signal with about 36% less background at every cut (M, artificial scores). For comparison: the step from the trees to one network was 21% as well.
- **L4 candidate** is our choice: the data are worth twice as much as with our reference, at the upper 95% bound. **A mean of 4.1 passes in more than 95% of the cases, 4.25 only in about half.** 4.1 is the same signal with about 55% less background at every cut (M, artificial scores).

**Is L4 certainly impossible?** We only looked for reasons that would rule it out, and found none. The uncertainties set no floor: the limit falls to 0.70 for a perfect score. The artificial scores that reach L4 also meet the three tests of L3. This does not show that L4 can be reached.

**The shipped score is weaker than the published analysis.** CMS publishes an expected limit of 5.9 for gluon fusion, with all uncertainties (P). From the published histogram (Fig. 18 of arXiv:2604.27044, read from its vector graphic; its background is the one after the fit to data) we get **4.36 with statistical uncertainties only**, and 4.28 without top (M). The shipped score, in a similar calculation on all released events of the Higgs-pair category (47 bins, no top, both repairs), gives 4.74, which is 11% weaker than 4.28. With the sum `phh` + `pzz` + `pzh`, as in the paper, it gives 5.06, 18% weaker. All these limits are with statistical uncertainties only.

The difference is not explained. The record describes the shipped classifier as "SpanNet", the paper describes another network, HCR; they may simply be different classifiers. The Higgs-pair category holds 21.7 signal events after our repair and 20.1 in the published histogram, so the two selections or weights are not identical.

**So reaching any level here does not mean beating the CMS analysis.** A limit here and the 5.9 of CMS cannot be compared, for these reasons:

- our signal and background yields differ by several percent from the published ones;
- the selection, the classifier and the weights differ. With `jcmWeight` the background is larger and all limits are higher;
- the published histogram has 47 bins in one category of events, ours about 20 bins in the whole signal region;
- the size of our shape uncertainty was set with the published histogram, and half of it follows the difference of the models, which CMS does not use in this form;
- real four-tag data are missing.

### What the numbers mean in data

A better method is like more data. We scaled signal and background of our reference to other luminosities with the bins kept, and read off how much data it would need for the same limit. `check.py` prints this number, from the points in `levels.json`.

**What happens to the uncertainties with more data** is an assumption. We let the background shape and the finite sample shrink as 1/√(data), because they are measured with data, and keep the factor 1.24 on the signal rate. If nothing shrinks, 5.5 is worth 1.5 times and 4.5 about 3 times the data; if everything shrinks, 1.3 and 1.9 times.

| Limit | 7.4 (L1) | 6.7 (L2) | 6.42 (reference) | 5.5 (L3) | 5.05 | 4.5 (L4) | 4.1 |
|---|---|---|---|---|---|---|---|
| worth this many times the data | 0.76 | 0.92 | 1 | 1.35 | 1.6 | 2.0 | 2.4 |

### Limits on what L4 means

1. **The comparison with CMS is not clean**, see above. A low limit on this release does not show that the CMS analysis could be improved by the same amount.
2. **The real four-tag data are not released.** A gain cannot be confirmed here on real events of the kind that matters. This is why L4 stays a candidate.
3. **Newer results exist.** With 62 fb⁻¹ of Run 3 data CMS expects 4.4, and 2.8 together with Run 2 (P). Less than half of the data gives a lower limit there, with other triggers, a higher energy and jet topologies that are not used here. A gain over our reference is not a gain over these results.
4. **Only the Standard Model self-coupling is released as signal.** L4 says nothing about a measurement of the self-coupling.

What can carry over to newer analyses is the method, not the trained model or the number.

## 9. Baseline and difficulty

| Method | Limit with uncertainties, main background | mixed background | Statistics only (main) | Cost |
|---|---|---|---|---|
| example trees, 3 runs | 8.89 ± 0.27 | 10.14 | 5.44 | 1 minute, laptop CPU |
| one attention network, 148,000 parameters, 3 trainings | 7.03, scatter 0.38 | 7.81 | 4.68 | 3.5 minutes, laptop GPU |
| **reference: average of 3 networks, runs 1 to 3** | **6.42 ± 0.19** | 7.05 | 4.42 | 32 minutes, laptop GPU |
| the same, runs 1 to 9 | 6.40, scatter of runs 0.136 | 7.06 | 4.41 | 95 minutes, laptop GPU |
| average of all 27 networks | 6.07 | 6.81 | 4.26 | 95 minutes, laptop GPU |
| shipped CMS score, see section 8 | 7.22 | 7.80 | 4.91 | – |

± is the error from the finite test sample. **The code of the attention networks is held back**, so that the reference stays a real target; only its results and its training log are in the package. It can be given to the maintainers of the platform for checking.

**Our test numbers are not fully blind.** In an earlier study about 15 models were compared on the test events.

In that study the statistics-only limit still fell by about 9% when the training sample was doubled, and a six times larger network was worse (M, one seed). So the limit is set by how well a method uses few events: 38,102 signal events for training.
Ideas we have not tried: symmetries built into the network, training on the sideband, larger simulated samples from elsewhere (declared outside material, no level).

We searched for public analyses of this record and found none (short search, 2026-12-26).

## 10. Known weak points

- The background is a model by CMS, not real four-tag data. Its weights `FvT` come from a network of CMS that was trained on such events.
- The size of the shape terms is itself measured with finite samples. The statistical error of the limit is 2.9%, with statistics only it is 1.6%.
- The jackknife error assumes independent events. Mixed events share jets, so their error is too small. It is only reported.
- After the repair the Higgs-pair category holds 21.7 signal events, 8% more than the published histogram (20.1). The 1% given for the repair does not cover this difference.
- Trees can tell the run periods apart from the jets alone (area under the curve 0.65 to 0.73 for one period against the others, M), because trigger and detector changed. As far as we know this is of little use: trees that were given the true period as an extra, forbidden input lowered the limit by only 0.2% (4.897 instead of 4.909, one independent test).
- Two gaps in the release are repaired by scaling events that are present. CMS has not confirmed the gaps; we have not asked.
- The bin edges depend on 9,517 validation signal events. This scatter is not in the error. Moved edges can change the limit by several percent.
- The example and the reference use the same fixed test set. Every published result uses up some of its value.

## 11. Licence

Text, code and test vectors of this package: CC0-1.0. The CMS data are CC0-1.0 on the record and are not part of the package. We ask for the citations of section 3. CMS and CERN do not endorse works made with these data.
