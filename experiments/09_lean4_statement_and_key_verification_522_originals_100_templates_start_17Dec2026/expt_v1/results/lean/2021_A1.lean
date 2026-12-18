import Mathlib

namespace PA

-- @@core

/-- The stored reference key: the smallest number of hops. -/
noncomputable abbrev answer : ℕ := 578

/-- A hop is an integer vector of length 5, i.e. `a^2 + b^2 = 25`. A route of `n` hops from
the origin to `(2021, 2021)` is a list of `n` such vectors that sums to `(2021, 2021)`
(every partial sum is a lattice point because each hop has integer coordinates).
The statement says `answer` is the least such `n`. -/
theorem statement :
    IsLeast
      {n : ℕ | ∃ l : List (ℤ × ℤ),
        l.length = n ∧
        (∀ v ∈ l, v.1 ^ 2 + v.2 ^ 2 = 25) ∧
        l.sum = ((2021 : ℤ), (2021 : ℤ))}
      answer := by
  sorry

-- @@nonvac

-- The statement has no hypotheses (the only input is the fixed target point),
-- so non-vacuity is trivial.
example : True := trivial
