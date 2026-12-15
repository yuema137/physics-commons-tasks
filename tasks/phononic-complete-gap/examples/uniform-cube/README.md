# Uniform material-domain guarantee: smoke test only

Run `python3 verifier/check_uniform.py examples/uniform-cube --domain instances/uniform-cube-domain.json`.

The exact parameter box contains all REAL points within the stated bounds
around the retained epoxy/WC pair. Both leaves use the classical cube and
its complete certified anchor. Energy/mass comparison proves the interval
(4.96,5.04) for every parameter point, giving a uniform relative width 2/125.
Only one expensive anchor is verified; the two leaves reuse it.

This small box is strictly a positive smoke-test fixture. It is not a research
benchmark, a globally optimal design or a new optimized scientific result.
The initial research benchmark is M in
[`uniform-benchmark-M.json`](../../instances/uniform-benchmark-M.json).
The supplied family does not establish a positive guarantee on M.
Do not compare or rank the smoke-test score against a benchmark-M score.
