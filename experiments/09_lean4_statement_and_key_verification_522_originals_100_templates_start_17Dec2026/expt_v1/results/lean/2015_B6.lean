import Mathlib

open Filter

namespace PA

-- @@core
noncomputable def A (k : ℕ) : ℕ := by
  classical
  exact ((Finset.Icc 1 k).filter fun d =>
    d ∣ k ∧ Odd d ∧ (d : ℝ) < Real.sqrt (2 * (k : ℝ))).card

noncomputable abbrev answer : ℝ := Real.pi ^ 2 / 16

theorem statement :
    Tendsto (fun n : ℕ =>
      ∑ k ∈ Finset.Icc 1 n,
        (-1 : ℝ) ^ (k - 1) * (A k : ℝ) / (k : ℝ))
      atTop (nhds answer) := by
  sorry

-- @@nonvac
example : True := trivial

end PA
