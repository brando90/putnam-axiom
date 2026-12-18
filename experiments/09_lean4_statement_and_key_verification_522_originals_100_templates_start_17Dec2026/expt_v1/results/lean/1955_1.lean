import Mathlib

namespace PA

-- @@core
-- NOTES: Interpret "sets" as ordered integer triples, excluding (0, 0, 0).
-- Explicit finiteness excludes the infinite-set convention for Set.ncard.
noncomputable def solutionSet : Set (ℤ × ℤ × ℤ) :=
  {t : ℤ × ℤ × ℤ | t ≠ (0, 0, 0) ∧
    (t.1 : ℝ) + (t.2.1 : ℝ) * Real.sqrt 2 +
      (t.2.2 : ℝ) * Real.sqrt 3 = 0}

noncomputable abbrev answer : ℕ := 0

theorem statement : solutionSet.Finite ∧ solutionSet.ncard = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
