# Work log

Compared the problem's qualitative narrow-window condition with the
order-h example in PCR-9123. Chose an even quadratic reweighting, then
added a linear correction to center each finite spectrum exactly.
Used Küster (4.58) to pass from smooth tests to interval moments and
bounded a noncommuting perturbation in operator norm. Following
independent AI review, made multiplicities, symbol errors and the
slow-width extension explicit. GitHub Copilot (gpt-6.3-astra) assisted
with the proof. No human expert review is claimed.
