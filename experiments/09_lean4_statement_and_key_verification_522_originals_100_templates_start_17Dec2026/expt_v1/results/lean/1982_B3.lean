import Mathlib

open Filter
open scoped Topology

namespace PA

-- @@core
noncomputable def probability (n : ℕ) : ℝ := by
  classical
  exact
    (((Finset.Icc 1 n).product (Finset.Icc 1 n)).filter
      (fun cd : ℕ × ℕ => ∃ k : ℕ, cd.1 + cd.2 = k ^ 2)).card / (n : ℝ) ^ 2

noncomputable abbrev answer : ℝ := (4 / 3 : ℝ) * (Real.sqrt 2 - 1)

theorem statement :
    Tendsto (fun n : ℕ => probability (n + 1) * Real.sqrt (n + 1 : ℕ))
      atTop (𝓝 answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
