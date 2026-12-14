# Broadband acoustic reception with nested aperture contours

Proposal submitted for review: [#890](https://github.com/OpenRSI-Foundation/physics-commons/issues/890).


A Physics Commons task inspired by IYPT 2016 problem 3. Design a
single static opening pattern to improve the weakest receive power gain over
360–440 kHz. A finite circular receiver coherently averages complex pressure.

Read [task.md](task.md) for the complete model and answer format and
[REVIEW.zh.md](REVIEW.zh.md) for the Chinese review draft. Numerical
certification is derived in [docs/verification.md](docs/verification.md).

The statement first describes the physical question, the freely chosen
contours and the fixed apparatus, then defines the gain and gives its exact
Fresnel integral.

## Run

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python verifier/check.py examples/square
.venv/bin/python verifier/check.py examples/nested
.venv/bin/python verifier/check.py examples/resolved-circle
.venv/bin/python verifier/check.py examples/eighteen-contours
.venv/bin/python -m unittest discover -s tests -v
```

To build one nonconcentric trial design and exercise the public submission
command on accepted, invalid and resource-limited inputs, run:

```sh
.venv/bin/python trials/run_trials.py
```

[trials/results.json](trials/results.json) records the actual gain interval,
expected and observed verdicts, exit codes and elapsed times. The runner uses
the public CLI only and performs no design optimization. Its cases and
reproduction commands are described in [trials/README.md](trials/README.md).

Or build the pinned container and run:

```sh
docker build -t iypt-broadband-acoustic-lens .
docker run --rm --network none --memory 3g iypt-broadband-acoustic-lens examples/square
```

The checker prints one JSON result. Its interval is a certified enclosure in
the specified Fresnel model, not an experimentally calibrated prediction.
Example geometries are controls, not optimized research results. The circular
reference is computed in the same model and with the same opening area.

Contours and coordinate precision have no separate cardinality or bit caps.
Checking uses a resource-limited worker. An input that exhausts its byte,
segment-pair, time or Linux memory budget returns `valid: null` and
`status: "resource_limit"` (exit 2), rather than being labelled geometrically
invalid. The precise budgets are in task.md.

Proposer: Yue Ma, Halıcıoğlu Data Science Institute, University of California
San Diego. Prepared with OpenAI Codex assistance.

Original documentation: CC BY 4.0. Original code: Apache-2.0. See LICENSES.
