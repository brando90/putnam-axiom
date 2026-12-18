import Mathlib
open Polynomial
namespace PA
-- @@core
/-- The monic cubic with real roots `a, b, c`. -/
noncomputable def cubic (a b c : ℝ) : Polynomial ℝ := (X - C a) * (X - C b) * (X - C c)

/-- Form of `f` at the left end of the fourth part, written with the double root `b`. -/
noncomputable def formLeft (a b _c : ℝ) : Polynomial ℝ := (X - C a) * (X - C b) ^ 2

/-- Form of `f` at the right end of the fourth part (other than the left-end case), written with the double root `b`. -/
noncomputable def formRight (_a b c : ℝ) : Polynomial ℝ := (X - C b) ^ 2 * (X - C c)

/-- Stored key: `(x - b)^2 (2x - a - c)`. -/
noncomputable abbrev answer (a b c : ℝ) : Polynomial ℝ := (X - C b) ^ 2 * (2 * X - C a - C c)

theorem statement :
    ∀ p q r a b c : ℝ, a ≤ b → b ≤ c →
      (X ^ 3 + C p * X ^ 2 + C q * X + C r : Polynomial ℝ) = cubic a b c →
      let f : Polynomial ℝ := X ^ 3 + C p * X ^ 2 + C q * X + C r
      let L : ℝ := b + 3 * (c - b) / 6
      let R : ℝ := b + 4 * (c - b) / 6
      (∃ x ∈ Set.Icc L R, (derivative f).eval x = 0) ∧
      ((derivative f).eval L = 0 ↔ f = formLeft a b c) ∧
      ((derivative f).eval R = 0 ∧ (derivative f).eval L ≠ 0 ↔
          (f = formRight a b c ∧ f ≠ formLeft a b c)) ∧
      answer a b c = formLeft a b c + formRight a b c := by
  sorry
-- @@nonvac
theorem nonvacuity : ∃ p q r a b c : ℝ, a ≤ b ∧ b ≤ c ∧
    (X ^ 3 + C p * X ^ 2 + C q * X + C r : Polynomial ℝ) = cubic a b c := by
  refine ⟨0, 0, 0, 0, 0, 0, le_refl _, le_refl _, ?_⟩
  simp [cubic]
  ring
end PA
