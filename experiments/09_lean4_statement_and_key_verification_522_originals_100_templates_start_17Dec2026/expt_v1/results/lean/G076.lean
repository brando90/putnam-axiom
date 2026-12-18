import Mathlib

open Finset

namespace PA

-- @@core

/-- `N` is the sum of `k` consecutive positive integers starting at `a`. -/
def IsRep (N k a : ℕ) : Prop :=
  0 < a ∧ N = ∑ i ∈ Finset.range k, (a + i)

/-- `N` is positive, can be written as a sum of 2017 consecutive positive integers,
and cannot be written as a sum of `k` consecutive positive integers for any other `k > 1`. -/
def Good (N : ℕ) : Prop :=
  0 < N ∧ (∃ a, IsRep N 2017 a) ∧ ∀ k, 1 < k → (∃ a, IsRep N k a) → k = 2017

/-- Every template parameter (N, k, a) is a rename-only variable letter. -/
def Dom : Prop := True

noncomputable abbrev answer : ℕ := 16

theorem statement (_h : Dom) :
    IsLeast {a : ℕ | ∃ N, Good N ∧ IsRep N 2017 a} answer := by
  sorry

-- @@nonvac
-- `statement` has no hypotheses apart from `Dom = True`.
theorem nonvacuity : Dom := trivial
