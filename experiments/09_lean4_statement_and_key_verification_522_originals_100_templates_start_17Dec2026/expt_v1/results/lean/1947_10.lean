import Mathlib

namespace PA

-- @@core
noncomputable def P (a b : ℂ) : Polynomial ℂ :=
  (Polynomial.X : Polynomial ℂ) ^ 2 + Polynomial.C a * Polynomial.X + Polynomial.C b

noncomputable abbrev answer : ℂ := 0

theorem statement :
    {s : ℂ | ∃ a b : ℂ, (∀ z : ℂ, ‖z‖ = 1 → ‖(P a b).eval z‖ = 1) ∧ a + b = s} = {answer} := by
  sorry

-- @@nonvac
example : True := trivial

end PA
