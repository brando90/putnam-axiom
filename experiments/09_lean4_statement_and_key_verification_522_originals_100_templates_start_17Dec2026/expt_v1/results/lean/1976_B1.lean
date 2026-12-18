import Mathlib
open Filter
open scoped BigOperators Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := Real.log 4 - 1

noncomputable def average (n : ℕ) : ℝ :=
  (1 / (n : ℝ)) * ∑ k ∈ Finset.Icc 1 n,
    ((⌊(2 * (n : ℝ)) / (k : ℝ)⌋ : ℤ) -
      2 * (⌊(n : ℝ) / (k : ℝ)⌋ : ℤ) : ℝ)

theorem statement :
    Tendsto average atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
