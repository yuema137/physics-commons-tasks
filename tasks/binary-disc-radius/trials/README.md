# Actual trial submissions

Run from the task directory:

```sh
python3 trials/run_trials.py
```

The script constructs complete `packing.json` files on its own and invokes
`python3 verifier/check.py DIRECTORY` in separate processes. It does not
import the checker, call unit tests, or copy the packaged example files.
`results.json` records the command, expected fields, actual JSON verdict,
exit code, whether those fields matched, and elapsed wall time for every
case. Each `submissions/CASE/` directory retains the actual input,
command and captured stdout/stderr.

For a readable summary of the executed outcomes, see
[实际试做结果](RESULTS.zh.md).

| Trial | Reason for trying it | Expected outcome |
| --- | --- | --- |
| `square-positive` | Large discs at side-2 square-grid corners, r=0.4 discs at square centers | Legal and above hexagonal density; known construction |
| `boundary-overlap` | Side-3 cell, centers at fractional (0,0) and (0.99,0) | Rejected: the periodic copy is only 0.03 away, below radius sum 1.4 |
| `legal-dilute` | The square arrangement with side length increased to 3 | Legal, but density below the target |
| `published-near-endpoint` | Independently reconstruct the published four-disc family at r=0.6457072159 | Legal and just above hexagonal density; no improvement of the published endpoint |
| `published-family-larger-r` | Increase r in that same family to 0.645708 | Legal, but density below the target |

The first three cases have elementary geometric predictions before the
checker is run. In the boundary-overlap trial the two listed centers are
2.97 apart inside the cell, so testing that cell alone would miss the
collision. Periodic repetition puts a small-disc center at x=-0.03 beside
the large disc at x=0.

For the last two trials, the creator independently reconstructed Fernique's
published tangent-circle family using the formulas in
`docs/verification.md`, then rounded an expanded arrangement to rational
input. The checker makes the exact legality and density decisions.

These are actual trial answers with known expected behavior. They are not
new packing discoveries. The larger-r trial shows why merely increasing
the radius in an existing design can fail; it does not rule out another
design at that ratio. See `results.json` for the executed outcomes and
recorded durations, rather than treating this table as execution evidence.
