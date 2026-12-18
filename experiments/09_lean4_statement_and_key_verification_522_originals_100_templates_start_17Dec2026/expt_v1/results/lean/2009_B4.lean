import Mathlib

namespace PA

-- @@core
/-- `p` is balanced: its average over every circle of radius `r > 0` centered at the origin is 0. -/
def balanced (p : MvPolynomial (Fin 2) ℝ) : Prop :=
  ∀ r : ℝ, 0 < r →
    (∫ θ in (0:ℝ)..(2 * Real.pi),
        MvPolynomial.eval ![r * Real.cos θ, r * Real.sin θ] p) / (2 * Real.pi) = 0

noncomputable abbrev answer : ℕ := 2020050

theorem statement :
    Module.finrank ℝ
      (Submodule.span ℝ
        {p : MvPolynomial (Fin 2) ℝ | p.totalDegree ≤ 2009 ∧ balanced p}) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
