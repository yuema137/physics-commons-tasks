# Work summary — 28 December 2026

Retrospective summary, not a transcript. Starting from Zhang and Cui's marginal bound, separated the nonzero first-site shifts into two pairs. For the three-plus-two partition this makes a bound on the second shift sufficient. For four-plus-one the tangent alone falls short; the lag-two autocorrelation inside the first shift supplies the missing amount.

Numerical exploration used Python and NumPy. The slopes and polynomial minima were recomputed with exact rational arithmetic using `fractions.Fraction`. The proof gives the rational inputs and intermediate values.
