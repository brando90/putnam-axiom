import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ := 3987

def admissible (n : ℕ) : Prop :=
  0 < n ∧ ∀ m : ℤ, 0 < m → m < 1993 →
    ∃ k : ℤ, (m : ℝ) / 1993 < (k : ℝ) / (n : ℝ) ∧
      (k : ℝ) / (n : ℝ) < ((m : ℝ) + 1) / 1994

theorem statement : IsLeast {n : ℕ | admissible n} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
