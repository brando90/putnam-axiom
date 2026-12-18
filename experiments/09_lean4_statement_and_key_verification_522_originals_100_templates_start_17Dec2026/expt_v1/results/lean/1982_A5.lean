import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / (1983 : ℝ) ^ 3

noncomputable def remainder (a b c d : ℕ) : ℝ :=
  1 - (a : ℝ) / (b : ℝ) - (c : ℝ) / (d : ℝ)

-- Interpret "lower bound" without a sharpness requirement.
theorem statement (a b c d : ℕ)
    (ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d)
    (hsum : a + c ≤ 1982) (hr : 0 < remainder a b c d) :
    answer ≤ remainder a b c d := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c d : ℕ,
    0 < a ∧ 0 < b ∧ 0 < c ∧ 0 < d ∧
    a + c ≤ 1982 ∧ 0 < remainder a b c d := by
  refine ⟨1, 3, 1, 3, ?_⟩
  norm_num [remainder]

end PA
