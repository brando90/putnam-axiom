import Mathlib

namespace PA

-- @@core
noncomputable def sphereForce (ρ : ℝ → ℝ) (R r : ℝ) : ℝ :=
  ∫ s in (0 : ℝ)..R, if s < r then (4 * Real.pi * ρ s * s ^ 2) / r ^ 2 else 0

noncomputable abbrev answer (k R r : ℝ) : ℝ :=
  k * R ^ 4 / r ^ 2

theorem statement
    (R k : ℝ) (ρ : ℝ → ℝ) (r : ℝ)
    (hR : 0 < R)
    (hρ_cont : ContinuousOn ρ (Set.Icc 0 R))
    (hρ_nonneg : ∀ s ∈ Set.Icc 0 R, 0 ≤ ρ s)
    (hin : ∀ x, 0 ≤ x → x < R → sphereForce ρ R x = k * x ^ 2)
    (hout : R < r) :
    sphereForce ρ R r = answer k R r := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ (R k : ℝ) (ρ : ℝ → ℝ) (r : ℝ),
      0 < R ∧
      ContinuousOn ρ (Set.Icc 0 R) ∧
      (∀ s ∈ Set.Icc 0 R, 0 ≤ ρ s) ∧
      (∀ x, 0 ≤ x → x < R → sphereForce ρ R x = k * x ^ 2) ∧
      R < r := by
  refine ⟨1, 0, fun _ => 0, 2, by norm_num, continuousOn_const, ?_, ?_, by norm_num⟩
  · intro s _
    exact le_rfl
  · intro x _ _
    simp [sphereForce]

end PA
