import Mathlib

open Real

namespace PA

-- @@core

/-- The set of leading coefficients `A` for which some real quartic
`A x^4 + B x^3 + C x^2 + D x + E` satisfies `0 ≤ P(x) ≤ 1` on `[-1, 1]`. -/
def admissibleA : Set ℝ :=
  {A : ℝ | ∃ B C D E : ℝ, ∀ x ∈ Set.Icc (-1 : ℝ) 1,
      0 ≤ A * x ^ 4 + B * x ^ 3 + C * x ^ 2 + D * x + E ∧
      A * x ^ 4 + B * x ^ 3 + C * x ^ 2 + D * x + E ≤ 1}

noncomputable abbrev answer : ℝ := 4

theorem statement : IsGreatest admissibleA answer := by sorry

-- @@nonvac

/-- The statement has no hypotheses. As a sanity check, the set is nonempty:
the zero polynomial is admissible, so `0 ∈ admissibleA`. -/
theorem nonvacuity : ∃ A B C D E : ℝ, ∀ x ∈ Set.Icc (-1 : ℝ) 1,
      0 ≤ A * x ^ 4 + B * x ^ 3 + C * x ^ 2 + D * x + E ∧
      A * x ^ 4 + B * x ^ 3 + C * x ^ 2 + D * x + E ≤ 1 :=
  ⟨0, 0, 0, 0, 0, fun x _ => by norm_num⟩

end PA
