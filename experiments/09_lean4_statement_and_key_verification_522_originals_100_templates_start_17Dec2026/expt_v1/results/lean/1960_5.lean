import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : Polynomial ℝ := Polynomial.X

theorem statement :
    ∀ f : Polynomial ℝ,
      (∀ g : Polynomial ℝ, f.comp g = g.comp f) ↔ f = answer := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ f : Polynomial ℝ, ∀ g : Polynomial ℝ, f.comp g = g.comp f := by
  refine ⟨Polynomial.X, ?_⟩
  intro g
  simp

end PA
