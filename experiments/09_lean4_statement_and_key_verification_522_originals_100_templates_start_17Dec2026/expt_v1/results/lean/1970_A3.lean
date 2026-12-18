import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ × ℕ := (3, 1444)

def IsIntegralSquare (s : ℕ) : Prop :=
  ∃ x : ℤ, (s : ℤ) = x ^ 2

def EndsInRepeatedDigits (s k : ℕ) : Prop :=
  0 < k ∧
    ∃ d : ℕ, 1 ≤ d ∧ d ≤ 9 ∧
      s % (10 ^ k) = d * ((10 ^ k - 1) / 9)

theorem statement :
    IsGreatest
      {k : ℕ | ∃ s : ℕ, IsIntegralSquare s ∧ EndsInRepeatedDigits s k}
      answer.1 ∧
    IsLeast
      {s : ℕ | IsIntegralSquare s ∧ EndsInRepeatedDigits s answer.1}
      answer.2 := by
  sorry

-- @@nonvac
example : True := trivial

end PA
