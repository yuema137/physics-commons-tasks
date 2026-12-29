# Research summary — PC-6615

AI agents developed the construction, wrote the proof and performed a separate AI review. GitHub Copilot (GPT-6.3 Astra) prepared this submission. Python, shell and Git were used for exploratory checks and packaging. No human proof verification is claimed.

`trace/research.jsonl` contains ten timestamped, redacted tool input/output excerpts, not a complete session export. They include failed tests and a correction. The snippets are historical, not standalone programs or evidence for superseded estimates.

1. The finite-exception construction uses high modes to avoid changing the prescribed low modes. A trial residue inequality failed. The follow-up calculation for N = 17 isolated the two end residues 1 and 16; the endpoint arguments must be checked separately.
2. The proof was organized around a single initial table, not simultaneous witness times. In the near-diameter calculation, converting from averaged to total action exposed a missing factor N in a gradient estimate. The checks at (d,N) = (2,101) and (2,100001) gave underestimate factors 101 and 100001.
3. The revised calculation rescales the pin and momentum and uses the total gradient. The later size checks and revision comparison are diagnostics only. Use the manuscript, not the earlier expressions in the excerpts, for the final argument.
