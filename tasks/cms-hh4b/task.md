# Higgs boson pairs in four b-jets: a better expected limit from CMS Run 2 open data

Version 1.2.2, 2026-12-27. `SCORING.md` is the exact definition of the scoring; if this page and `SCORING.md` differ, `SCORING.md` decides. Every number is traced in `sources.md`.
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
| Version | 1.2.2, 2026-12-27 |

**Ranked quantity:** A, the median expected 95% upper limit on the rate of Higgs pairs, in units of the Standard Model rate, with statistical uncertainties only. **Lower is better.** It is the mean over exactly three training runs.

| Level | Condition | Meaning |
|---|---|---|
| Entry | A ≤ 5.5 | the boosted trees of this package (5.44) |
| **L1** | A ≤ **4.9** | equal to the classifier score that CMS ships in the same files |
| **L2** | A ≤ **4.5** | matches our own reference: average of three small attention networks (4.42) |
| **L3** | upper 95% bound of A ≤ **3.8** | a clear step beyond the reference, visible on both backgrounds |
| **L4 candidate** | all conditions of L3, and upper 95% bound of A ≤ **3.1** | the same data are worth about **twice as much** as with our reference |

**In plain numbers** (statistical errors only, explained in section 8):

| Result | A | Worth this much of the data, compared with our reference | Data needed by this channel alone to reach A = 1 |
|---|---|---|---|
| L1 | 4.9 | 0.8 times | about 3,200 fb⁻¹ |
| our reference | 4.42 | 1 | about 2,600 fb⁻¹ |
| L3 | 3.8 | 1.3 times | about 1,900 fb⁻¹ |
| **L4 candidate** | 3.1 | **2.0 times** | about 1,250 fb⁻¹ |

We do not know if L3 or L4 can be reached. "Candidate" means that the gain is shown on the open background model. It must still be confirmed by CMS on real four-tag data with systematic uncertainties, which are not public. **Neither level alone shows an improvement over the CMS analysis.**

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
| Choosing cuts, bins, epochs or networks after looking at a test result | our test: for the example trees, the best of 200 random changes lowers the limit by 2.1% without any physics |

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
- **There is a second weight for the number of b-tags, `jcmWeight`.** We do not use it. With it in place of `pseudoTagWeight` the three-tag data give 49,468 events instead of 38,917, and the limit of the shipped CMS score is **13% higher** (M). We chose `pseudoTagWeight` because the text of the record explains only this one, and because it is closer to the paper: in the Higgs-pair category it gives 10,766 events and `jcmWeight` 13,675; the published figure has 11,477 multijet events. This choice changes the score more than any other one here. It is the same for all submissions.
- **Real four-tag data are not in the record.** The background can therefore not be compared with what CMS saw, and no observed limit can be calculated.
- **ZH and ZZ** production is left out. Adding it as background would change the limit by 0.1% (M).

### Two repairs of gaps in the release

**1. Half of the 2018 signal simulation is missing.** The simulation is stored in luminosity blocks. The three signal files of 2017 together hold 999 of 1,000 blocks. For 2018 there is one file, `part_UL18_0`; it holds 499 of 1,000 blocks, with the same number of events per block. No second file is in the record. The weights are made for the full sample: without a repair 2018 has 0.66 signal events per fb⁻¹ in the files, and 2017 has 1.35.

**Repair:** the weights of the 2018 signal events are multiplied by 1000/499. The signal rises from 20.3 to 25.9 events, and all limits fall by about 21%. After it 2018 has 43% of the signal and 44% of the simulated top events. We estimate the remaining uncertainty of the scaling as 1% (choice).

**Two checks support this repair (M).** First, the weight of a typical event, divided by the luminosity of its year, is the same in 2017 and 2018. So the weights do not already correct for the missing half. Second, the ZH simulation of the same record, which has all its parts, serves as a control. Weighted events per fb⁻¹, 2018 divided by 2017:

| Sample | all events | final selection |
|---|---|---|
| Higgs pairs as released | 0.49 | 0.47 |
| Higgs pairs after the repair | 0.98 | 0.94 |
| ZH | 0.96 | 0.90 |

