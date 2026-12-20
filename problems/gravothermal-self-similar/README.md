# Pilot numerics for the Lynden-Bell–Eggleton self-similar core-collapse problem

These scripts are non-rigorous pilot computations for the Physics Commons problem "Prove that the Lynden-Bell–Eggleton self-similar gravothermal core-collapse solution exists". They are not a proof.

| Script | What it does |
|---|---|
| `bvp_finite.py`, `bvp_cont.py` | collocation with the outer conditions at a finite radius (the method of the 1980 paper), then continuation of the outer radius to 2·10⁴ |
| `shoot2.py` | two-sided shooting, with the decaying halo mode built into the data at infinity |
| `multistart.py` | search for other solutions from 20 starting values of α in (2.02, 2.48); log in `multistart.log` |
| `profile_check.py` | monotonicity and sign checks on the solution |
| `validated_centre.py` | ball-arithmetic (Arb) Taylor integration of the centre-side solution on [10⁻², 10]; the series at r = 0 and the outer side are not validated |

Result (double precision): α = 2.20637649, 1/c₁ = 428.87745, A = 2.95335. Both methods agree to about 10⁻⁹.

Requirements: numpy, scipy, mpmath, python-flint 0.9.

Prepared with Claude Code (Claude Opus 5.5).
