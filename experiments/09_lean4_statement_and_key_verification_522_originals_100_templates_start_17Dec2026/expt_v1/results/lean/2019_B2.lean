import Mathlib

open Filter
open scoped BigOperators Topology

namespace PA

-- @@core
noncomputable def a (n : ℕ) : ℝ :=
  ∑ k ∈ Finset.Icc 1 (n - 1),
    Real.sin (((2 : ℝ) * (k : ℝ) - 1) * Real.pi / (2 * (n : ℝ))) /
      (Real.cos (((k : ℝ) - 1) * Real.pi / (2 * (n : ℝ))) ^ 2 *
       Real.cos ((k : ℝ) * Real.pi / (2 * (n : ℝ))) ^ 2)

noncomputable abbrev answer : ℝ := 8 / Real.pi ^ 3

theorem statement :
    Tendsto (fun n : ℕ => a n / (n : ℝ) ^ 3) atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
