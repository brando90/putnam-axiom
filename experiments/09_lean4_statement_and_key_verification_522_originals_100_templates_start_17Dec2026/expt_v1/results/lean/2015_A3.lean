import Mathlib

open scoped BigOperators

namespace PA

-- @@core
noncomputable def productValue : ℂ :=
  ∏ a ∈ Finset.Icc (1 : ℕ) 2015,
    ∏ b ∈ Finset.Icc (1 : ℕ) 2015,
      (1 + Complex.exp
        (2 * (Real.pi : ℂ) * Complex.I * (a : ℂ) * (b : ℂ) / 2015))

noncomputable abbrev answer : ℝ := 13725

theorem statement :
    productValue.im = 0 ∧ 0 < productValue.re ∧
      Real.log productValue.re / Real.log 2 = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
