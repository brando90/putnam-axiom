import Mathlib

namespace PA

-- @@core
abbrev NonemptySubset (n : ℕ) := {s : Finset (Fin n) // s.Nonempty}

noncomputable def intersectionMatrix (n : ℕ) :
    Matrix (NonemptySubset n) (NonemptySubset n) ℤ :=
  fun s t => if (s.val ∩ t.val).Nonempty then 1 else 0

noncomputable def determinant (n : ℕ) : ℤ := by
  classical
  exact (intersectionMatrix n).det

def determinantValues : Set ℤ :=
  {d | ∃ n : ℕ, 0 < n ∧ determinant n = d}

noncomputable abbrev answer : ℤ := 0

theorem statement :
    determinantValues.Finite ∧
      (∑ᶠ d ∈ determinantValues, d) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