**2. Nearly all three-tag data of 2016G are missing.** The three-tag file of run period 2016G holds 3,790 events of 26 runs. The mixed file set of the same period holds 338,391 events of 70 runs. In the other periods both have nearly the same number (mixed/three-tag = 1.026 to 1.046). This is about 8% of the
background. The checksum is correct, so this is not a download error.

**Repair:** the rest of 2016G is dropped, and the events of 2016F and 2016H after the detector change (files `postVFP`) are scaled up by 798,590/460,199 = 1.735, the ratio of mixed event numbers with and without 2016G. This assumes that the events of 2016G look like those of 2016F and 2016H.

| Other choice | Change of the limit (M) |
|---|---|
| no repair | −2.6% |
| fill the gap from 2016H only | −0.2% |
| spread the missing yield over all periods | +1.1% |
| gap 20% smaller or larger | −0.5% or +0.5% |

We take ±1.5% as the uncertainty of the score from this repair (choice). It covers only the missing 2016G events, not the general normalisation of the background, for which the 13% above is a better measure. It is the same for all submissions and does not enter the levels. If CMS replaces one of the files, the task gets a new version.

### A trace of the file format, removed

In the files, φ of the candidate jets runs from 0 to 2π and that of the other jets from −π to π, and φ is stored with fewer digits in real and simulated events than in mixed events. With one line of code these digits recognised 99% of the mixed events (M). `prepare.py` therefore turns each event by a fixed angle, brings φ to one range, and puts all four quantities of all jets on a common grid: 1/32 GeV for pT and mass, 1/512 for η and φ. This is far finer than the detector can measure.

We then trained trees on the position of the numbers on the grid alone. They cannot separate three-tag data from top (area under the curve 0.500 ± 0.002) or signal (0.498 ± 0.002). For mixed against three-tag data they reach 0.509 ± 0.001, because mixed jets are repeated and can be recognised; without repeated jets it is 0.501 ± 0.002 (M). Such numbers add nothing to the ordinary motion of the jets.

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
| validation | 146,900 | 8,886 | 9,517 | – | early stopping and every choice, no fit; the checker makes the bins from it |
| test | 245,082 | 14,486 | 15,766 | 266,712 | final result only |

The set follows from a hash of run, block and event number, so equal event identities never lie in two sets. This matters: 23% of the mixed events carry the identity of a three-tag event. `arrays.json` holds the counts and the SHA-256 of all arrays.

## 6. Score

1. **Bins** are made from validation events: 20 cells with equal signal, joined from the top until each bin has an effective number of at least 60 background events. If a bin would need three or more cells, or get more than 240, it is closed inside a cell as soon as it has 80. Test events cannot influence the edges. On the test events the same rule is applied once more, and it can only join bins.
2. **Expected events** in each bin come from the test events, scaled to the full luminosity. A small addition to the background removes the bias from its finite sample.
3. **Limit:** the standard asymptotic formula for the median expected 95% CLs limit, with statistical uncertainties only.
4. **Uncertainty:** 50 groups of test events are left out one at a time, and the scatter of the runs is added.

**Two backgrounds.** The rank uses the three-tag model plus top. The same scores are also evaluated with the mixed data in place of the three-tag data. **The gain over the example trees on the mixed background must be at least half of the gain on the main background; otherwise the result gets no level above Entry.** A model that improves only on the mixed
background gets nothing for it. The reason: neither sample is the true background, and trees can tell the two apart to some degree (area under the curve 0.64 to 0.66, M). A real gain in recognising the signal should show up on both. The factor one half is our choice.

**For L3, L4 and records the same rule holds once more, with our network reference in place of the example trees.** Otherwise a model could use up the gain that the reference already has on the mixed background, and improve only on the three-tag model. Honest models do not suffer from this. From the trees to one network, from one network to the average of three, and from the average of three to that of 27, the gain on the mixed background was 1.11, 0.97 and 0.81 times the gain on the main one (M); 0.5 is needed. At A = 3.67 the rule asks for a mixed limit of at most 4.48; our reference has 4.89. At A = 2.98 it asks for at most 4.09. For gains below about 1% the rule is decided by noise, but such gains reach neither a level above L2 nor a record.

