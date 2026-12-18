import Mathlib

namespace PA

-- @@core

/-- `k n` = number of ones in the binary representation of `2023 * n`. -/
def k (n : ℕ) : ℕ := (Nat.digits 2 (2023 * n)).count 1

noncomputable abbrev answer : ℕ := 3

theorem statement :
    IsLeast {m : ℕ | ∃ n : ℕ, 0 < n ∧ m = k n} answer := by sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
