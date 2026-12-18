import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer (n i : ℕ) : ℝ :=
  ((2 : ℝ) ^ n +
    2 * Real.cos (Real.pi * ((n : ℝ) - 2 * (i : ℝ)) / 3)) / 3

theorem statement (n i : ℕ) (hi : i < 3) :
    ((∑ k ∈ (Finset.range (n + 1)).filter (fun k => k % 3 = i),
      Nat.choose n k : ℕ) : ℝ) = answer n i := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (n i : ℕ), i < 3 := by
  exact ⟨0, 0, by decide⟩

end PA
