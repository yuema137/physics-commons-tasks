# Maximum overhang of a stack of identical blocks

How far beyond a table edge can a balanced stack of n identical blocks
reach? The model is the frictionless two-dimensional one of Paterson and
Zwick (2009), with any number of blocks allowed on the table.

The target is constructive lower bounds on the maximum overhang at large n.
Scored instances are n = 100 and 1000; n = 20 and 30 are unscored controls.
Success at n means overhang ≥ T_n, compared exactly. T_n sits a substantive
margin above I_n, the task builders' certified pilot overhang, labelled
"Internal (not a published record)": T_100 = 1.01 × I_100 and T_1000 = 48/5
(about 3.1% above I_1000; see docs/pilot-searches.md).

| n | I_n (exact) | success requires |
| --- | --- | --- |
| 100 | 103468953857/25000000000 = 4.13875815428 (all 100 blocks used; published value 4) | overhang ≥ 4.1801457358228 |
| 1000 | 74470489111/8000000000 = 9.308811138875 (904 blocks used, 96 idle; published value 11/2) | overhang ≥ 48/5 = 9.6 |

The exact values in `verifier/baselines.json` govern. Each n is reported
separately. A success gives a better certified lower bound; it does not prove
optimality. Stacks with more than 300 blocks must include a force
certificate.

* [Task statement](task.md)
* [Exact verification and reconstruction method](docs/verification.md)
* [Literature: what is proven and what is open](docs/literature.md)
* [Pilot searches](docs/pilot-searches.md)
* [Actual trial submissions](trials/README.md)

The checker, tests and trials need only Python 3.9+ (standard library):

```sh
python3 verifier/check.py examples/published-pz-n20 --expect-n 20
python3 verifier/check.py examples/internal-pilot-n1000 --expect-n 1000
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 trials/run_trials.py
```

## Package contents

* `verifier/check.py`: the checker. `verifier/baselines.json`: the 31 published
  and 2 internal baselines (n ≤ 1000), with exact values.
* `examples/`: the four reconstructed published baselines for the scored n and
  the two internal pilot stacks, each with an exact force certificate. All are
  valid, and none beats the thresholds.
* `reconstruction/`:
  * every stack behind `baselines.json`;
  * the approximate figure coordinates (`pz_figures_approx.json`);
  * the Zha-Zhuang-Chang single-root stacks converted to this format.
* `tools/`: preparation scripts, which are not needed to check a submission.
  * `exact_forces.py` is an optional force-certificate helper.
  * `slp_polish.py`, `basin_polish.py` and `grid_search.py` are the pilot
    searches (numpy/scipy; `grid_search.py` also needs highspy).
  * The rest reconstruct the published stacks. `extract_pz_figures.py` needs
    the arXiv:0710.2357 source, downloaded separately.
  * `exact_forces.py`, `slp_polish.py`, `optimize_stack.py` and
    `reconstruct_pz.py` need numpy and scipy.
* `docs/`, `tests/`, `trials/`, `Dockerfile`, `LICENSES/`, `NOTICE`,
  `SHA256SUMS`.

No literature record is claimed. The n = 100 and 1000 thresholds are
based on disclosed internal pilot results; see "What has been tried" in task.md.
Contributors are listed in task.json.

Original code is Apache-2.0, and original text and data are CC BY 4.0. The
Paterson-Zwick constructions are credited, and the CC BY 4.0 Zha et al. data
attributed, in NOTICE.

Docker (optional):

```sh
docker build -t block-overhang .
docker run --rm --network none block-overhang examples/published-pz-n20 --expect-n 20
```
