import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace PutnamAxiom.P07_Var_1948_2

noncomputable def frustum_vol (R r : ℝ) : ℝ :=
  let H := 4 * R * r / (R + r)
  let c2 := 4 * R * r / (R + r) ^ 2
  (Real.pi / 3) * H * (r ^ 2 * c2 + R * r * c2 + R ^ 2 * c2)

noncomputable def cap_vol (rad h : ℝ) : ℝ :=
  (Real.pi / 3) * h ^ 2 * (3 * rad - h)

noncomputable def ring_vol_geometric (R r : ℝ) : ℝ :=
  let h := 2 * R * r / (R + r)
  frustum_vol R r - cap_vol r h - cap_vol R h

noncomputable def template_ans (R r : ℝ) : ℝ :=
  (4 * Real.pi / 3) * (R ^ 2 * r ^ 2 / (R + r))

theorem gold_solves (R r : ℝ) (hR : R > 0) (hr : r > 0) :
    ring_vol_geometric R r = template_ans R r ∧ template_ans R r > 0 := by
  have hsum : R + r > 0 := by linarith
  have hne : R + r ≠ 0 := ne_of_gt hsum
  constructor
  · unfold ring_vol_geometric frustum_vol cap_vol template_ans
    field_simp
    ring
  · unfold template_ans; positivity

theorem witness : ∃ R r : ℝ, R > 0 ∧ r > 0 ∧ ring_vol_geometric R r = template_ans R r :=
  ⟨2, 1, by norm_num, by norm_num, (gold_solves 2 1 (by norm_num) (by norm_num)).1⟩

theorem neg_control (R r : ℝ) (hR : R > 0) (hr : r > 0) :
    ring_vol_geometric R r ≠ -(4 * Real.pi / 3) * (R ^ 2 / (R + r)) := by
  rcases gold_solves R r hR hr with ⟨heq, hpos⟩
  rw [heq]
  have hsum : R + r > 0 := by linarith
  have hpi : Real.pi > 0 := Real.pi_pos
  have hp : (4 * Real.pi / 3) * (R ^ 2 / (R + r)) > 0 := by positivity
  linarith

end PutnamAxiom.P07_Var_1948_2