**What the rule of 60 costs.** For our reference it raises the limit by 0.4 to 2.1%. For a much better model it costs more, because its best bin would hold little background. The limit cannot fall below about 0.4 to 0.7, so a nearly perfect classifier does not get its full credit. We accept this, because the data cannot prove an almost empty bin. But a better score is not punished: up to version 1.2.1 a perfect score got 15.5, because all bins were joined into one; now it gets about 0.61 (M). Give scores with fine steps: events with equal scores cannot be separated, so a score of only 0 and 1 still gets 15.5.

**The rule does not block L4.** We improved the scores of our reference artificially, in two ways: by moving the signal up, and by moving a random part of the background down. At A = 3.0 the rule costs 2 to 16%, and 17 or 18 bins remain. We then went on to nearly perfect and perfect scores. Down to A = 1.5 the limit never rose when the scores got better. Below A = 1.2 joining and cutting made it rise by up to 5% in places. For a nearly perfect score the lowest limit depends on the weights of the background events that fill the top bin (0.4 to 0.7), so there it can rise again (M). All this is far below L4.

**Not included:** systematic uncertainties. In the CMS result they matter (section 8). `check.py` also reports the limit with a 5% error in each bin.

## 7. Evaluation

`check.py` implements `SCORING.md`. A second program, written by another author from the text alone, agrees with it on all test vectors, on the prepared arrays and on the real scores of our two reference submissions. Reference results: `reference/results.json`.

| Verification | What the evaluator does | Needed for |
|---|---|---|
| 0 | scores the submitted predictions | a preview |
| 1 | makes the predictions again from the submitted model. Each limit must agree within 0.1%, also with other batch size and row order | a listed result |
| 2 | repeats the training once, from the submitted code, **with a new seed**. The new limit may be at most **3%** above the mean of the three submitted runs | L1, L2 |
| 2, all runs | repeats the training three times with three new seeds. **The mean and the bound of these new runs decide**, not the submitted ones | L3, L4, records, and whenever the line above fails |

**New seeds.** The evaluator chooses them after the submission is complete, and publishes them with the result. They are not 1, 2 or 3. The training code must therefore accept any positive integer as seed. Repeating the old seeds would find nothing: with the same seed on the same machine one of our networks came out identical in every bit, so a seed or a constant chosen as the best of many trials would be reproduced as well.

**Nothing trained is left when the training is repeated.** The evaluator first deletes all shipped weights, all predictions and all derived data files, and looks for numbers hidden in the code. The training gets only the code, the new seed and a fresh `prep/public`, without network, and **must run without anything else**. A script that only copies shipped weights does not count as training. If the training does not run in this way, there is no level.

**The 3% come from a measurement.** Nine complete runs of our reference scatter by 1.4% (standard deviation). A new run then differs from the mean of three others with a standard deviation of 1.6%, and an honest repetition passes in about 95% of the cases (C). If it does not pass, all three are repeated and nothing else happens. Methods with a larger scatter will need this more often.

The evaluator also compares the change with the scatter of the submitted runs. If the new limit is more than five times this scatter away from their mean, all three are repeated too. This finds copies of one run with a little noise; it also stops about 5% of honest submissions, at the same small cost. `check.py --repeat` makes both comparisons. The 0.1% in the table is our choice.

The JSON line of `check.py` shows a milestone at every verification stage; **it counts only at stage 2.** The checker cannot see that an event was used for training. The evaluator reads the code and the log for this, and looks for the use of number formats.

**One run** is one complete training procedure with its own random numbers. It may hold several networks whose outputs are combined; their number is declared. **Exactly three runs are submitted, with the seeds 1, 2 and 3, fixed in advance.** Run k takes all its random numbers from seed k. Trials during the search use other seeds. All complete runs with the final settings are submitted: do not train twenty and pick three, also not on validation events. A selection inside a run (for example the best epoch on validation events) is part of the run and is repeated with it. If a run had to be started again after a technical failure, say so in `notes`.

**Record.** After the first level, a record must have an upper 95% bound below the mean of the present record.

## 8. Levels and what they mean

