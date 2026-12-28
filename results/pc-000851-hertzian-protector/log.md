# Research summary — 28 December 2026

This is a retrospective summary, not a session transcript.

1. Compared the elastic P1-19 statement with the approaches of Titov, Tang (damped model) and Kuang, cited in the proof. Distinguished the design benchmark from a universal lower bound.
2. Compared single-threshold and two-threshold impulse bounds. Retaining a separate threshold for the three largest beads permits a stronger estimate without fixing their positions. Combined prefix mass deficits with an adjacent-bead compliance correction.
3. Reworked the determinant identity, mass maximization and whole-step comparison explicitly rather than assuming the earlier verification covered them.
4. Ran `python3 -IB certificate.py` across 61 mass cells using three geometry bounds per cell. The tightest cell was [6.52, 6.56]. The displayed minimum margin was 0.12588162582969525. No trajectory simulation enters the bound.
