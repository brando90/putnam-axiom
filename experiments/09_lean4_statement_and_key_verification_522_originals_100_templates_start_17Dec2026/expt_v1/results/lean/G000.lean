import Mathlib

namespace PA

-- @@core

/-- Template parameters `z` (height variable) and `h` (height letter) are rename-only,
so the template has no Lean parameters: `Dom` is `True`. -/
def Dom : Prop := True

/-- Section area polynomial `a₀ z³ + a₁ z² + a₂ z + a₃`. -/
def area (a₀ a₁ a₂ a₃ : ℝ) (z : ℝ) : ℝ := a₀ * z ^ 3 + a₁ * z ^ 2 + a₂ * z + a₃

/-- Stored key: the prismoidal formula `(1/6) h (B₁ + B₂ + 4M)`. -/
noncomputable abbrev answer (h B₁ B₂ M : ℝ) : ℝ := (1 / 6) * h * (B₁ + B₂ + 4 * M)

theorem statement (_hD : Dom) :
    ∀ (h a₀ a₁ a₂ a₃ : ℝ), 0 < h →
      (∀ z ∈ Set.Icc (-h / 2) (h / 2), 0 ≤ area a₀ a₁ a₂ a₃ z) →
      (∫ z in (-h / 2)..(h / 2), area a₀ a₁ a₂ a₃ z) =
        answer h (area a₀ a₁ a₂ a₃ (h / 2)) (area a₀ a₁ a₂ a₃ (-h / 2))
          (area a₀ a₁ a₂ a₃ 0) := by sorry

-- @@nonvac

theorem nonvacuity : Dom ∧ ∃ (h a₀ a₁ a₂ a₃ : ℝ), 0 < h ∧
    (∀ z ∈ Set.Icc (-h / 2) (h / 2), 0 ≤ area a₀ a₁ a₂ a₃ z) := by
  refine ⟨trivial, 1, 0, 0, 0, 1, by norm_num, ?_⟩
  intro z _
  simp [area]

end PA
