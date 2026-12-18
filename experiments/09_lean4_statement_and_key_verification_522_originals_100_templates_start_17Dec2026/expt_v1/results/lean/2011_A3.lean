import Mathlib

open Filter
open scoped Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := -2 / Real.pi

noncomputable def ratio (c r : ℝ) : ℝ :=
  (Real.rpow r c *
      (∫ x in (0 : ℝ)..(Real.pi / 2), Real.rpow x r * Real.sin x)) /
    (∫ x in (0 : ℝ)..(Real.pi / 2), Real.rpow x r * Real.cos x)

theorem statement :
    {p : ℝ | ∃ c L : ℝ,
      0 < L ∧ Tendsto (ratio c) atTop (𝓝 L) ∧ p = c * L} =
      ({answer} : Set ℝ) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
