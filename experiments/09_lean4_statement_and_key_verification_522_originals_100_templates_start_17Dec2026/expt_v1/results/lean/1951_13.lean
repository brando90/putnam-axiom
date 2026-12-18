import Mathlib

namespace PA

-- @@core
/-- Stored key: `(2/√3) (a^2 - 3b)^{1/2}`, as a function of the coefficients `a b`. -/
noncomputable abbrev answer : ℝ → ℝ → ℝ := fun a b => 2 / Real.sqrt 3 * Real.sqrt (a ^ 2 - 3 * b)

/-- For fixed `a b` admitting at least one all-real-root cubic `x^3+ax^2+bx+c`, the least upper
bound (in fact the maximum, over `c` and the real roots) of greatest root minus least root is
`answer a b`. -/
theorem statement (a b c r₁ r₂ r₃ : ℝ)
    (hroots : ∀ x : ℝ, x ^ 3 + a * x ^ 2 + b * x + c = (x - r₁) * (x - r₂) * (x - r₃)) :
    IsGreatest
      {d : ℝ | ∃ c' s₁ s₂ s₃ : ℝ,
        (∀ x : ℝ, x ^ 3 + a * x ^ 2 + b * x + c' = (x - s₁) * (x - s₂) * (x - s₃)) ∧
        d = max (max s₁ s₂) s₃ - min (min s₁ s₂) s₃}
      (answer a b) := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c r₁ r₂ r₃ : ℝ,
    ∀ x : ℝ, x ^ 3 + a * x ^ 2 + b * x + c = (x - r₁) * (x - r₂) * (x - r₃) :=
  ⟨0, 0, 0, 0, 0, 0, fun x => by ring⟩

end PA
