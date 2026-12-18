import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := -(7 : ℝ) / 8

def graph (x : ℝ) : ℝ := 2 * x ^ 4 + 7 * x ^ 3 + 3 * x - 5

def FourIntersections (m b x₁ x₂ x₃ x₄ : ℝ) : Prop :=
  x₁ ≠ x₂ ∧ x₁ ≠ x₃ ∧ x₁ ≠ x₄ ∧
  x₂ ≠ x₃ ∧ x₂ ≠ x₄ ∧ x₃ ≠ x₄ ∧
  graph x₁ = m * x₁ + b ∧ graph x₂ = m * x₂ + b ∧
  graph x₃ = m * x₃ + b ∧ graph x₄ = m * x₄ + b

theorem statement (m b x₁ x₂ x₃ x₄ : ℝ)
    (h : FourIntersections m b x₁ x₂ x₃ x₄) :
    (x₁ + x₂ + x₃ + x₄) / 4 = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ m b x₁ x₂ x₃ x₄ : ℝ,
    FourIntersections m b x₁ x₂ x₃ x₄ := by
  refine ⟨12, -5, -3, -(3 : ℝ) / 2, 0, 1, ?_⟩
  norm_num [FourIntersections, graph]

end PA
