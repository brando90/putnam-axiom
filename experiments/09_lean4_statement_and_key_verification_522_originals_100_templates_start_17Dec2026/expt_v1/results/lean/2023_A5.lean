import Mathlib

namespace PA

-- @@core
/-- number of ones in the base 3 representation of k -/
def f (k : ℕ) : ℕ := (Nat.digits 3 k).count 1

/-- the defining condition on z -/
def P (z : ℂ) : Prop :=
  ∑ k ∈ Finset.range (3 ^ 1010), ((-2 : ℂ)) ^ (f k) * (z + (k : ℂ)) ^ 2023 = 0

noncomputable abbrev answer : ℂ := -(((3 : ℂ) ^ 1011 - 3) / 2)

theorem statement : {z : ℂ | P z}.Finite ∧ (∑ᶠ z ∈ {z : ℂ | P z}, z) = answer := by sorry

-- @@nonvac
example : True := trivial

end PA
