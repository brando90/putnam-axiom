import Mathlib

namespace PA

-- @@core
abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ → Prop := fun n => n = 1

theorem statement (h : Dom) :
    ∀ n : ℕ, 0 < n →
      ((∃ x : ℚ, x ^ n + (2 + x) ^ n + (2 - x) ^ n = 0) ↔ answer n) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom ∧ 0 < n :=
  ⟨1, ⟨True.intro, Nat.zero_lt_one⟩⟩

end PA
