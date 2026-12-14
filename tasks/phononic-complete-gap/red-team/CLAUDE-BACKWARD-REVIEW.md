Showing 1 of 46 activities (limited to 1)

I found no concrete soundness defect in the backward-error path. The coefficient inequality holds, the Rust recurrence matches the derivation, and the one-sided spectral step is correct. What remains are trust-base and success-margin caveats, plus the main-command acceptance, which has not happened yet.

Scope: I read `docs/cell-bracket.md`, `native/inertia.rs` (the symbolic phase and `backward_numeric`), the `native_inertia`/`verify_inertia` functions in `verifier/cr_bounds.py`, and the cell-bracket path in `verifier/check.py`. I checked them by hand only; I did not build or run anything.

## Coefficient inequality: correct
- With m = 2N+1, v = 2u, 2mu < 1/8 and v < 1/8: γ_m(v) ≤ (16/7)mu.
- The substitution coefficient satisfies (γ_m(v)+v)/(1−v) ≤ (8/7)((16/7)mu + 2u) = (128/49)mu + (16/7)u.
- That is below (4m+12)u = (8N+16)u = qu, which is at most Γ = qu/(1−qu). The γ_m(v) coefficient alone is also below Γ.
- The side condition 2mu < 1/8 follows from qu < 1/4, because (4N+2)u < (8N+16)u/2.

## Recurrence matches the derivation
The kernel is Davis's up-looking LDL: a sparse triangular solve for row k, then l_ki = ŷ_i/d_i and d_k = a_kk − Σ l_ki·ŷ_i. I re-derived the residuals.

- **Off-diagonal (k,i), i<k.** The residual a_ik − (LDLᵀ)_ki splits into three parts:
  - the error in computing ŷ_i, bounded by γ_{t+1}(v)(|a_ik| + Σ_p|l_ip ŷ_p|);
  - the division error ŷ_i − l_ki d_i, at most v/(1−v)·|l_ki d_i|;
  - the substitution terms Σ_p l_ip(ŷ_p − l_kp d_p).
  Using |ŷ_p| ≤ |l_kp d_p|/(1−v), the total is at most γ|a_ik| + ((γ+v)/(1−v))·Q_ik, with Q = |L||D||Lᵀ|. This matches the document.
- **Diagonal.** The same argument applies: each product fl(l_kp·ŷ_p) is counted in the summation model, and the substitution term contributes |l_kp|² |d_p| v/(1−v).
- **Symmetry.** Both A0 and LDLᵀ are symmetric, so bounding the lower triangle suffices. Wherever Q_ik = 0, (LDLᵀ)_ik is exactly zero.
- **Norm code.**
  - `column_sums` starts at 1.0, which accounts for L's unit diagonal. The steps then compute |L|ᵀ·1, |D|·r and |L|·w, each rounded upward.
  - |A0| and the conversion widths are added to both rows of every off-diagonal entry.
  - η = (8N+16)·2⁻⁵³ is computed with upward rounding, and the code requires η < 1/4. The denominator is rounded down, so Γ is rounded up.

## IEEE, underflow and structural reach
- **Relative-error model.**
  - Subnormal and non-finite results abort, and so does a product or quotient that underflows to zero from nonzero operands.
  - A subtraction that returns exactly zero is exact: two finite binary64 numbers cannot have a nonzero sum that rounds to zero.
  - An exact result just below 2⁻¹⁰²² that rounds to a normal number has relative error at most about u, so v = 2u covers it.
- **No skipped updates.** The run-time checks reject:
  - any update outside the current reach, at or beyond k, or into an already-consumed workspace entry;
  - a reach node processed twice;
  - an uncleared workspace;
  - mismatched symbolic and numeric column counts.

  The validity of the residual bound needs exactly these checks, and the symbolic elimination tree itself does not have to be trusted.
- **Input and shift.**
  - Every exact entry of H−cI, including all diagonals, is enclosed using exact `Fraction` comparisons. Missing diagonals become −c.
  - Using the lower endpoints is legitimate.
  - Each width is rounded upward, so ‖H−cI−A0‖₂ is at most the reported conversion norm.
  - The shift passed to Rust is a checked lower bound on c, and the strict comparison `error_bound < shift_lower` is correct.

## One-sided spectral implication: correct
1. H − LDLᵀ = cI + (H−cI−A0) + (A0−LDLᵀ), which is at least (c − e0 − Γ(‖A0‖∞ + ‖Q‖∞))·I, and that is strictly positive.
2. Weyl's inequality then gives λᵢ(H) > λᵢ(LDLᵀ) for every i. L is unit lower-triangular and D has no zero entries, so by Sylvester's law neg(H) ≤ neg(D). It also follows that H has no extra zero eigenvalues.
3. M_CR is positive definite: each element mass ρV(9I−J)/20 has eigenvalues ρV/4 and 9ρV/20, and every degree of freedom belongs to some element. So neg(H) equals the number of CR eigenvalues below σ, i.e. λ_h,j+1 ≥ σ.
4. The Liu bound then gives λ_{j+1}^{b,free} ≥ σ/(1+C²σ) = b².

I re-checked the document's (e − Cλ)² ≥ 0 expansion. It is valid, and 1 − Ce > 0 because e² ≤ λ.

Classifying the early `factor_negative_cap` exit as Invalid is consistent with the checker's convention that a certificate "does not establish the claim". It is not presented as an exact inertia result.

## Release-critical caveats (none is a soundness defect under the stated assumptions)
1. **Trust in the floating-point environment.**
   - Build `inertia_native` from source inside the release container, with a pinned rustc on an x86_64-SSE2 or aarch64 target (never 32-bit x87), and record its hash. Python currently runs whatever binary is present.
   - Flush-to-zero or denormals-are-zero modes would break the subtraction case: a subnormal difference flushed to 0 passes `regular(·, false)`. A startup self-test, for example checking that `f64::MIN_POSITIVE/2.0 != 0`, would make the gradual-underflow assumption checkable.
2. **Success margin.** At N = 102,312, Γ ≈ 9.1×10⁻¹¹.
   - With c = 10⁻⁵, the run passes only if ‖|L||D||Lᵀ|‖∞ stays below about 10⁵. Pivot growth from near-singular pivots during an indefinite elimination could exceed that; the result would then be inconclusive, not unsound.
   - Cheap remedies:
     - an exact symmetric power-of-two diagonal scaling (a congruence, so inertia is unchanged);
     - a different ordering;
     - a tighter γ based on the actual number of terms per entry rather than 8N. That would need its own short proof.
   - Separately, c must stay below the smallest positive Euclidean eigenvalue of H, roughly (λ_h,7 − σ)·(mass per degree of freedom), or the proposal will hit the negative cap.
3. **Acceptance evidence.** No positive control has passed yet. Before anything is marked complete:
   - the full `check.py` run must return `valid: true` with explicit `--seconds`/`--work` budgets and recorded CPU time, memory and certificate size;
   - an offline Docker replay is needed;
   - negative controls are needed: a shift larger than the error allowance, a corrupted diagonal, μ0 > μ_min, and an oversized C².

The certified gap still refers to the full Bloch spectrum. The bracket is one sufficient certificate, the point-cover route remains available, and the 1/50 score is a positive control, not a reference threshold.
