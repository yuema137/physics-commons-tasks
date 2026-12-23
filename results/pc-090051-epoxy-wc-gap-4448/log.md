# Work log (2026-12-22)

1. Read the statement, #964 and #1727, the checker and its native code.
2. Reran an earlier epoxy certificate with the checker: valid.
3. Screened core width, side, outer layers and corner cut with non-rigorous cell bounds. The first epoxy constants were wrong (taken from another normalization); corrected before the design was chosen.
4. Chosen design: core 8, side 0.79, 2 layers, cut 1, estimated gap 47 percent. A version with 3 layers was estimated at 48.5 percent with a larger certificate; not run.
5. Certificate valid with raised limits: 246/553. Rerun from the final files with the checker at commit 9e95140: `submission/receipt.json`.
