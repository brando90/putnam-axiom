import Mathlib

namespace PA

-- @@core
/-- Reference key: 4r = a + b + c + d. -/
noncomputable abbrev answer : ℤ → ℤ → ℤ → ℤ → ℤ := fun a b c d => a + b + c + d

theorem statement :
    ∀ a b c d r : ℤ,
      a ≠ b → a ≠ c → a ≠ d → b ≠ c → b ≠ d → c ≠ d →
      (r - a) * (r - b) * (r - c) * (r - d) - 4 = 0 →
      4 * r = answer a b c d := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ a b c d r : ℤ,
      a ≠ b ∧ a ≠ c ∧ a ≠ d ∧ b ≠ c ∧ b ≠ d ∧ c ≠ d ∧
      (r - a) * (r - b) * (r - c) * (r - d) - 4 = 0 := by
  refine ⟨-1, 1, -2, 2, 0, ?_⟩
  norm_num

end PA