**Where the limits come from.**

- **Entry:** 5.44 for the example trees, rounded up.
- **L1:** the shipped CMS score (column `phh`) gives 4.83 ± 0.08 without top (M). CMS ships no score for top events, and top raises the limit by 2 to 3% for our own models (M). This gives 4.9 to 5.0 (C); we take 4.9.
- **L2 is meant to be reached by anyone who matches our reference.** Nine runs of it give a mean of 4.41 with a scatter of 0.062. The mean of three new runs lies below 4.5 in about 97% of the cases (C). L2 is 8% below L1.
- **L3** is our choice: 14% below our reference, and it must be reached by the upper 95% bound. With the errors of our reference the mean must be about 3.67. In numbers: the same signal with about one third less background at every cut (M, artificial scores). We do not know if this can be reached.
- **L4 candidate** is our choice: the data are worth twice as much as with our reference. The upper 95% bound must be at most 3.1, so the mean must be about 2.98. In numbers: the same signal with about 60% less background at every cut (M, artificial scores). We do not know if this can be reached.

**The shipped score is weaker than the published analysis, and most of the difference is now understood.** CMS publishes an expected limit of 5.9 with all uncertainties (P). From the published histogram (Fig. 18 of arXiv:2604.27044, read from its vector graphic) we get **4.36 with statistical uncertainties only**, and 4.28 without top (M). The shipped score, in a similar calculation on all released events of the Higgs-pair category (47 bins, no top, both repairs), gives:

| Score | as released, no repair | both repairs | against 4.28 |
|---|---|---|---|
| column `phh` | 5.82 | 4.74 | 11% weaker |
| sum `phh` + `pzz` + `pzh`, as in the paper | 6.21 | 5.06 | 18% weaker |

**A result at L3 or L4 would lie below 4.36. For the reasons given here, this alone would not show an improvement over the CMS analysis.** With `jcmWeight` a mean of 3.67 would be about 4.2, and one of 2.98 about 3.4 (C).

The largest part of the difference was the missing half of the 2018 signal. What remains is not explained. The record describes the shipped classifier as "SpanNet", the paper describes another network, HCR; they may simply be different classifiers. The Higgs-pair category holds 21.7 signal events after our repair and 20.1 in the published histogram, so the two selections or weights are not identical.

**So reaching any level here does not mean beating the CMS analysis.** Our reference (4.42) has almost the same number as the published histogram (4.36), but signal, background and selection differ by several percent, and with `jcmWeight` all numbers here would be about 13% higher.

### What the numbers mean in data

A better method is like more data. With statistical errors only, A falls about as 1/√(luminosity). A method with the limit A is therefore worth about (4.42/A)² times the data that our reference needs for the same limit. `check.py` prints this number.

| Result | A | Worth this much of the data, compared with our reference | Data needed by this channel alone to reach A = 1 |
|---|---|---|---|
| L1 | 4.9 | 0.8 times | about 3,200 fb⁻¹ |
| our reference | 4.42 | 1 | about 2,600 fb⁻¹ |
| L3 | 3.8 | 1.3 times | about 1,900 fb⁻¹ |
| **L4 candidate** | 3.1 | **2.0 times** | about 1,250 fb⁻¹ |

The last column answers this question: how much data would this channel need, with this method and nothing else, to be sensitive to the Standard Model rate itself? **A = 1 means that a rate as large as in the Standard Model could be excluded at 95% confidence if there were no Higgs pairs. It is not a discovery.** For comparison: the task uses 138 fb⁻¹, and the high-luminosity LHC is planned to deliver 3,000 fb⁻¹ to each of the two large experiments, ATLAS and CMS (P, arXiv:2505.03535 and arXiv:2102.06074).

- **How calculated.** We scaled signal and background together in the real limit formula, with the bins kept. The rule 1/√(luminosity) holds within 2% for the third column. For the last column it gives values 3 to 6% too high (3,300, 2,700, 2,000 and 1,300 fb⁻¹), because bins with little background gain faster. The table shows the calculated values. For L1, L3 and L4 they use artificially worsened or improved scores of our reference (M).
- **What is ignored.** Systematic errors, which usually make the real gain smaller; better triggers, detectors and b-tagging; other collision energies; other decay channels and the combination of experiments. The last column is an illustration, not a forecast.

