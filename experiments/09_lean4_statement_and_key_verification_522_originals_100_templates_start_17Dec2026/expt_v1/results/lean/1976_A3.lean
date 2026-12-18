import Mathlib

namespace PA

-- @@core
abbrev Quad := ℕ × ℕ × ℕ × ℕ

noncomputable abbrev answer : Quad := (5, 5, 5, 5)

-- Coordinates are (p, q, r, s); subtraction is in the integers.
def solutions : Set Quad :=
  {x | Nat.Prime x.1 ∧ Nat.Prime x.2.1 ∧
    1 < x.2.2.1 ∧ 1 < x.2.2.2 ∧
    |(x.1 : ℤ) ^ x.2.2.1 - (x.2.1 : ℤ) ^ x.2.2.2| = 1}

theorem statement :
    solutions.Finite ∧ (∑ᶠ x : solutions, (x : Quad)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

theorem nonvacuity : ∃ x : Quad, x ∈ solutions := by
  refine ⟨(3, 2, 2, 3), ?_⟩
  norm_num [solutions]

end PA
