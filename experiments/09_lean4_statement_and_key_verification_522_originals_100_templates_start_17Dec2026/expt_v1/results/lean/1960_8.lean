import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℤ × ℤ := (0, 0)

def solutions : Set (ℤ × ℤ) :=
  {p | p.1 ≠ p.2 ∧ (p.2 : ℚ) ^ p.1 = (p.1 : ℚ) ^ p.2}

theorem statement :
    solutions.Finite ∧ (∑ᶠ p : solutions, (p.val : ℤ × ℤ)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ p : ℤ × ℤ, p ∈ solutions := by
  refine ⟨(2, 4), ?_⟩
  norm_num [solutions]

end PA
