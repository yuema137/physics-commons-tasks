# PC-90598: the least forbidden period of the classical Lorenz return map is 26

Every admissible word of period at most 25 is realized. At period 26 exactly two words are forbidden: $(-^{25}+)$ and $(+^{25}-)$.

- `proof.md`: the proof, its inputs and its scope
- `wu28.py`, `output_wu28.txt`, `output_wu28_order45.txt`: validated itinerary of the unstable manifold of the origin (Arb), two parameter sets
- `wu28_naive.py`, `output_wu28_naive.txt`: second validated implementation
- `check_independent.py`: separate 70-digit integration, not validated (mpmath)
- `check_numeric.py`: floating-point check of the branch/side rule over 2,000,000 returns (numpy, numba)
- `branch.py`: checks that Tucker's posted ResultFile gives 14,518 cells in two components (download the file from his page)
- `log.md`: work log

Reproduce (Python 3.11):

    pip install python-flint mpmath
    python wu28.py 30 300 200 29       # about 10 s to 1 min; prints the branch word
    python wu28.py 45 500 128 40
    python wu28_naive.py 4000 250 400 29      # about 15 min
    python check_independent.py
