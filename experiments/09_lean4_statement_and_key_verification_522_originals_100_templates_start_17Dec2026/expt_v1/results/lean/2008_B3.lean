import Mathlib

namespace PA

-- @@core
/-- A circle of radius `r` in ℝ⁴ with center `c` and orthonormal spanning vectors `u`, `v`
is contained in the unit hypercube `[0,1]^4`. -/
def CircleInCube (r : ℝ) : Prop :=
  ∃ c u v : Fin 4 → ℝ,
    (∑ i, u i ^ 2 = 1) ∧ (∑ i, v i ^ 2 = 1) ∧ (∑ i, u i * v i = 0) ∧
    ∀ θ : ℝ, ∀ i : Fin 4,
      0 ≤ c i + r * (Real.cos θ * u i + Real.sin θ * v i) ∧
      c i + r * (Real.cos θ * u i + Real.sin θ * v i) ≤ 1

noncomputable abbrev answer : ℝ := Real.sqrt 2 / 2

theorem statement : IsGreatest {r : ℝ | 0 < r ∧ CircleInCube r} answer := by sorry

-- @@nonvac
theorem nonvacuity : ∃ r : ℝ, 0 < r ∧ CircleInCube r := by
  refine ⟨1/2, by norm_num, fun _ => 1/2, ![1,0,0,0], ![0,1,0,0], ?_, ?_, ?_, ?_⟩
  · simp [Fin.sum_univ_four]
  · simp [Fin.sum_univ_four]
  · simp [Fin.sum_univ_four]
  · intro θ i
    have h1 := Real.cos_le_one θ
    have h2 := Real.neg_one_le_cos θ
    have h3 := Real.sin_le_one θ
    have h4 := Real.neg_one_le_sin θ
    fin_cases i <;> simp <;> (try constructor) <;> linarith

end PA
