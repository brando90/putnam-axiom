import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.P17_Var_1998_A1

noncomputable def template_side (R H : ℝ) : ℝ :=
  2 * R * H / (2 * R + Real.sqrt 2 * H)

def ConeInscribedCubeSpec (R H s : ℝ) : Prop :=
  R > 0 ∧ H > 0 ∧ s > 0 ∧ s / H = (R - s * Real.sqrt 2 / 2) / R

theorem gold_solves (R H : ℝ) (hR : R > 0) (hH : H > 0) :
    ConeInscribedCubeSpec R H (template_side R H) := by
  have hs2 : Real.sqrt 2 > 0 := Real.sqrt_pos.mpr (by norm_num)
  have hden : 2 * R + Real.sqrt 2 * H > 0 := by positivity
  refine ⟨hR, hH, ?_, ?_⟩
  · unfold template_side; positivity
  · unfold template_side
    field_simp
    ring

theorem var1_rationalized_eq :
    template_side 284 28 = (282296 - 13916 * Real.sqrt 2) / 10033 := by
  unfold template_side
  have hs2 : Real.sqrt 2 > 0 := Real.sqrt_pos.mpr (by norm_num)
  have hden : (2 : ℝ) * 284 + Real.sqrt 2 * 28 ≠ 0 := ne_of_gt (by positivity)
  rw [div_eq_div_iff hden (by norm_num)]
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  nlinarith

theorem witness : ∃ s : ℝ, ConeInscribedCubeSpec 1 3 s ∧ s = (9 * Real.sqrt 2 - 6) / 7 := by
  refine ⟨template_side 1 3, gold_solves 1 3 (by norm_num) (by norm_num), ?_⟩
  unfold template_side
  have hs2 : Real.sqrt 2 > 0 := Real.sqrt_pos.mpr (by norm_num)
  have hden : (2 : ℝ) * 1 + Real.sqrt 2 * 3 ≠ 0 := ne_of_gt (by positivity)
  rw [div_eq_div_iff hden (by norm_num)]
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  nlinarith

theorem neg_control_main_wrong :
    ¬ ConeInscribedCubeSpec 284 28 ((784 * Real.sqrt 2 - 15904) / (-160528)) := by
  intro h
  rcases h with ⟨_, _, _, heq⟩
  have hs_14 : Real.sqrt 2 > 14 / 10 := by
    rw [gt_iff_lt, Real.lt_sqrt (by norm_num)]; norm_num
  have hs_15 : Real.sqrt 2 < 15 / 10 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  nlinarith

end PutnamAxiom.P17_Var_1998_A1
