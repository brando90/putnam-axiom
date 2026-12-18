import Mathlib

open Filter Topology

namespace PA

-- @@core

/-- The finite truncations of the continued fraction 2207 - 1/(2207 - 1/(2207 - ...)). -/
noncomputable def contFrac : ℕ → ℝ
  | 0 => 2207
  | (n + 1) => 2207 - 1 / contFrac n

noncomputable abbrev answer : ℝ := (3 + Real.sqrt 5) / 2

/-- The eighth root of the infinite continued fraction (taken as the limit of its
truncations) equals `answer`. -/
theorem statement :
    ∃ L : ℝ, Tendsto contFrac atTop (𝓝 L) ∧ 0 < L ∧ L ^ ((1 : ℝ) / 8) = answer := by
  sorry

-- @@nonvac

example : True := trivial

end PA
