import Mathlib

open Real

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ :=
  fun t => (1 / (3 - Real.exp 1)) * (2 * Real.exp t - Real.exp 1 + 1)

theorem statement :
    ∀ u : ℝ → ℝ,
      (Differentiable ℝ u ∧
        (∀ t : ℝ, deriv u t = u t + ∫ s in (0:ℝ)..1, u s) ∧
        u 0 = 1) ↔ u = answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ u : ℝ → ℝ, Differentiable ℝ u ∧
      (∀ t : ℝ, deriv u t = u t + ∫ s in (0:ℝ)..1, u s) ∧ u 0 = 1 := by
  have he : Real.exp 1 < 3 := by
    have := Real.exp_one_lt_d9; linarith
  have hne : (3 - Real.exp 1) ≠ 0 := by linarith
  refine ⟨fun t => (1 / (3 - Real.exp 1)) * (2 * Real.exp t - Real.exp 1 + 1), ?_, ?_, ?_⟩
  · fun_prop
  · intro t
    have hint : (∫ s in (0:ℝ)..1, (1 / (3 - Real.exp 1)) * (2 * Real.exp s - Real.exp 1 + 1))
        = (1 / (3 - Real.exp 1)) * (2 * (Real.exp 1 - 1) - Real.exp 1 + 1) := by
      rw [intervalIntegral.integral_const_mul]
      congr 1
      rw [intervalIntegral.integral_add, intervalIntegral.integral_sub,
        intervalIntegral.integral_const_mul, integral_exp]
      · simp
      · exact (continuous_const.mul Real.continuous_exp).intervalIntegrable _ _
      · exact intervalIntegrable_const
      · exact ((continuous_const.mul Real.continuous_exp).sub continuous_const).intervalIntegrable _ _
      · exact intervalIntegrable_const
    rw [hint]
    have hd : deriv (fun t => (1 / (3 - Real.exp 1)) * (2 * Real.exp t - Real.exp 1 + 1)) t
        = (1 / (3 - Real.exp 1)) * (2 * Real.exp t) := by
      have h : HasDerivAt (fun t => (1 / (3 - Real.exp 1)) * (2 * Real.exp t - Real.exp 1 + 1))
          ((1 / (3 - Real.exp 1)) * (2 * Real.exp t)) t := by
        have := (((Real.hasDerivAt_exp t).const_mul 2).sub_const (Real.exp 1)).add_const 1
        simpa using this.const_mul (1 / (3 - Real.exp 1))
      exact h.deriv
    rw [hd]
    field_simp
    ring
  · simp
    field_simp
    ring

end PA
