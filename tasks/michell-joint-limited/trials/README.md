# Actual trial submissions

```sh
python3 trials/run_trials.py
```

The script writes complete `truss.json` files under `submissions/CASE/`.
Each force set comes from its own exact equilibrium solver, not from the
verifier. It runs `python3 verifier/check.py DIR` as a separate process and
records the command, expected fields, actual JSON verdict, exit code and time
in `results.json`.

| Trial | What it is | Expected |
| --- | --- | --- |
| `two-bar` | Pins joined straight to the load | valid, 3 joints, V = 52 exactly |
| `grid-four-joint` | Hand-made 4-joint truss, top node (5/2,7/2) | valid, 4 joints |
| `crossing-counted` | Each pin joined to the far one of two nodes; bars cross at (5/4,5/2) | valid, 5 nodes + 1 crossing = 6 joints |
| `published-k3/6/9/11` | Exact rebuilds of published layouts | valid, k joints, no improvement |
| `internal-pilot-k9`, `internal-pilot-k10` | Internal pilot designs (not published records) resubmitted | valid, k joints; beat the published thresholds but not themselves |
| `pilot-k10-rerounded` | k = 10 pilot design re-rationalised, volume about 2·10⁻¹² lower | valid, but not an improvement: the internal threshold needs a 10⁻⁶ relative margin |
| `esm6-labels-as-listed` | 6-joint Online Resource file without the support-label correction | valid but 3 crossings: 9 joints, V ≈ 116.5 |
| `unbalanced` | Published 6-joint design, one force density +1% | invalid (equilibrium) |
| `outside-domain` | Node at y = 4.6 | invalid |
| `bar-through-node` | Balanced, but a bar passes through a node | invalid |
| `duplicate-bar` | Same node pair twice | invalid |
| `malformed-floats` | JSON numbers instead of rational strings | invalid |
| `inconclusive-denominators` | Balanced, coordinates with coprime 240-bit denominators | inconclusive (common denominator > 4096 bits) |

"Overstressed" has no counterpart: areas are not submitted. Each bar gets
the minimum area |f|/σ, so the reported volume already includes the stress
limit (see `docs/verification.md`).
