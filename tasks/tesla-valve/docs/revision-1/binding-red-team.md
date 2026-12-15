# Independent audit of #894 benchmark revision

Scope: read-only review of the new external Reynolds binding, receipt semantics, seven benchmark tests, the unchanged generic Lean claim/generator, and the five task/verification/literature explanations plus `task.json`. No live issue, canonical file, or historical receipt was edited by this audit.

## Conclusion

No new false acceptance found in the benchmark binding or track split. The fixed-Re shape optimization remains the substantive research comparison; the arbitrary-Re strict-rectification result is described as a certification milestone rather than a discovery of physical rectification. Geometry admission is unchanged. The documentation correctly distinguishes the arbitrary-Re Poiseuille formulas from the complete `.01` primary-branch certificate, and does not claim a complete Re10 reference.

The exact external Reynolds value is parsed separately, checked against the candidate before proof compilation, and identified canonically in successful receipts. Equivalent rational encodings normalize to the same operating condition. An omitted benchmark intentionally selects the non-ranked certification track; explicit null/malformed inputs reject rather than default. A valid D1 control has `existence_target_met:false`; a failed proof has no optimization score. The evaluator must retain control of the benchmark file and invocation, as the docs state.

The unchanged `ContinuumClaim` accepts any positive real Reynolds parameter, and `instance_source` inserts the exact candidate Reynolds value into that claim. Therefore Re10 proofs are genuinely permitted; the small-Re sufficient estimate used by the bundled control is not a global verifier restriction.

## One requested wording correction

Several documents say that `D−1 begins at cubic order`. This should say `D−1=O(Re³)` in the regular expansion, or that cubic order is the earliest possible nonzero order. Straight or symmetric channels can have zero asymmetry at every order. This is a wording correction, not a flaw in the proof checker. Parent notified before finalization.

## Executed checks

- `python3 -m unittest discover -s research/iypt-batch/tasks/tesla-valve/tests -v`: **19 passed**.
- Actual CLI: `.01` primary-Poiseuille candidate plus external `benchmarks/re10.json`: **exit 1**, `valid:false`, `status:not_verified`, `submitted Reynolds parameter does not match the external benchmark`.
- Positive Lean/Docker replays are being performed separately by the implementation owner; this audit does not claim to have rerun them.

No new physics, branch theorem, numerical design performance, or proof at Re10 was established by this review.

Implementation resolution: the requested small-Re wording was changed to `D−1=O(Re³)`, with the first possible nonzero order cubic or higher. No mathematical model change was needed.
