import Mathlib

open Real

namespace PA

-- @@core

/-- `I m = ∫_0^{2π} cos(x) cos(2x) ⋯ cos(mx) dx` -/
noncomputable def I (m : ℕ) : ℝ :=
  ∫ x in (0:ℝ)..(2 * Real.pi), ∏ k ∈ Finset.Icc 1 m, Real.cos ((k : ℝ) * x)

noncomputable abbrev answer : ℕ := 22

theorem statement :
    (∑ m ∈ (Finset.Icc 1 10).filter (fun m => I m ≠ 0), m) = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
