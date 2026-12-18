import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ → ℝ :=
  fun a b => a + (b - a) * Real.exp (-1 / 2)

theorem statement (a b : ℝ) (x : ℕ → ℝ)
    (hx0 : x 0 = a) (hx1 : x 1 = b)
    (hxn : ∀ n : ℕ, 1 ≤ n → x (n + 1) = (x (n - 1) + (2 * (n : ℝ) - 1) * x n) / (2 * (n : ℝ))) :
    Filter.Tendsto x Filter.atTop (nhds (answer a b)) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (a b : ℝ) (x : ℕ → ℝ),
      x 0 = a ∧
      x 1 = b ∧
      ∀ n : ℕ, 1 ≤ n → x (n + 1) = (x (n - 1) + (2 * (n : ℝ) - 1) * x n) / (2 * (n : ℝ)) := by
  refine ⟨0, 0, fun _ => 0, rfl, rfl, ?_⟩
  intro n _
  change (0 : ℝ) = (0 + (2 * (n : ℝ) - 1) * 0) / (2 * (n : ℝ))
  rw [mul_zero, add_zero, zero_div]

end PA
