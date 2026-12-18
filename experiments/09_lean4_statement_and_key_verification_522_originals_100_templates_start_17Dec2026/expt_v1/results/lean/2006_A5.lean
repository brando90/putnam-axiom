import Mathlib

open Real

namespace PA

-- @@core
/-- Reference key: the value is `-n`. -/
noncomputable abbrev answer : ℕ → ℤ := fun n => -(n : ℤ)

theorem statement (n : ℕ) (hn0 : 0 < n) (hodd : Odd n) (hn : n % 4 = 3)
    (θ : ℝ) (hθ : Irrational (θ / Real.pi)) :
    (∑ k ∈ Finset.Icc 1 n, Real.tan (θ + (k : ℝ) * Real.pi / n)) /
      (∏ k ∈ Finset.Icc 1 n, Real.tan (θ + (k : ℝ) * Real.pi / n)) = ((answer n : ℤ) : ℝ) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n : ℕ) (θ : ℝ), 0 < n ∧ Odd n ∧ n % 4 = 3 ∧ Irrational (θ / Real.pi) := by
  refine ⟨3, Real.pi * Real.sqrt 2, by norm_num, ⟨1, by norm_num⟩, by norm_num, ?_⟩
  rw [mul_div_cancel_left₀ _ Real.pi_ne_zero]
  exact irrational_sqrt_two

end PA
