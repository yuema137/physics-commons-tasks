# Research summary — 28 December 2026

Retrospective summary, not a session transcript. Compared Peled–Spinka (66) and Kuang's three-color gluing result, linked in the proof. The biclique argument uses opposite indicators to make the two cross terms have nonnegative covariance. A separate approach for laminar neighborhoods counts completions conditional on the ancestor palette and then samples indicator states monotonically.

`python3 -IB check.py` checked the 42 and 420 proper colorings of the two $K_{3,3}$ cases, including single-bit conditioning, and four-point events in a glued example with 10,404 colorings. `python3 -IB laminar.py` compared six finite distributions for three through five colors. The four-site checks use all upsets, the five-site checks use four-point events. Crossing neighborhoods need not admit the forest recursion.
