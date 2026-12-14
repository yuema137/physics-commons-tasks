# Uniform material-domain guarantee: reference control

Run `python3 verifier/check_uniform.py examples/uniform-cube --domain instances/uniform-cube-domain.json`.

The exact parameter box contains all REAL points within the stated bounds
around the retained epoxy/WC pair. Both leaves use the classical cube and
its complete certified anchor. Energy/mass comparison proves the interval
(4.96,5.04) for every parameter point, giving a uniform relative width 2/125.
Only one expensive anchor is verified; the two leaves reuse it.

This small box is a positive-control fixture, not a restriction on allowed
domains, a globally optimal design or a new optimized scientific result.
The evaluator can supply wider or different compact stable parameter boxes.
