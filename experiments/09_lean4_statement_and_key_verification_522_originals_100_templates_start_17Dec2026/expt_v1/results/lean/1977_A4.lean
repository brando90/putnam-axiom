import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ := fun x => x / (1 - x)

theorem statement (x : ℝ) (hx0 : 0 < x) (hx1 : x < 1) :
    HasSum (fun n : ℕ => x ^ (2 ^ n) / (1 - x ^ (2 ^ (n + 1))))
      (answer x) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ x : ℝ, 0 < x ∧ x < 1 := by
  exact ⟨1 / 2, by norm_num, by norm_num⟩

end PA
