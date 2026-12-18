import Mathlib

open Polynomial

namespace PA

-- @@core
/-- Stored key: the number of pairs is `2^(n+1)`. -/
noncomputable abbrev answer : ℕ → ℕ := fun n => 2 ^ (n + 1)

/-- The set of pairs `(P, Q)` of real polynomials with `P^2 + Q^2 = X^(2n) + 1` and `deg P > deg Q`. -/
def solSet (n : ℕ) : Set (Polynomial ℝ × Polynomial ℝ) :=
  {pq | pq.1 ^ 2 + pq.2 ^ 2 = (X : Polynomial ℝ) ^ (2 * n) + 1 ∧ pq.2.degree < pq.1.degree}

theorem statement (n : ℕ) (hn : 0 < n) :
    (solSet n).Finite ∧ (solSet n).ncard = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
