# Scoring definition of `l1-fpga-trigger`, version 1.0.1

This text is normative. It defines every step from the released files to the verdict. `check.py` is one implementation. All
decisions are made in exact integer or rational arithmetic; no decision may use a floating-point shortcut.

## 1. Constants and level limits

| Name | Value |
|---|---|
| Recorded runs, in this order | `ZB_run396102`, `ZB_run398183` |
| Simulated zero bias | `SingleNeutrino_E-10-gun` |
| Allowed fraction α | 1/10000 for every level. 1/40000 and 3/10000 are reported |
| Jackknife groups | 20 |
| T | 1.7291, exactly 17291/10000 (95 % point of Student's t, 19 degrees of freedom, rounded) |

| Family | Members, in this order |
|---|---|
| T | `GluGluHto2Tau_Par-MH-125`, `VBFHto2Tau_Par-MH-125` |
| Q | `VBFHto2B_Par-MH-125`, `VBFHTo2C_Par-MH-125` |
| B | `SUSYGluGluToBBHToBB_Par-M-120` |
| M | `WtoTauto3Mu` |
| S | `ggH-suep-decay` |
| J | `smj-case-A` |

**All limits.** Every inequality includes equality. "Both" means with the threshold from recorded and from simulated background.

| Level | Quantity (sections 4, 5) | Backgrounds | Seeds | Reference | Limit for one member | Limit for two members |
|---|---|---|---|---|---|---|
| L1 | added ratio ρ | both | the mean over seeds, and also the declared seed alone | best of `HT`, `leading_eg`, `second_muon` | ρ ≥ 0.9 | product of the two ρ ≥ 0.81 |
| L2 | added ratio ρ | both | the mean over seeds, and also the declared seed alone | best of all references | ρ ≥ 0.9 | product of the two ρ ≥ 0.81 |
| L3 | lower bound of the ratio product θ | both | every seed | best of all references | ≥ 1.1 | ≥ 1.21 |
| L3 | lower bound of the gain γ, every member | both | every seed | best of all references | ≥ 0.01 | ≥ 0.01 |
| L4 | lower bound of the ratio product θ | both | every seed | best of all references | ≥ 1.3 | ≥ 1.69 |
| L4 | lower bound of the gain γ, every member | both | every seed | best of all references | ≥ 0.01 | ≥ 0.01 |
| L1 to L3 | number of families that meet all conditions of the level | | | | ≥ 4 of 6 | |
| L4 | number of families other than M that meet all conditions of the level | | | | ≥ 4 of 5 | |
| L1 to L4 | rate transfer | recorded | every seed | | 0.8 to 1.25 | |
| L1 to L4 | run ratio | recorded | every seed | | 0.67 to 1.5 | |
| L1 to L4 | number of different seeds (section 3) | | | | ≥ 3, or exactly 1 for a deterministic method | |
| L1 to L4 | hardware evidence (section 7) | | the declared seed | | passed | |

**Family M does not count for L4**; it counts for L1 to L3, and its ratio is always reported. Even a trigger that keeps every `test` event with at least one Level-1 muon would reach only 1.284 times (recorded) and 1.290 times (simulated background) the best reference, below 1.30, and it would add about 18 % of all recorded zero-bias events where 0.01 % is allowed.

A level also needs all lower levels. The declared seed is the one with hardware evidence. A rule fixes it from the choice part (section 7).

## 2. Input data

**Archives.** `train.tar`, `valid.tar`, `test.tar` of Zenodo record 21787779, with these SHA-256 values:

| File | SHA-256 |
|---|---|
| `train.tar` | `d34fe2ff1116fa880a3e4d247c529515a1f36d84cbcae4481488386f48f850fe` |
| `valid.tar` | `4f06176dd17eb4f901b95a4d9fc2c89698f053dae12fafa7b3cf99ceb4fb188e` |
| `test.tar` | `661f6696eef655cba4945f9a8cc96cbf42543e3e75d441f68e140614438ffe5f` |

Members are
`<kind>/<sample>/<part>/<object>/<file>.parquet`.

**Rows.** The rows of a sample and part are those of its files in ascending byte order of the file name, each file in stored
order. Row i of every object folder is the same event. Rows are numbered from 0. All rows are scored; none is removed.

**Columns.** An event is 150 integers in this order:

| Columns | Content | Bits, type |
|---|---|---|
| 0 to 31 | `muons` slots 0 to 7, each `muonIEt`, `muonIEtaAtVtx`, `muonIPhiAtVtx`, `muonQual` | 9 u, 9 s, 10 u, 4 u |
| 32 to 67 | `jets` slots 0 to 11, each `jetIEt`, `jetIEta`, `jetIPhi` | 11 u, 8 s, 8 u |
| 68 to 103 | `egammas` slots 0 to 11, each `egIEt`, `egIEta`, `egIPhi` | 9 u, 8 s, 8 u |
| 104 to 139 | `taus` slots 0 to 11, each `tauIEt`, `tauIEta`, `tauIPhi` | 9 u, 8 s, 8 u |
| 140, 141 | `ET.Et`, `HT.Et` | 12 u |
| 142 to 149 | `Et`, `phi` of `MET`, `MHT`, `FET`, `FHT` | 12 u, 8 u |

u is unsigned, s is two's complement. Slot k is entry k of the stored list; missing entries are 0 (the *released form*). A null, a
value outside its bit range, a list longer than the number of slots or a sum with other than one value per event is an error.

**Canonical form.** (1) If the Et of `MET`, `MHT`, `FET` or `FHT` is 0, its phi becomes 0. (2) If the first field of an object slot is
0, all fields of that slot become 0. Nothing else changes; saturated codes stay.

**Menu.** V = 1 if any column of the sample's `seeds` folder other than `L1bit` is true, else 0. Recorded data has 178 such
columns and simulation 158. Columns that exist only in data count for recorded events, those that exist only in simulation
count for simulated events; nothing is matched by name. V must equal `L1bit` in every row; if not, the installation is wrong and there is no verdict.

**Value hash.** SHA-256 over the canonical rows in order, each as 150 little-endian signed 16-bit integers, followed by V of all rows,
one byte each (0 or 1). `reference/data_hashes.json` has `full` and `sample`, each `"<part>/<sample>": {rows, menu, sha256}`, where
`menu` is the number of rows with V = 1. `SingleNeutrino` also has `pileup_sha256`: SHA-256 of p (below) of the kept rows, each as a little-endian signed 64-bit integer.
Before any scoring the checker compares the reference file and `data_hashes.json` with `reference/SHA256SUMS`, and the codes, menu decisions and pileup of all data it
uses with `data_hashes.json`. A difference is an error of the installation.

**Sample mode** keeps rows 0, 20, 40, … of each sample and part, renumbered from 0. It never gives a level.

**Pileup** p is `nPV_True` of `SingleNeutrino` test events, an integer.

## 3. Submission

```
manifest.json, statement.md
seed<k>/<part>_<sample>.npy      k is the decimal value of the seed, no leading zeros (`-0` in the manifest is `seed0`)
seed<k>/model.json               or model/predict.py: the integer model (section 3.1)
seed<k>/hardware/                evidence of the declared seed (section 7); its folder core/ holds the RTL
training/                        training code, float model, scripts that made the RTL; not read by the checker
```

Score files needed for each seed: `test_` for both runs, `SingleNeutrino_E-10-gun` and the eight signals; `valid_` for both runs and the eight signals. Together 21 files. Each is a NumPy
file of format 1.0 with one unsigned 16-bit integer per row, in the order of section 2: the bytes `93 4E 55 4D 50 59 01 00`, the header length h in 2 bytes (little-endian), h bytes of ASCII text, then the
n values, 2 bytes each, little-endian, and nothing after them. The text, without blanks and line feeds around it (a tab or a carriage return is refused), is a Python dictionary with exactly the keys `descr`, `fortran_order` and `shape`, each once and in any order, and the values `'<u2'`, `False` and
`(n,)`. Quotes may be `'` or `"`; blanks between the parts (no tabs, no line feeds) and one comma after the last entry are allowed. Nothing else is: a repeated key, `(n)`, `'u2'` or text behind the dictionary is refused. `numpy.save` writes the allowed form for a one-dimensional `uint16` array. Any other dtype is refused. A larger score means "keep". In sample mode the files have the rows of the sample.

An entry of the submission folder whose name begins with `seed` must be `seed<k>` for a listed k; capital letters are different letters. A seed that was trained and not listed must not be hidden: `models_trained` counts it.

`manifest.json` is a JSON object with at least these fields. Other fields are ignored.

| Field | Type | Rule |
|---|---|---|
| `method`, `compute`, `public_material` | string | not blank; write `none` if there is nothing to say |
| `architecture` | string | not blank; architecture, bit widths and top-level hardware configuration, the same for all seeds (section 7) |
| `deterministic` | true or false | true: no random training; then exactly one entry in `seeds` |
| `seeds` | list of integers | not empty, each 0 to 2147483647, all different |
| `test_evaluations` | integer | 1 to 2147483647: how many score sets were compared with labels, menu decisions or thresholds of the test part. Each trained model and each seed counts, and so does each repetition after a change. Three seeds evaluated once are 3 |
| `models_trained` | integer | 0 to 2147483647, and at least the number of `seeds` unless `deterministic` is true |
| `equal_runs_explained` | string, may be absent | needed if two seeds are nearly identical (below). A blank text is accepted in the manifest and counts as no explanation |
| `hardware_seed` | integer, may be absent | the declared seed. It must be the seed that the rule of section 7 gives. Absent: the checker takes that seed |

An integer is written with digits and an optional minus sign only: `true`, `3.0` and `3e0` are not integers; `-0` is 0. null is not allowed in these fields.
A key that occurs twice in one object, at any depth, makes the manifest invalid, and so do the words `NaN` and `Infinity`; keys are compared
after their escapes are resolved. A byte order mark or invalid UTF-8 counts as not JSON. All these rules on JSON hold also for `build.json` and `simulation.json` (section 7).

White space means blank, tab, line feed and carriage return; blank means nothing but white space.

**Statement.** `statement.md` is UTF-8 text with the seven headings of `statement_template.md`: `Method`, `Hardware seed`, `What was tried`, `Artefact checks and results`, `Public material`, `Evaluations of the test part`,
`Signature`. Each occurs once as a line `## <heading>`, with exactly one blank and the same letters; white space behind it is ignored. Only a line feed ends a line. The text of a section ends at the next line that begins with `## `. None of the seven sections may be blank, the text `[FILL IN` may not occur anywhere, and the
section `Method` must contain the text of the manifest field `method` (without white space around it). Other headings are allowed, also repeated or with nothing under them.

**Nearly identical seeds.** Two seeds are nearly identical if their scores are equal in more than 99 % of all rows of the 11 test files (100 · equal > 99 · rows). This includes equal seeds. It is allowed only with a text in
`equal_runs_explained`, for example because the score has few values, and the message names the pairs. **Nearly identical seeds count as one** towards the three, also with an explanation: a seed that is nearly identical to any earlier one of the list is not counted, also if that earlier one is itself not counted.
All other conditions still hold for every listed seed. A method without random training has `deterministic` true and one seed; the evaluator checks this when retraining. The three seeds of the example are equal in 0.4 % of the rows.

**Refused** (`valid` false): manifest missing, not JSON, or against the table; statement missing or against the rules above; an unlisted `seed` entry; a score file missing
or not in the form above; all scores of a seed equal over all its 21 files; two nearly identical seeds without explanation; a `hardware_seed` other than the one that the rule gives; a recomputed score that differs (section 3.1). Every other file is ignored.

With `deterministic` true and `models_trained` above 1 the message has a warning, because a choice between several trained models is then likely; the evaluator checks it.

A submission with one or two seeds and `deterministic` false is valid and has no level. Damaged or missing **data or reference** files, and a run,
`SingleNeutrino` or signal sample with 0 rows, are an error of the installation: the program stops without a verdict.

### 3.1 Recomputed scores

Score files alone prove nothing: with the scores of the example written in random order the score rises from 0.99507 to 1.025 and 1.027 (two permutations). So a result from files is only a **claim**. The submission supplies its integer model in one of two forms, the same for all seeds. Both forms together, or `model.json` for some seeds only, are refused:

- `seed<k>/model.json` for every seed: the network of section 8. The JSON rules of section 3 hold. The nine keys must have the shapes of section 8, with integers only: weights and biases below 2^31 in size, shifts 0 to 31. Other shapes or values are refused; additional keys are ignored. The checker computes the scores itself.
- `model/predict.py`: started as `python -I predict.py K INPUT.npy OUTPUT.npy`. INPUT is an int16 array of canonical rows (n × 150, section 2); OUTPUT has the form of a score file with n rows. K is the seed. The program finds its files next to itself.

The rows come from all 21 files mixed in random order, without file name, row number or menu decision. The order is new in every run; no particular generator is needed. A score may depend on nothing but the 150 columns of its row, and in particular not on the other rows of INPUT.

| Option | Rows recomputed for each seed |
|---|---|
| none given (fixed set) | in a file of n rows: m = min(n, 2000), rows floor(i n / m) for i = 0 … m − 1 |
| `--rerun all` | all rows of all 21 files, in blocks of random size (20,000 to 500,000 rows); and the fixed set, as one more block at a random place |
| `--rerun none` | none; no submitted code runs |

One difference, an error, or a program that takes longer than the time limit (`--timeout`, 3600 s for one start) refuses the submission. Without a model the submission stays a claim. The fixed set finds mistakes such as a wrong order. It is public, so it does
not stop a forger; only `--rerun all` counts as verification.

**`model/predict.py` is foreign code.** The evaluator reads it first. Then the checker and the program run in a container without network, in which **the package, the data, the submission and the evidence folder are mounted read-only**; only a temporary folder and the folder of the report can be written.
This is required for `verification` 1 and 2. `check.py` helps, but it is no jail:

- it loads its own files, reads all files of the submission, the data and the evidence, and takes every decision before it starts the program. Afterwards it reads only the output of the program and the input arrays, and refuses the submission if their SHA-256 has changed;
- it stops the processes that the program leaves in its process group;
- with `--program-user UID` it starts the program as another user, who can write only the temporary folder. **This is required too:** a program that runs as the user of the checker can change the memory and the output of the checker, also in a container with read-only folders. The checker itself then runs as root in the container.
  Without the option the message of `check.py` has a warning, and `verification` 1 or 2 of a submission with `model/predict.py` does not count. A submission with `model.json` starts no foreign code and needs none of this.

Example: `docker run --rm --network none --user 0 -v $PWD/package:/pkg:ro -v $PWD/data:/data:ro -v $PWD/submission:/sub:ro -v $PWD/evidence:/ev:ro -v $PWD/out:/out IMAGE python3 -I -B /pkg/check.py /sub /data --rerun all --hardware-rerun /ev --program-user 65534 --report /out/report.json`.

## 4. Counts

For a column of n rows, group g (0 to 19) holds the rows with index mod 20 = g. For recorded background the two runs are
joined first, 396102 before 398183, and the index runs over the joined column. *Replicate* g is the column without group g;
replicate "all" is the whole column. For a background replicate with N rows (V = 0 or 1):

- allowed number m = floor(α N), in integers: floor(N / 10000), floor(N / 40000), floor(3 N / 10000);
- **threshold** t = the smallest integer in 0 to 65535 such that at most m rows have score > t and V = 0. It always exists. Events with a
  score equal to t are not kept;
- new events = number of rows with score > t and V = 0.

For signal s, background b and a replicate: K = number of rows of the signal replicate with V = 1 or score > t, where t is the threshold of
the **same** replicate g of the background. N_s and M_s are the numbers of rows and of rows with V = 1 in the signal replicate.
So replicate g leaves out group g in the background and in every signal at the same time.

## 5. References and family conditions

`reference/reference_full.json` holds for each reference r the counts K (whole sample and 20 replicates) obtained by section 4 from its score:

| Name, in this order | Score |
|---|---|
| `HT` | column 141 |
| `leading_eg` | column 68 |
| `second_muon` | column 4 |
| `example_network` | integer network `example/model_seed2.json`, section 8 |

Keys: `names` (order), `N`[signal], `menu`[signal] = M_s, `K`[name][background][signal]; every list has 21 integers, replicates 0 to 19
and then "all". Backgrounds are `recorded` and `simulated`. Other keys are for information. SHA-256 of the file: `55f2eaaaa4def9316516f388f1f0547257ef61f4d291e35c2d5d7fc34cb9fddd`.

**Best reference** r* of a signal and a background among a set of references: the one with the largest K("all"); among equal ones the first in
`names`. It is chosen once. The replicates use the same r*.

**L1 and L2.** With n seeds and K_j the count of seed j, all for "all":
ρ = [Σ_j (K_j − M)] / [n · max(K_r* − M, 1)]. The limits hold for this ρ, and again for ρ of the declared seed d alone, ρ = (K_d − M) / max(K_r* − M, 1). In a family of two members the product is formed after the mean. One member may make up for the other here; this is intended.

**L3 and L4.** For one seed and each replicate: θ = product over the members of K / max(K_r*, 1); γ = (K − K_r*) / N_s for each member. For a
quantity x with value x_all and replicates x_0 … x_19:

mean = (Σ x_g) / 20, var = (19/20) Σ (x_g − mean)², lower bound = x_all − T √var.

The condition "lower bound ≥ L" is decided exactly, with d = x_all − L, as **d ≥ 0 and d² ≥ T² var**. All quantities are fractions. The
reported bound is a binary64 number and decides nothing.

A family meets a level if all its conditions hold for both backgrounds, and for L3 and L4 for every seed. This means that
**one seed that fails a family condition removes this family for L3 and L4**; there is no averaging. The physics level is the largest k such that each
of L1 … Lk is met by at least 4 families; the four families may differ between levels. For L4 family M is left out: four of T, Q, B, S and J must meet it. If M meets the conditions of L4, the report says so (`met_not_counted`) and no level depends on it.

**What the 95 % refers to.** Each bound is for one family, one background and one seed. The count of four families is not itself a 95 % statement. If each family passes
wrongly with 5 % probability, the chance that at least four of six do is at most 7.5 % for any dependence between them; if three families have a real gain, one wrong pass
among the other three is enough, and the ceiling is 15 %. For L4, with four of five, the two ceilings are 6.25 % and 10 %. In a simulation by an independent implementer the rate was far lower. With no real gain, 0 of 3,000 trials
passed four of six at the 1.10 limit with both backgrounds required, in each of 8 settings. With a true ratio exactly at the limit 1.10 it was at most 0.45 % with both backgrounds required; a single bound with one background missed in 1 to 7 % of the trials. The simulation
assumes independent events, a power law for the signal acceptance, the same true ratio in all six families, 3e5 to 4e6 background events, 0 to 90 % background shared with
the reference, and one seed. Neither the bounds nor these numbers cover effects of the run or of time, or the choice of the best of many submissions on the public test part.

## 6. Stability and verdict

All with α = 1/10000, recorded data, replicate "all". Both conditions hold for **every seed on its own**; no mean is formed.

- **Rate transfer** = 10000 · c_v / N_test. c_v is the number of new events in both runs of test at the threshold obtained from
  `valid` (both runs joined). Condition: 4/5 ≤ value ≤ 5/4.
- **Run ratio** = (c_2 / N_2) / (c_1 / N_1). c_1 and c_2 are the new events of runs 396102 and 398183 on test at the test threshold, N_1 and N_2
  the rows of the runs. If c_1 = 0 the ratio is null and the condition fails. Condition: 67/100 ≤ value ≤ 3/2.

Both conditions also fail for a score that gives all or nearly all background events the same value: too few new events pass, even if the score separates signal and background perfectly. This is kept on purpose, because a rate on test far below the one set on `valid` is also what a table of stored test events produces.
An honest score avoids it at no cost with a tie-break in the low bits: s' = K · s + r, where r (0 ≤ r < K) is a graded quantity that is stable between the runs, and K · s + r fits 16 bits. `HT.Et` with K = 4096 is one: alone it has rate transfer 1.02 and run ratio 1.33. No signal count can become smaller by this, because the threshold on s' never lets through less than the threshold on s.

If a stability condition fails for any seed, or fewer than 3 different seeds count (section 3) and the method is not deterministic, the physics level becomes 0. The **level** is the
physics level if the hardware status of the declared seed is `passed`, and 0 otherwise. In sample mode both are 0.

**Claim and milestone.** The level computed from the submitted files is the `claim`. It becomes the `milestone` only after two reruns by the evaluator:

| `verification` | Meaning | How |
|---|---|---|
| 0 | claimed, not verified | plain run, sample mode, or refused |
| 1 | scores verified, hardware claimed | `--rerun all`: every score of every seed was recomputed from the submitted model |
| 2 | verified | also `--hardware-rerun DIR`: DIR holds evidence that the evaluator made by building the submitted `core` and simulating it and its routed netlist (section 7) |

A result is ranked or called a record only with `verification` 2. If the evidence of `--hardware-rerun` fails or differs from the submission, `verification` stays 1 and the claim is unchanged; the message gives the reason. With `--hardware-rerun` but without `--rerun all`, `verification` is 0.

**Score** (for ranking): for each family, the **smallest** θ("all") over all seeds and both backgrounds; its square root if the family
has two members; then the fourth largest of the six values, M included. Records: the higher level is better; at the same level the higher score.

**Output.** The last line is a JSON object with `valid`, `level` (evidence grade of the platform, null here), `verification` (table above), `claim` ("L1" to "L4", or null for no level, in sample mode and if refused), `milestone` (equal to `claim`
if `verification` is 2, else null), `score` (rounded to 5 decimals; null if refused), `test_evaluations` (as declared in the manifest; null if refused), `improves_record` (null here) and `message`, which begins with "claimed, not verified" for verification 0. Whoever publishes a score states `test_evaluations` next to it. Exit code 0 if valid, 1 if refused, 2 for an error of the installation (no JSON line).

**Tolerances.** Counts, thresholds and all decisions are exact. For reported floating-point numbers: |x − y| ≤ 1e-12 · max(1, |x|, |y|). Each comes
from fewer than 100 binary64 operations on values of order 1 to 100. The rounded score may differ by 1e-5.

**Reported, without limit** (test, one value per seed): K for the three α; new rate of `SingleNeutrino` at the recorded threshold over α;
fraction of recorded events with score > t whatever V is; AUC of each signal against recorded background,
[2 · #(signal score > background score) + #(equal)] / (2 N_s N_b), all rows; the four numbers "threshold from run x of valid, new rate in run y of test, over α";
pileup: at α = 1/1000 with the simulated threshold, new rate over α for p < 57, 57 ≤ p < 65, 65 ≤ p < 72, p ≥ 72 (an empty class gives 0).

### 6.1 New events

A model can hold a list of background events and give them a low score. This is forbidden, but the conditions above and `--rerun all` do not notice it, because the listed events are those that are counted: the published example network with a list of 33,000 events for each seed meets the conditions of L3 in four families, and the stability limits as well once the length of the list is matched to the seed.
So **before a result with `verification` 2 is published**, the evaluator measures the rate on events that no score file contains, with `new_events.py`. The value is 10000 · (new events with score > t) / (rows), for every seed on its own:

| Name | Events | Threshold t, α = 1/10000 | Limit |
|---|---|---|---|
| `train` | all recorded rows of `train`, both runs | recorded, test | 3/2 |
| `recorded_changed` | recorded rows of `test`, slightly changed | recorded, test | 3/2 |
| `simulated_choice` | rows of `valid/SingleNeutrino_E-10-gun` with index mod 5 = 4 | simulated, test | 2 |
| `simulated_changed` | rows of `test/SingleNeutrino_E-10-gun`, slightly changed | simulated, test | 3/2 |

- **Slightly changed:** every filled Et, eta and phi code moves by −1, 0 or +1 with equal probability, inside its range (Et stays above 0 and below saturation; a saturated Et stays), and the whole event turns in phi by one random number of steps of 2π/144. V is that of the unchanged event. The random numbers come from `draw_seed`, chosen after the submission.
- **Order:** the events of the four kinds are mixed. The program is not told which is which.
- **Circuit:** the software model could behave differently from the circuit on new events. So the evaluator also simulates the submitted core on 500,000 of these events, drawn at random. All scores and latencies must agree with the model of the declared seed.
- **Outside a limit** the result has no milestone until the submitter has explained the value and the evaluator has confirmed the explanation. The values are published with the result in any case.

**Why these limits.** About 1,250 new events are expected in `train`, 420 in `recorded_changed`, 80 in `simulated_changed` and 24 in `simulated_choice`; the thresholds themselves rest on about 417 and 79 events. If the true rate is α, the chance to exceed the limit in one seed is 3e-15 in `train` and 8e-5 in `simulated_choice`; a limit of 3/2 for the smallest sample would fail 1.9 % of honest seeds.
The two changed samples contain mostly the events that set the threshold, so they scatter less than independent ones. The limit 3/2 leaves room for a real difference between the parts, as the run ratio does. What it leaves to a cheat is small: with a rate of 1.5 α the example network accepts at most 3 % more of any signal, and L3 needs 10 %.

Measured, smallest to largest value over the models named:

| Models | `train` | `recorded_changed` | `simulated_choice` | `simulated_changed` |
|---|---|---|---|---|
| example network, three seeds | 1.05 to 1.12 | 0.98 to 1.05 | 0.88 to 1.33 | 0.98 to 1.08 |
| `HT`, leading e/gamma | 0.87 to 0.89 | 0.83 to 0.99 | 0.63 to 1.00 | 0.78 to 0.99 |
| two unsupervised models fitted to recorded `train` events | 0.94 to 0.96 | 1.01 to 1.02 | 0.58 to 0.71 | 0.99 to 1.05 |
| example network with a list of 33,000 background events | 36.7 to 36.9 | 37.2 to 37.4 | 37 to 40 | 38 to 39 |
| the same with 55,000 events | 60.9 to 61.0 | 61.2 to 61.6 | 61 to 62 | 64 to 65 |
| the list of 33,000, and 50,500 more from `train` and the choice part | 0.03 to 0.18 | 37.2 to 37.4 | 0 | 38 to 39 |

The limits were fixed after these values were known, from the counts above and the honest models, not from the lists of events. The last line shows why the changed events are needed: a list that also holds the `train` and choice events passes the other two tests.

Training on `train` makes the test weaker, not stricter: a model that was fitted to an event as background tends to give it a lower score. For this reason two of the four kinds are events that nobody can have trained on in this form.

## 7. Hardware evidence

**Status.** The Verilog was simulated with Verilator and Icarus. The parser was compared with published reports of Vivado 2019.1 to 2025.2. `build.tcl` was also run in a
Tcl interpreter with stub commands. The simulation of a netlist was tried with a netlist from Yosys, AMD's public UNISIM models and Icarus. `clean_rtl.py` was checked with Yosys on public HLS output (`sources.md`). On 2026-12-27 `build.tcl`, `parse_reports.py` and `simulate_netlist.sh` ran unchanged with **Vivado 2025.1** on `xcu250-figd2104-2-e` for two cores, and both passed (`task.md`, section 13; `HARDWARE-RUN.md`).

**One declared seed.** Hardware evidence is needed for one seed only. **The participant does not choose it; the scores on the choice part do.**

1. For each seed: t = threshold of section 4 with α = 1/10000 for the rows of both runs of `valid` together. For each of the eight signals: a_s = share of rows with V = 1 or score > t among the rows of its `valid` file with index mod 5 = 4
   (the choice part; the other rows are for fitting). **a** = mean over the six families of the mean of a_s over the members of the family, as an exact fraction.
   The declared seed is the one with the largest a; among equal ones the smallest seed number. No test row enters. `check.py` computes a from the score files and refuses another declaration. In sample mode, where rows are renumbered, a difference is only reported.
   `python -I check.py SUBMISSION_DIR DATA_DIR --choice` gives the seed before any test score exists: it reads `seeds` of the manifest and the files `valid_*.npy` only. **If the declared seed misses timing or resources, improve the design. Do not switch, drop or retrain a seed for this reason.** `statement.md` names the seed.
2. All seeds have the same architecture, bit widths and top-level hardware configuration (stages, initiation interval, clock, build script). They differ only in trained constants.
   `architecture` in the manifest describes them.
3. The scores of all seeds come from the same integer model, and the simulation of the declared seed confirms this model bit by bit on all test events.
4. The declared seed must meet every condition of a level on its own: L1 and L2 alone and in the mean (section 5), everything else like every seed.
5. Without passed evidence of the declared seed there is no level. Evidence of another seed is not read and cannot replace it.

| `check.py` verifies | `check.py` only records; the evaluator checks it |
|---|---|
| the declared seed is the one that the rule gives; its six evidence files meet the table below; its simulation was compared with exactly its 11 test score files (`scores_sha256`); the evidence names the files in `core/` and the unchanged scripts of this package by SHA-256; with `--rerun all`, that the scores of all seeds come from the submitted models; the physics conditions of all seeds | that no trained seed is missing from the list; that all seeds share architecture, bit widths and configuration; that the reports are the output of Vivado (`--hardware-rerun`) |

**Submitted reports are a claim.** They are text files and can be written by hand. The evaluator builds and simulates `seed<k>/hardware/core/` with the scripts of this package and gives the new evidence folder with `--hardware-rerun`. It must meet all conditions
of this section, name the same `core` files, and have the same `latency_edges` and `ii` as the submission. Slack and resources may differ; both must be inside the limits. It must also hold the simulations of the drawn events (below).

**Module.** `hardware/l1_top.v` is fixed. It holds the input register (1,284 bits), the output register (16 bits) and their valid bits, all
marked `DONT_TOUCH`. The submission supplies `l1_core`, with `clk`, `in_valid`, `x[1283:0]`, `out_valid`, `score[15:0]`. The word x holds the columns in order, column 0 in
the lowest bits; `python -I hardware/bit_map.py` prints every position. The whole word arrives in one cycle.

**Latency** L = number of rising clock edges after the edge that loads the input register, up to and including the edge that loads the output register. A
combinational core has L = 1; a core with k register stages has L = k + 1. L is the same for every event.

**What is free and what is counted**

| Step | Where |
|---|---|
| Reading files, filling empty slots with 0, packing the word | outside, free: it only transports what the trigger delivers |
| Setting phi of an empty sum to 0 (canonical form) | inside `l1_core`, counted |
| Saturated codes, scaling, choice of objects, ordering | inside `l1_core`, counted |
| Input and output registers of `l1_top` | counted in the resources |
| Comparison of the score with the threshold, OR with the menu | outside, free, the same for everyone |

**Retiming** is allowed inside `l1_core`. It is not allowed across the input or output register. `DONT_TOUCH` prevents it, and removing the attribute or changing
`l1_top.v` or `build.tcl` voids the evidence. One clock; no latch, no state that survives an event, no multi-cycle or false-path constraint.

**Evidence** in `seed<k>/hardware/` of the declared seed k, from `build.tcl`, `tb.v` and `vectors.py`. The folder `core/` in it holds the source files of `l1_core`: only files `.v`, `.sv`, `.mem` and `.dat`, at least one, and no folders.
VHDL must be converted to Verilog first, because the open-source simulators of this package do not read it.

| File | Condition |
|---|---|
| `utilization.rpt` | part `xcu250-figd2104-2-e`; `CLB LUTs` ≤ 20000; `Register as Flip Flop` ≤ 20000; `Register as Latch` = 0; `DSPs` ≤ 64; 2 × `Block RAM Tile` ≤ 32; `URAM` = 0 (column `Used`) |
| `timing.rpt` | WNS, WHS and WPWS ≥ 0, NaN or `NA` fails; the same part; Clock Summary with exactly the clock of `clocks.rpt` (same name and period); `no_clock`, `unconstrained_internal_endpoints` and `loops` of its part `check_timing` are 0 |
| `route_status.rpt` | `nets with routing errors` = 0; `fully routed nets` = `routable nets` > 0; every line whose name contains `unrouted`, `unplaced`, `partially` or `errors` has 0 |
| `clocks.rpt` | exactly one clock, period 5.000 ns |
| `build.json` | `vivado` = "2025.1" or "2025.1.x" with x one or more digits, and the same version as in both reports; `part` as above; `package`: object with the SHA-256 of `l1_top.v`, `build.tcl` and `clock.xdc` of this package; `core`: object with name and SHA-256 of every file in `core/`. Both objects have exactly these names, no more and no fewer; hashes in small letters. `netlist`: SHA-256 of the routed netlist, read only in the evidence of the evaluator |
| `simulation.json` | integers: 1 ≤ `latency_edges` ≤ 10; 1 ≤ `ii` ≤ 5; `latency_errors` = 0; `events` = number of rows of the 11 test files (6,357,155); `mismatches_released` = `mismatches_canonical` = `mismatches_shuffled` = 0; `icarus_events` = 5,000, or all if there are fewer; `mismatches_icarus` = 0. String: `scores_sha256` = SHA-256 of the scores of the seed's 11 test files as 16-bit little-endian integers, without the file headers, joined in the order runs, `SingleNeutrino`, signals (section 1). `core` as in `build.json` |

**How the reports are read.** They are the text files that Vivado writes. Blanks at both ends of a line are ignored in all of them. A number is digits with an optional minus sign and an optional decimal part;
an exponent, `NA` or `nan` is no number.

- Any of the six files with the text `HAND-WRITTEN`, in capital letters, fails: this marks the examples in `tests/fixtures`.
- *Head* of `utilization.rpt` and `timing.rpt`: `| Tool Version : Vivado v.2025.1` (or `v.2025.1.x`), and `| Design State :` `Routed` or `Physopt postRoute` (the state after the last command of
  `build.tcl`). `| Device :`, first word, compared without dashes; in `timing.rpt` the speed grade `-2-e` may be missing there, and if a line `| Speed File :` occurs, its value must begin with `-2`. The versions in both heads and in `build.json` must be the same, because they come from one build. A head line that occurs again must have the same whole value.
- *Utilization*: only tables whose header has a column `Used` are read, so a table by die is not. The label is the first cell without surrounding blanks and without `*` at its end. The seven labels
  `CLB LUTs`, `LUT as Memory`, `Register as Flip Flop`, `Register as Latch`, `Block RAM Tile`, `URAM` and `DSPs` must occur, and if one of them occurs again it must have the same value. A negative number fails. All other labels are ignored; sub-labels such as
  `using O6 output only` repeat with different values in real reports.
- *Timing*: the first line that starts with `WNS(ns)`, then a line of dashes, then the values: 12 entries, of which 1, 5 and 9 are WNS, WHS and WPWS. The other nine
  are not read. Clock Summary: a table that starts at a line whose first three words are `Clock`, `Waveform(ns)` and `Period(ns)` and ends at the next empty line; the name is the first word and the period the first word behind `}`. A line of dashes is no row. The rows of all such tables count.
  `check_timing`: the lines `<n>. checking <name> (<integer>)`, with exactly one blank between the parts and an integer of digits only. Each of the three names must occur, and all its lines must agree. **Every line with the word `checking`, blanks and one of the three names must have exactly this form**: a damaged line fails, also next to a good one.
- *Route status*: the lines `# of <name>... : <integer> :`. The integer consists of digits only, without a sign. The dots before the colon and the blanks around it may be missing and do not belong to the name; a dot inside the name does. **Every line that begins with `# of ` must have this form**, also with a name that is not used: a damaged line fails, also next to a good one. Each of the three must occur, and repeated lines of these three must agree. Of the names with `unrouted`, `unplaced`, `partially` or `errors` every line must have 0. Published reports of finished designs have no line for unrouted nets, so it is not required.
- *Clocks*: a table starts at a line whose first two words are `Clock` and `Period(ns)`, with any number of blanks between them, and ends at the next empty line. The first word of a row is the name, the second the period. A line of dashes is no row. The rows of all such tables count, with generated
  clocks and names of any form.
- A line that is missing, is contradicted by another one, or has no number where one is expected gives `failed`.

**Text rules for the files in `core/`.** Simulation and synthesis must read the same circuit. `parse_reports.py --core CORE_DIR` applies these rules; a file that breaks one makes the evidence `failed`. They are a simple scan of the `.v` and `.sv` files and not a proof.

- Nothing switches synthesis off or on. The words `translate_off`, `translate_on`, `synthesis_off` and `synthesis_on` occur nowhere, in small or capital letters, also not in comments; a longer word that ends with one of them counts. No comment consists of
  `off` or `on` alone, and none begins with `synthesis`, `synopsys`, `synopsy`, `pragma` or `xilinx` and then the word `off` or `on`: Vivado obeys these too (UG901).
- The other rules ignore comments and the inside of strings; a string that is not closed ends at the end of its line, unless a backslash there continues it. None of the directives `` `ifdef ``, `` `ifndef ``, `` `elsif ``, `` `else ``, `` `endif ``, `` `include ``; no double backtick; no `bind`.
- Of the names that begin with `$` only `$signed`, `$unsigned`, `$clog2`, `$bits`, `$size`, `$high`, `$low`, `$left`, `$right`, `$rtoi`, `$itor`, `$ceil`, `$floor`, `$readmemh` and `$readmemb`. If the first argument of the last two is a string, it names a `.mem` or `.dat` file of `core/`,
  with or without `./` before it. It may also be a parameter.
- None of the names `tb`, `dut`, `l1_top` and `glbl` followed by a point, also with blanks before the point.
- No module `tb`, `l1_top` or `glbl`, no module name twice, and a module `l1_core`.

Everything else is allowed, for example `` `timescale ``, `` `define ``, `` `pragma `` and ROM files.

**Output of HLS tools** often has such lines for simulation only. `python -I hardware/clean_rtl.py IN_DIR CORE_DIR` writes a copy that meets the rules, prints every change, or stops with file and line at something it cannot decide. It is a help and not part of the scoring. **The cleaned copy is the submission: simulate and build exactly
these files.** In `` `ifdef `` and `` `ifndef `` blocks it takes the branch that Vivado synthesis takes. The macro set is: `SYNTHESIS`, which Vivado sets itself (UG901), and what the file and its included headers define before that line; `build.tcl` defines no other. It puts the text of `` `include `` files in place, removes `translate_off` regions and
statements that only print or stop a simulation, and leaves out files whose modules `l1_core` does not use. It stops, for example, if a macro test depends on another file or on a header, if a file that it leaves out defines a macro that the core uses, or if a data file is not at the path that the code names. The logic for synthesis stays as it is. The participant writes the module `l1_core` around the top module of the tool. Two things cannot be used: VHDL, and IP cores that the tool leaves to Vivado (a `.tcl` file with `create_ip`,
for example for floating point).

**Two simulators.** The RTL must give the same scores and the same latency in Verilator and in Icarus. All test events run in Verilator, in three forms (below). Icarus was about 100 times slower on the example, so it runs min(N, 5000) events in released form; N is the number of rows of the 11 test files, joined in the order of `scores_sha256`.
In the evidence of the participant these are the **public rows** floor(i N / 5000), i = 0 … 4999 (all rows if N ≤ 5000). They are known to everybody, so they find mistakes only.

**Drawn events** (only for `verification` 2). After the submission the evaluator draws other rows, once, with a random integer R from 0 to 2147483647 that is recorded as `draw_seed`. Let t₁ and t₂ be the thresholds of the declared seed at α = 1/10000 for recorded and simulated background, both on `test` with all rows. Three pools, each with its rows in ascending order:

| Pool, in this order | Rows | Drawn until this many rows are chosen in total |
|---|---|---|
| `above` | score > min(t₁, t₂) | 1,500 |
| `near` | min(\|score − t₁\|, \|score − t₂\|) ≤ d, with the smallest integer d ≥ 0 for which at least min(N, 20000) rows qualify | 3,000 |
| `all` | all N rows | 5,000 |

For k = 0, 1, 2, …: h = the first 8 bytes of the SHA-256 of the ASCII text `R pool k` (decimal numbers without leading zeros, one blank between the parts, for example `12345 near 0`) as a big-endian integer; the row at position h mod (size of the pool), counted from 0, is chosen. If it was chosen before, also from another pool, this k
has no effect. A pool ends when the number in the table is reached or all its rows are chosen. The chosen rows are simulated in ascending order. `vectors.py draw` does all this. A second draw for the same submission is allowed only after a technical failure, and both are reported.

**Routed netlist** (only for `verification` 2). `build.tcl` writes the circuit after routing as `l1_top_funcsim.v` (`write_verilog -mode funcsim`) and its SHA-256 as `netlist` in `build.json`. The evaluator simulates the drawn events with Icarus (RTL) and with this file, with the same test bench.
`vectors.py netlist` writes `netlist.json`: integers `events` (5,000, or N), `mismatches` = 0 against the score files, `latency_errors` = 0, `latency_edges` and `ii` as in
`simulation.json`, `draw_seed` from 0 to 2147483647 and equal to `draw_seed` in the evaluator's `simulation.json`, and strings `scores_sha256` as in `simulation.json` and `netlist_sha256`, the hash of the file and of `build.json`. The simulation needs the Vivado simulator (`xvlog`, `xelab`, `xsim`) with the library `unisims_ver` and `glbl.v`; `simulate_netlist.sh` starts it.

**Read by the evaluator, not by the program:** the core. The evaluator searches it for `negedge`, `black_box`, `full_case`, `parallel_case`, `xpm_`, clock buffers and registers that keep a value from one event to the next, and looks at the table "Black Boxes" of `utilization.rpt`. The text rules do not find these. `exceptions.rpt` must list no timing exception made by a user (false path, multi-cycle path, minimum or maximum delay), and `check_timing.rpt` gives the details of `check_timing`. Without an exception it says `No valid timing exceptions found.`; no parser decides on it. Ports without input or output
delay are expected for this module, because `l1_top` is built alone.

The simulation of the RTL with Verilator feeds all test events in released form, in canonical form, and in released form in another order; the scores must equal the score files
bit by bit. The status is `not supplied` without the folder (an empty folder is `failed`), `passed` if all conditions hold, and otherwise `failed` with the reasons. A file that is missing or cannot be read fails.

## 8. The network of reference `example_network`

46 inputs, each an integer from the columns of one row. In scoring these are the canonical rows. min(a >> s, 255) is written a/s.

1. Slot by slot, for each object the fields in the order written here: `jetIEt`/2, `jetIEta` of jet 0, then of jet 1, up to jet 5; `egIEt`/1, `egIEta` of e/gammas 0 to 2; `tauIEt`/1, `tauIEta` of taus 0 to 3;
   `muonIEt`/0, `muonIEtaAtVtx` >> 1, `muonQual` × 8 of muons 0 to 2; `HT.Et`/3, `MHT.Et`/2, `MET.Et`/2 (38 values).
2. Folded phi difference D(a, b, n) = min(|a − b|, |n − |a − b||), where a is the phi of the object in slot i > 0 and b that of slot 0. It is 0 if the Et of the object of
   **a** (slot i) is 0; the Et of slot 0 is not tested. a = jets 1, 2, 3 (n = 144); muons 1, 2 (n = 576, then >> 1); tau 1 (n = 144) (6 values).
3. |eta of jet 0 − eta of jet 1|, |eta of tau 0 − eta of tau 1| (2 values).

Layers: h1 = clip((W1 x + b1) >> s1, 0, 255), h2 = clip((W2 h1 + b2) >> s2, 0, 255), score = clip((W3 h2 + b3) >> s3, 0, 65535). The JSON file has the
integers under the keys `W1`, `b1`, `s1`, `W2`, `b2`, `s2`, `W3`, `b3`, `s3`: `W1` is a list of 32 rows of 46, `W2` of 16 rows of 32, `W3` of 1 row of 16; `b1`, `b2`, `b3` have one entry per
row and s1, s2, s3 are single integers. Other keys (`seed`) are for information. >> is division by a power of two rounded towards minus infinity.

## 9. Conformance vectors

`conformance/cases.json` = {`version`, `cases`: list}. Each case has `kind`, `name`, its inputs and `expected`. An implementation conforms if it reproduces every key of `expected`,
except that `bound_hex` is the hexadecimal form of `bound`. Integers, booleans and strings are exact; other numbers within the tolerance of section 6. Fractions are [numerator, denominator].
Lists of 21 are replicates 0 to 19, then "all".

| `kind` | Inputs | `expected` |
|---|---|---|
| `threshold` | `score`, `V`: lists; `alpha`: fraction | `N`, `menu` (rows with V = 1), `allowed` (m), `t`, `new`; lists of 21 |
| `bound` | `full`, `parts` (20), `limit`: fractions | `holds` (decision of section 5), `bound` |
| `judge` | `seeds`: list of {background: {`K`: {signal: 21 counts}}}; `declared`: position of the declared seed in it, from 0; `reference`: as in section 5; `families`: list of [name, members] | `physics_level` before the rules of section 6; `passed`: {"L1": families, …} in family order: the families that meet the conditions of this one level, whether or not they meet the lower ones |
| `guard` | `rows`: per seed [c_v, [c_1, c_2]]; `n_test`; `n_run` = [N_1, N_2] | `rate_transfer`: one number per seed, `rate_transfer_ok`: all inside, `run_ratio`: one per seed (null possible), `run_ratio_ok` |
| `evaluate` | `files`: {"part/sample": column}; `pileup` | see below |
| `verdict` | `judgement`: {`physics_level`, `families`: {family: {background: {`seeds`: [{`ratio_product` = θ, `gain`: {member: any}}]}}}}, the number of members being the length of `gain`; `guards`: {`rate_transfer_ok`, `run_ratio_ok`}; `deterministic`; `n_seeds`: number of different seeds that count; `hardware`: status of the declared seed | `physics_level`, `level`, `score` (not rounded) |
| `manifest` | `manifest`: JSON value | `accepted`; `hardware_seed`: the seed named there, null if none is named or the manifest is not accepted |
| `declared_seed` | `seeds`; `files`: for each seed {"valid/sample": formula column}; `families` | `t`: threshold for each seed; `value`: a for each seed, fraction in lowest terms; `hardware_seed`: the declared seed |
| `manifest_text` | `text`: content of the file, or `hex`: its bytes in hexadecimal | same |
| `statement` | `hex`: bytes of `statement.md` in hexadecimal, null if the file is missing; `method`: manifest field | `accepted` |
| `layout` | `names`: entries of the submission folder; `seeds` | `accepted` |
| `fixed_rows` | `rows`: n | `kept`: row numbers of the fixed set of section 3.1 |
| `score_files` | `rows`: {file name: number of rows} of the 21 files, the 11 test files first and in the order of `scores_sha256`; `seeds`: for each seed {file name: content of the `.npy` file in hexadecimal}; `equal_runs_explained`: true if the manifest has the text | `accepted`; `test_sha256`: for each seed the `scores_sha256` of section 7; `nearly_identical`: pairs [i, j] of positions in the list, from 0, with i < j, ordered by j, then i; `counted`: number of seeds that count towards the three. All null if not accepted |
| `menu` | `columns`: {name: 0 or 1 for each row}, with `L1bit` | `V`, or null for an installation error |
| `sample` | `rows`: number of rows | `kept`: row numbers of sample mode |
| `hardware` | `files`: {file name: text}, null if there is no folder; `events` and `scores_sha256`: the values that `simulation.json` must have; `package`: hashes that `build.json` must have; `core`: {file name: SHA-256} of the folder `core/`, null if there is none or it holds something not allowed. Short words stand for hashes | `status`: `passed`, `failed` or `not supplied`, without reasons |
| `core_text` | `files`: {name: text} of the folder `core/` | `accepted` by the text rules of section 7 |
| `netlist` | `netlist_json`; `build`: `build.json`; `simulation`: `latency_edges`, `ii` and `draw_seed` of `simulation.json`; `events`: N; `scores_sha256`; `netlist_sha256`: hash of the netlist file, null if missing | `accepted` |
| `netlist_rows` | `rows`: N | `rows`: the public rows |
| `drawn_rows` | `scores`: formula column (its V is not used); `thresholds`: [t₁, t₂]; `draw_seed` | `rows`: the drawn rows; `near_width`: d |
| `output` | `refused`, `level`, `score`, `sample`, `test_evaluations`; `scores_verified`: all scores were recomputed; `hardware_verified`: the evidence of the evaluator passed | `line`: the output of section 6 as an object, without `message` |
| `canonical` | `rows`, `nonzero` as in `pack` | `nonzero` of the canonical form, sorted by row, then by the bytes of the column name |
| `network` | `model`: keys of section 8; `rows`, `nonzero` as in `pack`. **The rows are used as given**, without the canonical step | `scores`: one per row |
| `pack` | `rows`; `nonzero`: list of [row, column name, value], everything else 0. | `hex`: 321 digits per row, most significant first; `value_hash_with_V_0_1_0`: SHA-256 as for the value hash, with V = 0, 1, 0. **Both use the rows as given**, without the canonical step |

Column names are `<object>[<slot>].<field>` for objects, for example `jets[0].jetIEt` and `muons[7].muonQual`, and `<sum>.Et` and `<sum>.phi` for sums, for example `ET.Et` and `MHT.phi`, with the names of
the table in section 2.

**Formula columns** of `evaluate`, `declared_seed` and `drawn_rows`: with P = 2147483647 and i = 1 … `n`, score = `low` + ((i · `a`) mod P) mod `span`; V = 1 if ((i · `b`) mod P) mod 100 < `menu_percent`.
Pileup: p = `low` + ((i · `a`) mod P) mod `span` for the `n` rows of `test/SingleNeutrino_E-10-gun`. `expected` holds:
`alpha`[α][background] = {`t`, `new`, `K`: {signal: list}} for "2.5e-5", "1e-4", "3e-4"; `t`, `new` and every `K` are lists of 21; `guard` = [c_v, [c_1, c_2]]; `n_run` = [N_1, N_2]; `n_test` = N_1 + N_2; `sizes` and `menu`: {signal: 21 numbers N_s, M_s};
`bkg_sizes`: {"recorded": 21 numbers N, "simulated": 21 numbers}; and the reported numbers of section 6: `run_transfer`, with four keys "threshold from x, rate in y, over alpha" where x and y are full run names
such as `ZB_run396102`; `total_rate`; `sim_over_recorded`; `auc`: {signal: number}; `pileup_rate_over_1e-3`: list of four in the order of the classes in section 6.

The expected answers come from `tests/brute.py`, a second program by the author of `check.py` that shares no code with it; none is computed by `check.py`. `tests/mutate.py` changes one rule of the checker at a time and
confirms that at least one vector fails.

## 10. What the checker cannot prove

- **That no background events are stored in the model.** `--rerun all` gives the same scores again. The test of section 6.1 finds a list of exact events. It would not surely find a network that has memorised events, or a list with coarse keys that also covers their slightly changed copies; such a list is large, or it loses signal. Reading the model and retraining remain.
- **That a plain run is honest.** Score files and reports can be invented. Without `--rerun all` and `--hardware-rerun` the result is a claim.
- **That the evaluator's folder comes from a real build.** The checker compares hashes and numbers; it trusts the evaluator.
- **How the model was made:** training on test events, a table of test events in the weights, a term that separates simulated from recorded events, supervised training against recorded background, unlisted seeds, undeclared public weights, a wrong number of
  test evaluations. Only reading the code and the statement, and retraining, can show these. The same holds for a method that is called random or deterministic and is not.
- **That RTL and software model agree beyond the test events.** The simulation covers all test events in three forms, not every possible input.
- **That the RTL has no hidden second behaviour.** The text rules are a simple scan. The simulation of the drawn events compares the routed circuit with the scores on 5,000 events only.
- **That the best seed on the choice part was not made best.** The rule leaves no choice between the listed seeds. A participant can still leave a trained seed out of the list or train again; this breaks the written rules, and `models_trained` must show it.
  **Forbidden too: a table of choice events, or any special treatment of them in the model or the program, that moves the declared seed.** `--rerun all` does not find it, because the program gives the same scores again. The evaluator looks in `model/predict.py` and next to it for data files, hashes and tables of events.
- **That seeds are independent.** The 99 % rule finds copies. A copy with a constant added, or with rescaled scores, passes it; such seeds are not different seeds, and the evaluator counts them as one.
- **That a score does not depend on the other events of its batch.** The random order makes such a dependence visible only if it changes the scores. The evaluator reads the program.
- **That a program does not search the disk for the score files.** The evaluator reads `model/predict.py`; the container should hold the package, the submission and the data only.
