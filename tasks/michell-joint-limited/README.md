# The lightest cantilever truss with only a few joints

If a cantilever truss may have at most k joints, how little material can it
use? The task follows the Michell cantilever of Fairclough & Gilbert (2020).
Scored limits: k = 4…11; k = 3 is a closed control. Success at k means the checker reports `improves_threshold: true` for k: the truss is valid, has at most k joints, has V < T_pub(k), and, where an internal pilot exists (k = 9, 10), V ≤ V_pilot(k)·(1 − 10⁻⁶). T_pub(k)
is the lower end of the published value's rounding band. V_pilot(k) is the
task builders' disclosed internal pilot design, "Internal (not a published
record)"; see `docs/pilot-searches.md`. Each k is reported separately. A
success shows that the reference design is not optimal; it does not prove
that the new one is.

* [Task statement](task.md)
* [Exact verification and baseline reconstruction](docs/verification.md)
* [Literature](docs/literature.md)
* [Pilot searches](docs/pilot-searches.md)
* [Actual trial submissions](trials/README.md)

The checker, tests and trials need only Python 3.9+ (standard library).

```sh
python3 verifier/check.py examples/published-k11
python3 -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=. python3 tests/large_control.py 1000
python3 trials/run_trials.py
```

Layout:

* `verifier/check.py`: public checker. `verifier/baselines.json`: exact thresholds.
* `examples/published-k3` … `published-k11`: exact rational rebuilds of the
  published layouts (Online Resource 1, locally re-optimised). They are valid
  and do not beat the references.
* `examples/internal-pilot-k9`, `internal-pilot-k10`: internal pilot designs
  (not published records) that set the k = 9 and 10 thresholds.
* `trials/source-data/`: one Online Resource 1 file (CC BY 4.0) used by a trial.

## Package contents

The package contains `task.md`, `README.md`, `task.json`, `verifier/`
(check.py and baselines.json), `examples/`, `docs/`, `trials/`, `tests/`,
a Dockerfile, `LICENSES/`, NOTICE and SHA256SUMS. Everything runs with the
Python standard library alone. Preparation scripts are not included; their
results are the shipped examples and thresholds.

No literature record is claimed. The k = 9 and 10 thresholds are disclosed
internal pilot results (see "What has been tried" in task.md). For each k,
the checker reports validity, joint count, exact volume and the success flag
`improves_threshold`. There are no level labels.

Contributors are listed in task.json. Original code Apache-2.0, original text and data CC BY 4.0;
material from Fairclough & Gilbert (2020) is CC BY 4.0; see NOTICE.

Docker (optional):

```sh
docker build -t michell-joint-limited .
docker run --rm --network none michell-joint-limited examples/published-k11
```
