import Mathlib
open Polynomial

namespace PA

-- @@core
/-- The reference key: the monic cubic X^3 + (a^3-3ab+3c)X^2 + (b^3-3abc+3c^2)X + c^3. -/
noncomputable abbrev answer (a b c : ℂ) : Polynomial ℂ :=
  X ^ 3 + C (a ^ 3 - 3 * a * b + 3 * c) * X ^ 2 + C (b ^ 3 - 3 * a * b * c + 3 * c ^ 2) * X + C (c ^ 3)

theorem statement (a b c x₁ x₂ x₃ : ℂ)
    (h : (X ^ 3 + C a * X ^ 2 + C b * X + C c : Polynomial ℂ) = (X - C x₁) * (X - C x₂) * (X - C x₃)) :
    (X - C (x₁ ^ 3)) * (X - C (x₂ ^ 3)) * (X - C (x₃ ^ 3)) = answer a b c := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ a b c x₁ x₂ x₃ : ℂ,
    (X ^ 3 + C a * X ^ 2 + C b * X + C c : Polynomial ℂ) = (X - C x₁) * (X - C x₂) * (X - C x₃) := by
  refine ⟨0, 0, 0, 0, 0, 0, ?_⟩
  simp
  ring

end PA
