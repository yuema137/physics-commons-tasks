# PC-90025: Degree-six cosine slices

Read [the proof](oscillation.md). Place `audit.py`, `verify.py`, `load.json` and `friction.json` from [Zhang and Cui's archive](https://github.com/DelicateNorman/pc-90025/tree/405a5d1b31dd20d952fca216844e39ca2ac3256f) beside [replay.py](replay.py). These external files are not redistributed here (code Apache-2.0, data CC BY 4.0).

Run `python3 -I vertices.py` and `python3 -I replay.py --audit` with Python 3.9+ and assertions enabled. [Vertex enumeration](vertices.py) and the audit use only the standard library. The alternative `python3 replay.py` requires NumPy.

AI-generated partial result. [Work summary](log.md).
