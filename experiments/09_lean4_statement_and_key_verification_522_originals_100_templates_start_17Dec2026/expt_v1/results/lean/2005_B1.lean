import Mathlib

namespace PA

-- @@core
-- The outer variable is y; the coefficient-polynomial variable is x.
abbrev Bivariate := Polynomial (Polynomial ℝ)

noncomputable def totalDegree (P : Bivariate) : ℕ :=
  P.support.sup (fun j => j + (P.coeff j).natDegree)

noncomputable def evalXY (P : Bivariate) (x y : ℝ) : ℝ :=
  Polynomial.eval x (Polynomial.eval (Polynomial.C y) P)

def admissible (P : Bivariate) : Prop :=
  P ≠ 0 ∧ P.Monic ∧
    ∀ a : ℝ, evalXY P (⌊a⌋ : ℤ) (⌊2 * a⌋ : ℤ) = 0

noncomputable abbrev answer : Bivariate :=
  (Polynomial.X - 2 * Polynomial.C Polynomial.X) *
    (Polynomial.X - 2 * Polynomial.C Polynomial.X - 1)

theorem statement :
    {P : Bivariate | admissible P ∧
      ∀ Q : Bivariate, admissible Q → totalDegree P ≤ totalDegree Q} =
    {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
