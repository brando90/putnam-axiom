import Mathlib

namespace PA

-- @@core
def k (n : ℕ+) : ℕ :=
  (Nat.digits 2 (2023 * (n : ℕ))).count 1

abbrev Dom : Prop := True

noncomputable abbrev answer : ℕ := 3

theorem statement (h : Dom) : IsLeast (Set.range k) answer := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom := trivial

end PA
