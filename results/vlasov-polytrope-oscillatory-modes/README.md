# Undamped oscillatory modes around isotropic polytropes (computer-assisted)

**Result.** Take the spherically symmetric gravitational Vlasov–Poisson system, linearized around the isotropic polytrope f₀ = (E₀ − E)₊^k. For each

    k ∈ {1/10, 1/2, 1, 11/10, 6/5, 61/50, 611/500}

and every cut-off energy E₀ < 0, the linearized operator L = −T² − R has an eigenvalue below its essential spectrum. In particular, the linearized system has a time-periodic (undamped) solution. The claim is robust (margin ≥ 1 %) for k ≤ 6/5. At 61/50 and 611/500 the margins are 1.2 × 10⁻³ and 2.1 × 10⁻⁴; they are still rigorous, but thin.

**Context.** Straub (Physica D 470 (2024)) states that undamped oscillations "cannot yet be rigorously proven" for any steady state of this form. His numerics find undamped oscillations for k ≤ 1.2 and damping for 1.3 ≤ k ≤ 3; k = 1.25 is left unclassified. Earlier rigorous results either are conditional (Hadžić–Rein–Straub, ARMA 243 (2022), under a period-monotonicity assumption) or assume a central point mass (Hadžić–Rein–Schrecker–Straub, ARMA 249 (2025)). To our knowledge this is the first rigorous existence result for an oscillatory mode around an isotropic polytrope. It covers discrete values of k, not intervals. The damping side (k ≥ 1.3) is not addressed.

**Method.** The proof (`PROOF.txt`) uses the variational principle of Straub's thesis (Lemma 4.5.16): an eigenvalue exists below inf σ_ess = 4π² / sup T² as soon as some trial function has Rayleigh quotient below that value. Every quantity is enclosed in Arb interval arithmetic (python-flint 0.9, 128 bits):
- the steady state, by validated Taylor integration;
- an upper bound on the radial period sup T, via a Peano-kernel lemma;
- the Rayleigh quotient of a frozen trial function (`trial_k*.json`, checksums in `trials.sha256`).

**Reproduce.**

    pip install python-flint==0.9.0
    sh run_all.sh          # about 1 min; prints PROVED=True and the margin for each k

`run_log.txt` is the reference output.

**Audit.** Two independent reviews were made; their scripts and logs are in `audit/`.
- The first review found a fatal bug, now fixed: python-flint's default `ctx.cap = 10` silently truncated power series. The code now sets the cap explicitly and asserts it.
- The second review found no fatal issue. It checked every integration step, compared against 40-digit reference values, and confirmed `run_log.txt` digit for digit. Its remaining comments are wording and robustness items. One example: the guards are `assert` statements, which `python -O` would strip, so the certificate must not be run under `-O`.

Status: recorded here as our own result; it has not been submitted to a journal.

Prepared with Claude Code (Claude Opus 5.5).
