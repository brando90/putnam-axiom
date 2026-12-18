import Mathlib

namespace PA

-- @@core
/-- Number of digits written when the positive integers `1, …, N` are concatenated. -/
def D (N : ℕ) : ℕ := ∑ j ∈ Finset.Icc 1 N, (Nat.digits 10 j).length

/-- Stored reference key. -/
noncomputable abbrev answer : ℕ := 1984

/-- The `10^1987`-th digit is written while writing the positive integer `j`
(i.e. `D (j-1) < 10^1987 ≤ D j`), and `j` has `answer` digits; moreover every such `j`
has `answer` digits. -/
theorem statement :
    (∃ j : ℕ, 0 < j ∧ D (j - 1) < 10 ^ 1987 ∧ 10 ^ 1987 ≤ D j ∧
        (Nat.digits 10 j).length = answer) ∧
    (∀ j : ℕ, 0 < j → D (j - 1) < 10 ^ 1987 → 10 ^ 1987 ≤ D j →
        (Nat.digits 10 j).length = answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
