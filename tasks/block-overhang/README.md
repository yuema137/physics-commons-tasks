# Maximum overhang of a stack of identical blocks

How far beyond a table edge can a balanced stack of n identical blocks
reach? The model is the frictionless two-dimensional one of Paterson and
Zwick (2009), with any number of blocks allowed on the table.

Scored instances are n = 20, 30, 100 and 1000. Success at n means:

* overhang > U for a published value, where U is the upper end of its printed
  rounding band;
* overhang ≥ I + 10^-6 for the task builders' internal pilot value I, labelled
  "Internal (not a published record)".

| n | success requires |
| --- | --- |
| 20 | overhang > 2.320145 (published) |
| 30 | overhang > 2.709095 (published) |
| 100 | overhang ≥ 4.137324714986 (internal I = 2068661857493/500000000000; published value 4) |
| 1000 | overhang ≥ 9.308812138875 (internal I = 74470489111/8000000000; published value 11/2) |

The exact values in `verifier/baselines.json` govern. Each n is reported
separately. A success shows that the reference stack is not optimal; it does
not prove that the new one is. Stacks with more than 300 blocks must include a
force certificate.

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
  * `slp_polish.py` is the pilot polish.
  * The rest reconstruct the published stacks. `extract_pz_figures.py` needs
    the arXiv:0710.2357 source, downloaded separately.
  * `exact_forces.py`, `slp_polish.py`, `optimize_stack.py` and
    `reconstruct_pz.py` need numpy and scipy.
* `docs/`, `tests/`, `trials/`, `Dockerfile`, `LICENSES/`, `NOTICE`,
  `SHA256SUMS`.

No literature record is claimed. The n = 100 and 1000 thresholds are
disclosed internal pilot results; see "What has been tried" in task.md.
Contributors are listed in task.json.

Original code is Apache-2.0, and original text and data are CC BY 4.0. The
Paterson-Zwick constructions are credited, and the CC BY 4.0 Zha et al. data
attributed, in NOTICE.

Docker (optional):

```sh
docker build -t block-overhang .
docker run --rm --network none block-overhang examples/published-pz-n20 --expect-n 20
```
