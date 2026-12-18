import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1.26

theorem statement
    (m k T : ℝ) (x v a : ℝ → ℝ)
    (hm : 0 < m) (hk : 0 < k) (hT : 0 ≤ T)
    (hx : ∀ t ∈ Set.Icc 0 T, HasDerivAt x (v t) t)
    (hv : ∀ t ∈ Set.Icc 0 T, HasDerivAt v (a t) t)
    (hF : ∀ t ∈ Set.Icc 0 T, m * a t = -k * v t)
    (hv0 : v 0 = 1000)
    (hvT : v T = 900)
    (hd : x T - x 0 = 1200) :
    {r : ℝ | ∃ n : ℤ, r = (n : ℝ) / 100 ∧
      ∀ j : ℤ, |T - r| ≤ |T - (j : ℝ) / 100|} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (m k T : ℝ) (x v a : ℝ → ℝ),
      0 < m ∧
      0 < k ∧
      0 ≤ T ∧
      (∀ t ∈ Set.Icc 0 T, HasDerivAt x (v t) t) ∧
      (∀ t ∈ Set.Icc 0 T, HasDerivAt v (a t) t) ∧
      (∀ t ∈ Set.Icc 0 T, m * a t = -k * v t) ∧
      v 0 = 1000 ∧
      v T = 900 ∧
      x T - x 0 = 1200 := by
  refine ⟨(12 : ℝ), (1 : ℝ), (12 : ℝ) * Real.log (10 / 9 : ℝ),
    fun t : ℝ => (-12000 : ℝ) * Real.exp (-(1 / 12 : ℝ) * t),
    fun t : ℝ => (1000 : ℝ) * Real.exp (-(1 / 12 : ℝ) * t),
    fun t : ℝ => (-(250 / 3) : ℝ) * Real.exp (-(1 / 12 : ℝ) * t), ?_⟩
  have hexp : Real.exp (-(1 / 12 : ℝ) * ((12 : ℝ) * Real.log (10 / 9 : ℝ))) = 9 / 10 := by
    have h1 : -(1 / 12 : ℝ) * ((12 : ℝ) * Real.log (10 / 9 : ℝ)) = -Real.log (10 / 9 : ℝ) := by
      ring
    rw [h1, Real.exp_neg, Real.exp_log (by norm_num : (0 : ℝ) < 10 / 9)]
    norm_num
  refine ⟨by norm_num, by norm_num, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · exact mul_nonneg (by norm_num) (Real.log_nonneg (by norm_num))
  · intro t _
    try dsimp only
    have h1 : HasDerivAt (fun s : ℝ => -(1 / 12 : ℝ) * s) (-(1 / 12 : ℝ) * 1) t :=
      (hasDerivAt_id' t).const_mul (-(1 / 12 : ℝ))
    have h2 := h1.exp.const_mul (-12000 : ℝ)
    convert h2 using 1
    ring
  · intro t _
    try dsimp only
    have h1 : HasDerivAt (fun s : ℝ => -(1 / 12 : ℝ) * s) (-(1 / 12 : ℝ) * 1) t :=
      (hasDerivAt_id' t).const_mul (-(1 / 12 : ℝ))
    have h2 := h1.exp.const_mul (1000 : ℝ)
    convert h2 using 1
    ring
  · intro t _
    try dsimp only
    ring
  · try dsimp only
    simp [Real.exp_zero]
  · try dsimp only
    rw [hexp]
    norm_num
  · try dsimp only
    have h0 : -(1 / 12 : ℝ) * 0 = 0 := by ring
    rw [hexp, h0, Real.exp_zero]
    norm_num

end PA
