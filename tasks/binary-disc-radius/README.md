# Binary-disc radius task

Proposal submitted for review: [#892](https://github.com/OpenRSI-Foundation/physics-commons/issues/892).


Construct a two-size periodic disc packing denser than equal-disc hexagonal
packing, with the small/large radius ratio as high as possible.

* [Task statement](task.md)
* [Chinese review](REVIEW.zh.md)
* [Exact verification](docs/verification.md)
* [Literature and reference](docs/literature.md)
* [Validation record](validation.txt)
* [Actual trial submissions and CLI verdicts](trials/README.md)
* [Chinese trial-results summary](trials/RESULTS.zh.md)

Python 3.9 or newer suffices; no third-party packages are needed.

```sh
python3 verifier/check.py examples/published-near-endpoint
python3 verifier/check.py examples/equal-density
python3 -m unittest discover -s tests -p 'test_*.py' -v
PYTHONPATH=. python3 tests/reference_endpoint.py
PYTHONPATH=. python3 tests/large_motif_control.py
python3 trials/run_trials.py
```

Or build and run the pinned image:

```sh
docker build -t iypt-binary-disc-radius .
docker run --rm --network none iypt-binary-disc-radius examples/published-near-endpoint
docker run --rm --network none -v "$PWD/submission:/submission:ro" iypt-binary-disc-radius /submission
```

No optimization or new packing discovery is included. The near-endpoint
example reconstructs a published four-disc family. The checker reports
exact geometry validity and certified performance, without level labels.

Proposer: Yue Ma, Halıcıoğlu Data Science Institute,
University of California San Diego. Prepared locally for human review;
the proposal has been submitted to Physics Commons for review.

Original code: Apache-2.0. Original text: CC BY 4.0. See NOTICE.
