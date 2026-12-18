import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 2 / 3

theorem statement :
    Filter.Tendsto
      (fun k : ℕ =>
        ∏ n ∈ Finset.Icc 2 k,
          (((n : ℝ) ^ 3 - 1) / ((n : ℝ) ^ 3 + 1)))
      Filter.atTop (nhds answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
