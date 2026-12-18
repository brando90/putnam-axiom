import Mathlib

open scoped BigOperators

namespace PA

-- @@core
/-- Decimal digits are listed from least to most significant. -/
def f (n : ℕ) : ℕ :=
  ((Nat.digits 10 (Nat.factorial n)).dropWhile (fun d => d == 0)).headD 0

/-- The singleton exponent family represents every sum s. -/
def g (s : ℕ) : ℕ := f (5 ^ s)

noncomputable abbrev answer : ℕ := 4

theorem statement :
    (∀ A : Finset ℕ, A.Nonempty →
      f (∑ a ∈ A, (5 : ℕ) ^ a) = g (∑ a ∈ A, a)) ∧
    IsLeast {p : ℕ | 0 < p ∧ ∀ s : ℕ, 1 ≤ s → g s = g (s + p)} answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ A : Finset ℕ, A.Nonempty := by
  exact ⟨{0}, by simp⟩

example : True := trivial

end PA
