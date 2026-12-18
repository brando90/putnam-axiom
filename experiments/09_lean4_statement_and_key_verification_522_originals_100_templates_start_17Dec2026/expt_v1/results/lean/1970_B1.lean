import Mathlib

open Filter
open scoped BigOperators Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ :=
  25 * Real.exp (2 * Real.arctan 2 - 4)

noncomputable def sequence (n : ℕ) : ℝ :=
  (1 / (n : ℝ) ^ 4) *
    ∏ i ∈ Finset.Icc 1 (2 * n),
      Real.rpow ((n : ℝ) ^ 2 + (i : ℝ) ^ 2) (1 / (n : ℝ))

theorem statement :
    Tendsto sequence atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
