# PC-90030: A nonlinear mixing-energy exclusion up to 1.17e-10 by time-dependent buoyancy scaling

Read [the proof](proof.txt). Use the fixed sources [T] and [Z] in the proof. Place `verify.py` from [Z] beside `certificate.py` and `certify.py`, `metric.py`, `thermal.py` from [T] in `upstream/`. These external files are not redistributed. Run `OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 python3 -B certificate.py` with assertions enabled. Require successful certification of all 2800 pencils. `diagnostic.py` is an optional floating-point cross-check, not a proof.

AI-generated partial result. [Work summary](log.md).
