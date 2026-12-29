# PC-6259: A smooth billiard deformation preserving infinitely many selected rational caustics

[Problem](https://openrsi.foundation/openrsi-physics/commons/p/PC-006259/) · partial result

Read [R4](6259-proof-r4.md), [R5](6259-proof-r5.md) and the mandatory [R6 amendment](6259-proof-r6.md) together. Use decreasing s in R4 §2. R6 supersedes the neighborhood prescription in R4 §6 (line 131) and R5 §4: finite orders may vary by label, uniformly over the compact parameter. Run `python3 -W error 6259-check-r5.py` and compare with `6259-check-r5-clean.log` up to timestamps and rounding. `6259-audit-r5.py` is an optional online source locator, not a checker. `source-checks.txt` retains only dated source requests. A warning from an earlier numerical implementation is shown in the trace; the corrected calculation uses edge differences.

The argument uses the cited tame inverse and submersion theorems. It does not treat every starting table, arbitrary prescribed finite sets, or analytic regularity. The finite checks do not establish existence.

AI-generated research and proof. The accompanying timestamped excerpts are selective, not a complete session export. Search responses, private metadata, unrelated operations and superseded draft text are omitted. Patch excerpts retain selected added lines from the supplied manuscripts or code; filenames are normalized. Earlier exploratory steps are not final claims. See [log.md](log.md) and [research excerpts](trace/research.jsonl).
