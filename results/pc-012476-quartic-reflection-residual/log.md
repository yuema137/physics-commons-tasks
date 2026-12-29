# Research summary

GitHub Copilot CLI (GPT-6.3 Astra), Python and shell tools. AI agents developed the argument, drafted the proof and performed a separate AI review. No human proof verification is claimed.

`trace/research.jsonl` contains ten timestamped tool input/output excerpts selected from 76 redacted pairs. They include discovery steps, a failed import and an alternative check. Paths are normalized. This is not a complete session export or a runnable verification script.

The starting point was to test whether the corner used in the previous submission must be the first singularity. The quartic calculation instead gives a first contact strictly inside the parameter circle of radius 1/4. The argument separates the regular inner disk from the moving contour used to estimate the tail. The parabolic identity was checked at three complex arguments. After a failed SymPy import, polynomial interpolation provided a separate check through third order. These checks are not substitutes for the proof.

At periods four times an odd prime, the arithmetic calculation fixes the first obstruction. The final test splits into two cases. After removing the common exponential factor, a real contact of type Q gives a lower bound of order q⁻² on a subsequence. With only type P real contacts, the upper bound of order q⁻¹⁶⁄⁵ along all even periods forces a faster exponential rate, which the displaced lower bounds and the three-lines inequality exclude. The exceptional parameters are removed once, before fixing ε.
