# Sharp bound on the mean of x²z in the classical Lorenz system

For the Lorenz system x' = 10(y − x), y' = 28x − y − xz, z' = xy − (8/3)z, every trajectory satisfies

    limsup_{T→∞} (1/T) ∫_0^T x(t)² z(t) dt ≤ 1944,

with equality on the nonzero equilibria (±6√2, ±6√2, 27). So 1944 is the sharp upper bound.

Goluskin proved the bound 1944 × 1.0000003 (J. Nonlinear Sci. 28 (2018) 621–651, arXiv:1610.05335, Sec. 4.2.1) and wrote "We have not proved analytically that V of degree 8 indeed yields U*=1". Oeri & Goluskin (arXiv:2302.14525, 2023) still list x²z outside the moments proved to be maximized at the equilibria.

## Certificate

`certificate_8.json` gives a degree-8 polynomial V with rational coefficients (written out in the original variables in `V_x2z.txt`) such that

    S = 1944 − x²z − f·∇V = Σ_blocks (Bᵀm)ᵀ W (Bᵀm),

where f is the Lorenz vector field and the rational Gram blocks W (18×18 and 15×15) are positive definite. Hence S ≥ 0 everywhere.

Along any trajectory, the mean of f·∇V is (V(T) − V(0))/T, which tends to 0 because every Lorenz trajectory is bounded. Taking time averages of S ≥ 0 therefore gives the bound.

## Verification

    python verify.py certificate_8.json

The check runs in about 3 s in exact rational arithmetic and uses sympy only. It:
- rebuilds V;
- recomputes 1944 − x²z − f·∇V symbolically;
- checks the identity with the Gram form exactly;
- checks positive definiteness of both blocks by exact LDLᵀ.

## How it was found

The certificate was found with a degree-8 SDP, after reducing by the (x, y) → (−x, −y) symmetry and imposing the forced zeros of S at the equilibria (facial reduction). The numerical solution was then rounded and projected to an exact rational certificate. The pipeline is `setup_sos.py`, `facial_minU.py`, `round_project.py` and `export_json.py`. Degrees 4 and 6 are insufficient.

`identities.py` checks the averaging identities that reduce the other equilibrium-maximized quartic moments (x², xy, xyz, xyz²) to the known sharp bounds on z, z² and z³.

Prepared with Claude Code (Claude Opus 5.5).
