import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer (m : ℕ) : ℕ × ℕ × ℕ :=
  (m + 1, 2 ^ (m / 2), 2 ^ (m / 2))

theorem statement (m : ℕ) (hm : 0 < m) (heven : Even m) :
    {t : ℕ × ℕ × ℕ |
      0 < t.1 ∧ 0 < t.2.1 ∧ 0 < t.2.2 ∧
      Nat.Coprime t.1 m ∧
      (t.2.1 ^ 2 + t.2.2 ^ 2) ^ m = (t.2.1 * t.2.2) ^ t.1} =
    {answer m} := by sorry

-- @@nonvac
theorem nonvacuity : ∃ m : ℕ, 0 < m ∧ Even m := by
  exact ⟨2, by decide, 1, rfl⟩

end PA
