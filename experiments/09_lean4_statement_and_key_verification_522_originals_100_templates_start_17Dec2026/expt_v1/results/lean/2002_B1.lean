import Mathlib

namespace PA

-- @@core
/-- Probability of exactly `k` hits after `n` additional shots following
    the prescribed first hit and second miss (`n + 2` total shots). -/
noncomputable def hitCountProb : ℕ → ℕ → ℝ
  | 0, k => if k = 1 then 1 else 0
  | n + 1, k =>
      hitCountProb n k * (1 - (k : ℝ) / ((n : ℝ) + 2)) +
      if k = 0 then 0
      else hitCountProb n (k - 1) * ((k - 1 : ℕ) : ℝ) / ((n : ℝ) + 2)

noncomputable abbrev answer : ℝ := 1 / 99

theorem statement : hitCountProb 98 50 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
