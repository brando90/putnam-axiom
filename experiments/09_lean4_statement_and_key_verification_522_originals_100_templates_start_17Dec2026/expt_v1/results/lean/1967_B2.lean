import Mathlib

namespace PA

-- @@core
/-- Values of max{A,B,C} where (px+(1-p)y)^2 = Ax^2+Bxy+Cy^2 identically, 0 ≤ p ≤ 1. -/
def S1 : Set ℝ :=
  {m | ∃ p A B C : ℝ, 0 ≤ p ∧ p ≤ 1 ∧
    (∀ x y : ℝ, (p * x + (1 - p) * y) ^ 2 = A * x ^ 2 + B * x * y + C * y ^ 2) ∧
    m = max A (max B C)}

/-- Values of max{α,β,γ} where (px+(1-p)y)(rx+(1-r)y) = αx^2+βxy+γy^2 identically. -/
def S2 : Set ℝ :=
  {m | ∃ p r α β γ : ℝ, 0 ≤ p ∧ p ≤ 1 ∧ 0 ≤ r ∧ r ≤ 1 ∧
    (∀ x y : ℝ, (p * x + (1 - p) * y) * (r * x + (1 - r) * y)
        = α * x ^ 2 + β * x * y + γ * y ^ 2) ∧
    m = max α (max β γ)}

noncomputable abbrev answer : ℝ := 8 / 9

theorem statement :
    ∃ m₁ m₂ : ℝ, IsLeast S1 m₁ ∧ IsLeast S2 m₂ ∧ m₁ + m₂ = answer := by
  sorry

-- @@nonvac
-- The statement has no hypotheses.
example : True := trivial

end PA
