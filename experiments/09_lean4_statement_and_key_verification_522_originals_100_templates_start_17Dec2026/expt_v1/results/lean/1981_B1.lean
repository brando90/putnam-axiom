import Mathlib
open Filter
open scoped BigOperators Topology

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := -1

theorem statement :
    Tendsto
      (fun n : ℕ =>
        (1 / (n : ℝ) ^ 5) *
          (∑ h ∈ Finset.Icc 1 n, ∑ k ∈ Finset.Icc 1 n,
            (5 * (h : ℝ) ^ 4 - 18 * (h : ℝ) ^ 2 * (k : ℝ) ^ 2
              + 5 * (k : ℝ) ^ 4)))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
