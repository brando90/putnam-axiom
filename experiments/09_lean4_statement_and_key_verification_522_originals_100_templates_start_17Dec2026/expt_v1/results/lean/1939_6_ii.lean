import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ :=
  fun V g h => (V / g) * Real.sqrt (V ^ 2 - 2 * g * h)

def CanStrike (h V g x_a y_a x_g y_g : ℝ) : Prop :=
  ∃ t : ℝ, 0 < t ∧
    ∃ α : ℝ, α ∈ Set.Icc 0 (Real.pi / 2) ∧
      ∃ θ : ℝ,
        x_g + V * t * Real.cos α * Real.cos θ = x_a ∧
        y_g + V * t * Real.cos α * Real.sin θ = y_a ∧
        V * t * Real.sin α - (1 / 2 : ℝ) * g * t ^ 2 = h

theorem statement
    (h V g x_a y_a : ℝ)
    (hh : 0 < h) (hV : 0 < V) (hg : 0 < g)
    (hstrike : ∃ x_g y_g : ℝ, CanStrike h V g x_a y_a x_g y_g) :
    IsLeast
      {r : ℝ | ∀ x_g y_g : ℝ, CanStrike h V g x_a y_a x_g y_g →
        Real.sqrt ((x_g - x_a) ^ 2 + (y_g - y_a) ^ 2) ≤ r}
      (answer V g h) := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ h V g x_a y_a : ℝ,
      0 < h ∧ 0 < V ∧ 0 < g ∧
      (∃ x_g y_g : ℝ, CanStrike h V g x_a y_a x_g y_g) := by
  refine ⟨2, 3, 2, 0, 0, by norm_num, by norm_num, by norm_num, 0, 0, ?_⟩
  unfold CanStrike
  refine ⟨1, by norm_num, Real.pi / 2, Set.mem_Icc.mpr ⟨by linarith [Real.pi_pos], le_rfl⟩, 0, ?_, ?_, ?_⟩
  · rw [Real.cos_pi_div_two]
    ring
  · rw [Real.cos_pi_div_two]
    ring
  · rw [Real.sin_pi_div_two]
    norm_num

end PA
