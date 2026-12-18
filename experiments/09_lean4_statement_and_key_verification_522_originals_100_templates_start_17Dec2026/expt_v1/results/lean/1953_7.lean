import Mathlib

open Real

namespace PA

-- @@core

noncomputable abbrev answer : ℝ → ℝ → ℝ → Prop :=
  fun p q r => p ^ 2 - 2 * q - 2 * r = 1

theorem statement (p q r x₁ x₂ x₃ : ℝ)
    (h₁ : 0 < x₁) (h₂ : 0 < x₂) (h₃ : 0 < x₃)
    (hroots : ∀ x : ℝ,
      x ^ 3 + p * x ^ 2 + q * x + r =
        (x - x₁) * (x - x₂) * (x - x₃)) :
    (∃ A B C : ℝ,
      0 < A ∧ 0 < B ∧ 0 < C ∧
      A + B + C = Real.pi ∧
      Real.cos A = x₁ ∧ Real.cos B = x₂ ∧ Real.cos C = x₃) ↔
    answer p q r := by
  sorry

-- @@nonvac

theorem nonvacuity :
    ∃ p q r x₁ x₂ x₃ : ℝ,
      0 < x₁ ∧ 0 < x₂ ∧ 0 < x₃ ∧
      ∀ x : ℝ,
        x ^ 3 + p * x ^ 2 + q * x + r =
          (x - x₁) * (x - x₂) * (x - x₃) := by
  refine ⟨-3, 3, -1, 1, 1, 1, ?_, ?_, ?_, ?_⟩
  · norm_num
  · norm_num
  · norm_num
  · intro x
    ring

end PA
