import Mathlib

open Finset

namespace PA

-- @@core

/-- The stored key `(2α₁+1)(2α₂+1)⋯(2α_k+1)`, where `n = ∏ pᵢ^{αᵢ}`. -/
noncomputable abbrev answer : ℕ → ℕ :=
  fun n => ∏ p ∈ n.primeFactors, (2 * n.factorization p + 1)

/-- For every positive integer `n`, the number of ordered pairs of positive integers `(x, y)`
with `xy/(x+y) = n` equals `answer n`. -/
theorem statement (n : ℕ) (hn : 0 < n) :
    Set.ncard {p : ℕ × ℕ | 0 < p.1 ∧ 0 < p.2 ∧
      ((p.1 : ℚ) * (p.2 : ℚ)) / ((p.1 : ℚ) + (p.2 : ℚ)) = (n : ℚ)} = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
