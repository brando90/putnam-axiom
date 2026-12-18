import Mathlib

namespace PA

-- @@core
noncomputable def biquadratic (y : ℝ) : ℝ :=
  (y ^ 2 - 3 * y + 2) ^ 2 - 3 * (y ^ 2 - 3 * y + 2) + 2 - y

noncomputable abbrev answer : ℝ := 2 * Real.sqrt 2 - 2

theorem statement :
    ∀ v : ℝ,
      (∃ r₁ r₂ r₃ r₄ : ℝ,
        r₁ < r₂ ∧ r₂ < r₃ ∧ r₃ < r₄ ∧
        (∀ y : ℝ, biquadratic y = 0 ↔ y = r₁ ∨ y = r₂ ∨ y = r₃ ∨ y = r₄) ∧
        v = r₄ - (r₁ + r₂ + r₃)) ↔
      v = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
