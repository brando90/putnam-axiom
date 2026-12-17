import Mathlib

namespace PA

-- @@core
/-- Domain of the template: both parameters only rename the letters, so nothing is constrained. -/
def Dom : Prop := True

/-- The stored key: the identity element of the group. -/
abbrev answer (G : Type) [Group G] : G := 1

theorem statement (h : Dom) :
    ∀ (G : Type) [Group G] (A B : G) (n : ℕ), 0 < n →
      A * B * A = B * A ^ 2 * B → A ^ 3 = 1 → B ^ (2 * n - 1) = 1 →
      B = answer G := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (A B : Multiplicative ℤ) (n : ℕ), 0 < n ∧
      A * B * A = B * A ^ 2 * B ∧ A ^ 3 = 1 ∧ B ^ (2 * n - 1) = 1 :=
  ⟨1, 1, 1, by norm_num, by simp, by simp, by simp⟩

end PA
