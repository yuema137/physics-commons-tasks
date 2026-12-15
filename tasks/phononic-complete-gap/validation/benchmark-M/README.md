# Benchmark M revision receipts

These checks validate the domain revision and verifier behavior. They do not
claim a positive certified research result on M. Raw historical round-2
receipts and source manifests elsewhere in the package are unchanged.

- `unit-tests.txt`: all **59** tests passed, including three new exact M tests.
- `domain-diagnostics.json`: M parses exactly, all constitutive bounds are
  positive, 81 corner/midpoint constitutive checks agree with those bounds,
  the epoxy/WC anchor is strictly inside M, and the equal-density/equal-shear
  locus is excluded. The current 2% anchor's exact transport margin is
  negative on M and at a displayed corner; this is not a physical no-gap proof.
- `smoke-positive.json`: the original small-domain family still certifies
  **2/125**, using **5,935,819,109** work units in **28.74 s**.
- `benchmark-M-rejects-smoke.json`: the same family on M returns
  `invalid-certificate` specifically for failed material-parameter transport.
- `resource-exhaustion.json`: `--work 1` returns `valid:null`, inconclusive.
- `two-reference-default-budget.json`: two separately indexed copies of the
  same anchor certify the same smoke score, using **11,871,638,215** work
  units in **61.79 s**, under the new **20,000,000,000** default. This exercises
  two independent reference replays, not two new physical designs.
- `controls-summary.json`: all four real CLI outcomes match expectations.

Reproduce from the package root, using Python with NumPy/SciPy for tests:

    python3 -m unittest discover -s tests -v
    python3 validation/benchmark-M/diagnose-domain.py
    python3 validation/benchmark-M/run-controls.py

The native binary must already be built as documented in the package README.
The control runner creates private temporary copies for its two-reference
case; their paths in receipts are historical execution locations. Their
input bytes are the retained cube inputs, and `two-reference-family.json`
records the modified family. Every positive receipt records the exact input,
verifier source and native binary fingerprints. Wall times are this host's
measurements, not universal performance guarantees.