### Limits on what L4 means

1. **The comparison with CMS is not clean**, see above. A limit below 4.36 on this release does not show that the CMS analysis could be improved by the same amount.
2. **The real four-tag data are not released.** A gain cannot be confirmed here on real events of the kind that matters. This is why L4 stays a candidate.
3. **Newer results exist.** With 62 fb⁻¹ of Run 3 data CMS expects 4.4, and 2.8 together with Run 2 (P). A gain over our reference is not a gain over these results.
4. **Only the Standard Model self-coupling is released as signal, and systematic uncertainties are not part of the score.** L4 says nothing about a measurement of the self-coupling.

What can carry over to newer analyses is the method, not the trained model or the number.

## 9. Baseline and difficulty

| Method | Limit, main background | Limit, mixed background | Cost |
|---|---|---|---|
| example trees, 3 runs | 5.44 ± 0.08 | 6.14 | 1 minute, laptop CPU |
| one attention network, 148,000 parameters, 27 trainings | 4.66, scatter 0.12 | 5.16 | 3.5 minutes, laptop GPU |
| **reference: average of 3 networks, runs 1 to 3** | **4.42 ± 0.07** | 4.89 | 32 minutes, laptop GPU |
| the same, runs 1 to 9 | 4.41, scatter of runs 0.062 | 4.90 | 95 minutes, laptop GPU |
| shipped CMS score `phh`, **without top** | 4.83 ± 0.08 | 5.26 | – |

± is the error from the finite test sample. **The code of the attention networks is held back**, so that the reference stays a real target; only its results and its training log are in the package. It can be given to the maintainers of the platform for checking.

**An earlier study gave a better number.** Its average of three such networks reached 5.35 in the units before the repair of the 2018 signal, which corresponds to 4.20 now. That score had no rule of 60 and no bias correction; both together explain 1 to 2%, and the scatter between runs another 1 to 2%. The rest is not explained. In that study about 15 models were compared on the test events. In version 1.0 of this task one setting of the reference (signal events with negative weight are not used in training) was changed after test results had been seen; it lowered the mean by about 1%. So our test numbers are not fully blind. Nothing was changed for version 1.1.

In that study the limit still fell by about 9% when the training sample was doubled, and a six times larger network was worse (M, one seed). So the limit is set by how well a method uses few events: 38,102 signal events for training.
Ideas we have not tried: symmetries built into the network, training on the sideband, larger simulated samples from elsewhere (declared outside material, no level).

We searched for public analyses of this record and found none (short search, 2026-12-26).

## 10. Known weak points

- The background is a model by CMS, not real four-tag data. Its weights `FvT` come from a network of CMS that was trained on such events. The choice between two released weights changes the limit by 13% (section 3).
- The two backgrounds differ in shape by up to about 20%, also after correct normalisation. CMS sees a difference of similar size between mixed and real data (P, read from a plot).
- The jackknife error assumes independent events. Mixed events share jets, so their error is too small. It is only reported.
- After the repair the Higgs-pair category holds 21.7 signal events, 8% more than the published histogram (20.1). The 1% given for the repair does not cover this difference.
- Trees can tell the run periods apart from the jets alone (area under the curve 0.65 to 0.73 for one period against the others, M), because trigger and detector changed. As far as we know this is of little use: trees that were given the true period as an extra, forbidden input lowered the limit by only 0.2% (4.897 instead of 4.909, one independent test).
- Two gaps in the release are repaired by scaling events that are present. CMS has not confirmed the gaps; we have not asked.
- In 9 of 100,000 mixed events the same jet occurs twice, which never happens in the other samples.
- The bin edges depend on 9,517 validation signal events. This scatter is not in the error.
- The example and the reference use the same fixed test set. Every published result uses up some of its value.

## 11. Licence

Text, code and test vectors of this package: CC0-1.0. The CMS data are CC0-1.0 on the record and are not part of the package. We ask for the citations of section 3. CMS and CERN do not endorse works made with these data.
