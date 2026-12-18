import Mathlib

open Finset

namespace PA

-- @@core
/-- Stored key: (1/n) * C(2n-2, n-1), as a function of n. -/
noncomputable abbrev answer : ℕ → ℝ :=
  fun n => (1 / (n : ℝ)) * ((Nat.choose (2 * n - 2) (n - 1) : ℕ) : ℝ)

theorem statement (n : ℕ) (hn : 0 < n) :
    (∑ r ∈ Finset.range ((n - 1) / 2 + 1),
      ((((n : ℝ) - 2 * (r : ℝ)) / (n : ℝ)) * ((Nat.choose n r : ℕ) : ℝ)) ^ 2)
      = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
