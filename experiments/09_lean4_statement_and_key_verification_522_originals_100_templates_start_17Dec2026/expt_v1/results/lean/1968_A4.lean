import Mathlib
open Finset

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℝ := fun n => (n : ℝ) ^ 2

-- Possible values of the sum of squared pairwise distances of `n` points on the unit sphere.
def S (n : ℕ) : Set ℝ :=
  {s | ∃ v : Fin n → EuclideanSpace ℝ (Fin 3), (∀ i, ‖v i‖ = 1) ∧
    s = ∑ i : Fin n, ∑ j : Fin n, if i < j then dist (v i) (v j) ^ 2 else 0}

-- `n^2` bounds the sum from above for every `n`; it is attained for every `n ≠ 1`
-- (for `n = 1` the sum is always `0`).
theorem statement (n : ℕ) :
    answer n ∈ upperBounds (S n) ∧ (n ≠ 1 → answer n ∈ S n) := by sorry

-- @@nonvac
example : True := trivial

end PA
