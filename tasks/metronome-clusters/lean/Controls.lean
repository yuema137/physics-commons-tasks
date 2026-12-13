import Definitions

namespace Metronome

theorem denominator_positive {n : ℕ} (y : State n) : 0 < denominator y := by
  have h : 0 ≤ ∑ i : Fin n, (Real.sin (y.2.1 i)) ^ 2 :=
    Finset.sum_nonneg (fun i _ => sq_nonneg _)
  exact lt_of_lt_of_le (by norm_num : (0 : ℝ) < 1) (le_add_of_nonneg_right h)

theorem reset_requires_threshold {a w : ℝ}
    (h : Reset a w .pushPositive .waitNegative) : a = gamma := by
  have hh : a = gamma ∧ 0 < w := by simpa [Reset] using h
  exact hh.1

theorem zero_state_field {n : ℕ} :
    field (0 : State n) (fun _ => Mode.waitPositive) = 0 := by
  ext i <;> simp [field, baseAcceleration, residual, torque, denominator]

theorem incomplete_schedule_rejected {n : ℕ} (p : Path n)
    (h : p.knots = fun _ => 0) : ¬ IsSolution p := by
  intro hp
  have hh := hp.2.1 (by decide : (0 : ℕ) < 1)
  simp [h] at hh

noncomputable def rest (n : ℕ) : Path n where
  mechanical := fun _ => 0
  controller := fun _ _ => .waitPositive
  knots := fun k => k

theorem rest_is_solution (n : ℕ) : IsSolution (rest n) := by
  refine ⟨by simp [rest], ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro a b hab
    change (a : ℝ) < (b : ℝ)
    exact_mod_cast hab
  · intro t
    obtain ⟨k, hk⟩ := exists_nat_gt t
    exact ⟨k, hk⟩
  · exact continuous_const.continuousOn
  · intro k t ht
    rfl
  · intro k t ht i
    simp [rest, ModeAdmissible]
  · intro k t ht
    change HasDerivAt (fun _ : ℝ => (0 : State n))
      (field 0 (fun _ => Mode.waitPositive)) t
    rw [zero_state_field]
    exact (hasFDerivAt_const (𝕜 := ℝ) (0 : State n) t).hasDerivAt
  · intro k i
    exact Or.inl rfl

theorem rest_not_seven (T : ℝ) : ¬ SevenClusters (rest 7) T := by
  intro h
  obtain ⟨phase, hzero, hinj, hmem, hshift, hminimal, hpositive, hnegative, hbound⟩ := h
  obtain ⟨t, ht, hh⟩ := hpositive
  have hg : 0 < gamma := div_pos Real.pi_pos (by norm_num)
  have hh' : gamma < 0 := by simpa [rest] using hh
  exact (lt_irrefl 0) (lt_trans hg hh')

theorem old_wait_at_upcrossing_not_initial_data {w : ℝ} (hw : 0 < w) :
    ¬ RightModeAdmissible 0 w .waitPositive := by
  simpa [RightModeAdmissible] using (not_lt_of_ge (le_of_lt hw))

theorem new_push_at_upcrossing_is_initial_data {w : ℝ} (hw : 0 < w) :
    RightModeAdmissible 0 w .pushPositive := by
  exact Or.inr (Or.inl ⟨rfl, hw⟩)

theorem old_push_at_positive_threshold_not_initial_data {w : ℝ} (hw : 0 < w) :
    ¬ RightModeAdmissible gamma w .pushPositive := by
  have hg : 0 < gamma := div_pos Real.pi_pos (by norm_num)
  simpa [RightModeAdmissible, ne_of_gt hg] using (not_lt_of_ge (le_of_lt hw))

theorem new_wait_at_positive_threshold_is_initial_data {w : ℝ} :
    RightModeAdmissible gamma w .waitNegative := by
  exact Or.inl (div_pos Real.pi_pos (by norm_num))

theorem general_denominator_positive {n : ℕ} (a : Parameters)
    (ha : a.Physical) (y : State n) : 0 < General.denominator a y := by
  unfold General.denominator
  exact add_pos_of_pos_of_nonneg ha.2.1
    (mul_nonneg (le_of_lt ha.1) (Finset.sum_nonneg (fun i _ => sq_nonneg _)))

end Metronome
