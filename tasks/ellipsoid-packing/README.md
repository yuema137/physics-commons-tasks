# Densest packings of identical ellipsoids with a fixed shape

Construct a periodic packing of congruent ellipsoids of a fixed shape that is
as dense as possible. Any number of particles per cell and any orientations
are allowed. The checker verifies non-overlap exactly and encloses the
density. Its primary result is the success rule: valid and density
φ > T + 10^-6 for the binding threshold T. Equality does not count, and
the exact values in `verifier/instances.json` govern. The binding threshold per instance is
the stronger of the published baseline (SM2, Donev et al. 2004, for every
instance; SQ-TR, Jin et al. 2017 public data, for the self-dual shape) and
the task builders' disclosed internal pilot. The internal pilot binds only
for `alpha-3-2-beta-0.35`: a continued SQ-TR packing, 0.7566344970,
labelled "Internal (not a published record)". Each instance is reported
separately. Strict exceedance is reported as secondary information.
There are three instances: `self-dual-93-64`,
`alpha-3-2-beta-0.35` and `prolate-sqrt3`.

* [Task statement](task.md)
* [Exact verification](docs/verification.md)
* [Literature and baselines](docs/literature.md)
* [Pilot searches by the task builders](docs/pilot-searches.md)

The checker needs only the Python 3.9+ standard library.

```sh
python3 verifier/check.py examples/sm2-self-dual-93-64
python3 verifier/check.py examples/sqtr-published-93-64
python3 -I baselines/build.py          # regenerates verifier/instances.json and examples/
```

Solver-visible files: `task.md`, `README.md`, `verifier/`, `examples/`,
`baselines/`, `data/`, `docs/verification.md`, `docs/literature.md`,
`docs/pilot-searches.md`.
Also shipped, as reproducibility records rather than solver material:
`tests/` (unit tests and the trivial-polish control), `trials/` (actual
command-line trials and their outputs), `large-cell-validation.json` (a
38,400-ellipsoid timing run, recorded with an earlier output schema), and
`Dockerfile`. The preparation log and internal review notes are not shipped.

```sh
python3 -m unittest discover -s tests -p 'test_*.py' -v
python3 trials/run_trials.py
docker build -t ellipsoid-packing . && docker run --rm --network none ellipsoid-packing
docker run --rm --network none -v "$PWD/submission:/submission:ro" ellipsoid-packing /submission
```

Layout:
* `verifier/`: checker and instance table with the verified baselines.
* `baselines/`: exact SM2 derivation (`sm2.py`), SQ-TR reconstruction from
  the printed coordinates (`sqtr.py`), the build script, and the figure
  digitisation (provenance only; needs Pillow and a re-downloaded PDF).
* `baselines/internal_pilot/`: the internal-pilot shape-homotopy and
  relaxation scripts and log (numpy/scipy; about 1.5 CPU-hours) that
  produced `examples/sqtr-continued-3-2`.
* `data/`: our transcription of the published SQ-TR coordinates, plus
  source links and checksums. No third-party files.
* `examples/`: reference packings. These are SM2 and Jin et al.'s printed
  SQ-TR (published constructions), plus `sqtr-continued-3-2` (internal
  pilot, with `PROVENANCE.txt`).

Contributors are listed in `task.json`.

Original code: Apache-2.0 (`LICENSES/Apache-2.0.txt`). Original text and
data: CC BY 4.0 (`LICENSES/CC-BY-4.0.txt`). The transcribed SQ-TR
coordinates are attributed to Jin et al. (2017). See NOTICE.
`SHA256SUMS` lists the checksums of every shipped file.
