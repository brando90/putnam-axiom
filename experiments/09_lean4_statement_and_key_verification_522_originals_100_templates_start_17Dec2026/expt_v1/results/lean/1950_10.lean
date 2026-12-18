import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / Real.sqrt 2

noncomputable def wireHeight (a b θ : ℝ) : ℝ :=
  b * Real.cos θ -
    sInf {z : ℝ | ∃ x y : ℝ,
      x ^ 2 / a ^ 2 + y ^ 2 / b ^ 2 = 1 ∧
      z = x * Real.sin θ + y * Real.cos θ}

def IsStableEquilibrium (a b : ℝ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧
    ∀ θ : ℝ, θ ≠ 0 → |θ| < δ →
      wireHeight a b 0 < wireHeight a b θ

def IsUnstableEquilibrium (a b : ℝ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧
    ∀ θ : ℝ, θ ≠ 0 → |θ| < δ →
      wireHeight a b θ < wireHeight a b 0

theorem statement :
    {r : ℝ |
      ∀ a b : ℝ, 0 < b → b < a →
        (b / a < r → IsStableEquilibrium a b) ∧
        (r < b / a → IsUnstableEquilibrium a b)} = {answer} := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ a b : ℝ, 0 < b ∧ b < a := by
  refine ⟨2, 1, ?_⟩
  norm_num

end PA
