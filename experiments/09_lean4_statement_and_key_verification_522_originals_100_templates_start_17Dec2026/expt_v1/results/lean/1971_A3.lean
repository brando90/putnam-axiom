import Mathlib

namespace PA

-- @@core
/-- Euclidean distance between two lattice points (given by integer coordinates). -/
noncomputable def ldist (x₁ y₁ x₂ y₂ : ℤ) : ℝ :=
  Real.sqrt (((x₂ : ℝ) - x₁) ^ 2 + ((y₂ : ℝ) - y₁) ^ 2)

/-- Lattice points P=(x₁,y₁), Q=(x₂,y₂), S=(x₃,y₃) form a (nondegenerate) triangle
inscribed in the circle with center (u,v) and radius R. -/
def Admissible (x₁ y₁ x₂ y₂ x₃ y₃ : ℤ) (u v R : ℝ) : Prop :=
  (x₂ - x₁) * (y₃ - y₁) - (x₃ - x₁) * (y₂ - y₁) ≠ 0 ∧ 0 < R ∧
  ((x₁ : ℝ) - u) ^ 2 + ((y₁ : ℝ) - v) ^ 2 = R ^ 2 ∧
  ((x₂ : ℝ) - u) ^ 2 + ((y₂ : ℝ) - v) ^ 2 = R ^ 2 ∧
  ((x₃ : ℝ) - u) ^ 2 + ((y₃ : ℝ) - v) ^ 2 = R ^ 2

noncomputable abbrev answer : ℝ := 2

theorem statement :
    IsGreatest
      {k : ℝ | ∀ (x₁ y₁ x₂ y₂ x₃ y₃ : ℤ) (u v R : ℝ),
        Admissible x₁ y₁ x₂ y₂ x₃ y₃ u v R →
        ldist x₂ y₂ x₃ y₃ * ldist x₁ y₁ x₃ y₃ * ldist x₁ y₁ x₂ y₂ ≥ k * R}
      answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ (x₁ y₁ x₂ y₂ x₃ y₃ : ℤ) (u v R : ℝ),
    Admissible x₁ y₁ x₂ y₂ x₃ y₃ u v R := by
  refine ⟨0, 0, 1, 0, 0, 1, 1/2, 1/2, Real.sqrt 2 / 2, ?_⟩
  have h2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hp : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  refine ⟨by norm_num, by positivity, ?_, ?_, ?_⟩ <;>
    · push_cast; rw [div_pow, h2]; norm_num

end PA
