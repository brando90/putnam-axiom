import Mathlib

namespace PA

-- @@core
/-- The sequence a_0 = 1, a_1 = 2, a_n = 4 a_{n-1} - a_{n-2}. -/
def a : ℕ → ℤ
  | 0 => 1
  | 1 => 2
  | (n + 2) => 4 * a (n + 1) - a n

noncomputable abbrev answer : ℕ := 181

theorem statement :
    IsLeast {p : ℕ | p.Prime ∧ Odd p ∧ (p : ℤ) ∣ a 2015} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
