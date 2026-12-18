import Mathlib

namespace PA

-- @@core
def a : ℕ → ℕ
  | 0 => 1
  | n + 1 => 3 ^ a n

noncomputable abbrev answer : ℤ := 87

theorem statement :
    {d : ℤ | 0 ≤ d ∧ d ≤ 99 ∧
      Set.Infinite {i : ℕ | 1 ≤ i ∧ (a i % 100 : ℤ) = d}} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
