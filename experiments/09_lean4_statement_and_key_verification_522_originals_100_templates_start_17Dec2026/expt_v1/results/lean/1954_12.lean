import Mathlib
open Filter Topology

namespace PA

-- @@core
/-- Reference key: f'(0). -/
noncomputable abbrev answer (f : ℝ → ℝ) : ℝ := deriv f 0

theorem statement (f : ℝ → ℝ) (a b : ℕ → ℝ)
    (hf : DifferentiableAt ℝ f 0)
    (hab : ∀ n, -1 < a n ∧ a n < 0 ∧ 0 < b n ∧ b n < 1)
    (ha : Tendsto a atTop (𝓝 0))
    (hb : Tendsto b atTop (𝓝 0)) :
    Tendsto (fun n => (f (b n) - f (a n)) / (b n - a n))
      atTop (𝓝 (answer f)) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (f : ℝ → ℝ) (a b : ℕ → ℝ),
    DifferentiableAt ℝ f 0 ∧
    (∀ n, -1 < a n ∧ a n < 0 ∧ 0 < b n ∧ b n < 1) ∧
    Tendsto a atTop (𝓝 0) ∧ Tendsto b atTop (𝓝 0) := by
  refine ⟨fun _ => 0,
    fun n => -(1 / ((n : ℝ) + 1) / 2),
    fun n => 1 / ((n : ℝ) + 1) / 2,
    differentiableAt_const _, ?_, ?_, ?_⟩
  · intro n
    have h1 : (0 : ℝ) < 1 / ((n : ℝ) + 1) := by
      positivity
    have h2 : 1 / ((n : ℝ) + 1) ≤ 1 := by
      rw [div_le_one (by positivity)]
      linarith [(Nat.cast_nonneg n : (0 : ℝ) ≤ n)]
    exact ⟨by linarith, by linarith, by linarith, by linarith⟩
  · have h := (tendsto_one_div_add_atTop_nhds_zero_nat.div_const (2 : ℝ)).neg
    simpa using h
  · have h := tendsto_one_div_add_atTop_nhds_zero_nat.div_const (2 : ℝ)
    simpa using h

end PA
