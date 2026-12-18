import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 1

theorem statement (n : ℕ) (hn : 0 < n) :
    (∃ x : ℚ, x ^ n + (2 + x) ^ n + (2 - x) ^ n = 0) ↔
      n = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by decide⟩

end PA
