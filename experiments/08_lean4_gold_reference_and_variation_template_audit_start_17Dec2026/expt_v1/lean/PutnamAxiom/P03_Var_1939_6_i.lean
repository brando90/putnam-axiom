import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace PutnamAxiom.P03_Var_1939_6_i

noncomputable def deltoid_area (r : ℝ) : ℝ := 2 * Real.pi * r ^ 2
noncomputable def deltoid_x (r θ : ℝ) : ℝ := r * (2 * Real.cos θ + Real.cos (2 * θ))
noncomputable def deltoid_y (r θ : ℝ) : ℝ := r * (2 * Real.sin θ - Real.sin (2 * θ))
noncomputable def deltoid_dx (r θ : ℝ) : ℝ := r * (-2 * Real.sin θ - 2 * Real.sin (2 * θ))
noncomputable def deltoid_dy (r θ : ℝ) : ℝ := r * (2 * Real.cos θ - 2 * Real.cos (2 * θ))

noncomputable def greens_integrand (r θ : ℝ) : ℝ :=
  (deltoid_x r θ * deltoid_dy r θ - deltoid_y r θ * deltoid_dx r θ) / 2

def AreaSpec (r area : ℝ) : Prop :=
  r > 0 ∧ area > 0 ∧
  (∀ θ : ℝ, greens_integrand r θ = r ^ 2 * (1 - Real.cos (3 * θ))) ∧
  area = 2 * Real.pi * r ^ 2

theorem gold_solves (r : ℝ) (hr : r > 0) : AreaSpec r (deltoid_area r) := by
  refine ⟨hr, ?_, ?_, ?_⟩
  · unfold deltoid_area; positivity
  · intro θ
    unfold greens_integrand deltoid_x deltoid_y deltoid_dx deltoid_dy
    have hc3 : Real.cos (3 * θ) = Real.cos (2 * θ + θ) := by ring_nf
    rw [hc3, Real.cos_add]
    have hsc : Real.sin θ ^ 2 + Real.cos θ ^ 2 = 1 := Real.sin_sq_add_cos_sq θ
    have hsc2 : Real.sin (2 * θ) ^ 2 + Real.cos (2 * θ) ^ 2 = 1 := Real.sin_sq_add_cos_sq (2 * θ)
    nlinarith
  · unfold deltoid_area; ring

theorem witness : ∃ r : ℝ, AreaSpec r (deltoid_area r) :=
  ⟨1, gold_solves 1 (by norm_num)⟩

theorem neg_control (r : ℝ) (hr : r > 0) : ¬ AreaSpec r (-2 * Real.pi) := by
  intro h
  have hpi : Real.pi > 0 := Real.pi_pos
  linarith [h.2.1]

end PutnamAxiom.P03_Var_1939_6_i
