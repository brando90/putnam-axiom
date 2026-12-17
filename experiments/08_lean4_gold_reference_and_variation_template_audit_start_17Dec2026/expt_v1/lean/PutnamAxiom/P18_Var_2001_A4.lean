import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.P18_Var_2001_A4

noncomputable def golden_ratio_conj : ℝ := (Real.sqrt 5 - 1) / 2
noncomputable def template_area (A : ℝ) : ℝ := A * (7 - 3 * Real.sqrt 5) / 4

def BisectedCevianAreaSpec (A ans : ℝ) : Prop :=
  A > 0 ∧ ans > 0 ∧ ans < A ∧
  ∃ z : ℝ, z > 0 ∧ z ^ 2 + z - 1 = 0 ∧ ans = |A - 3 * A * z / 2|

theorem gold_solves (A : ℝ) (hA : A > 0) : BisectedCevianAreaSpec A (template_area A) := by
  have hs5_gt : Real.sqrt 5 > 22 / 10 := by
    rw [gt_iff_lt, Real.lt_sqrt (by norm_num)]; norm_num
  have hs5_lt : Real.sqrt 5 < 23 / 10 := by
    rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have h7 : 7 - 3 * Real.sqrt 5 > 0 := by linarith
  have h7_lt4 : 7 - 3 * Real.sqrt 5 < 4 := by linarith
  refine ⟨hA, ?_, ?_, ?_⟩
  · unfold template_area; positivity
  · unfold template_area; nlinarith
  · refine ⟨golden_ratio_conj, ?_, ?_, ?_⟩
    · unfold golden_ratio_conj; linarith
    · unfold golden_ratio_conj
      have hsq : Real.sqrt 5 ^ 2 = 5 := Real.sq_sqrt (by norm_num)
      nlinarith
    · unfold template_area golden_ratio_conj
      have harg : A - 3 * A * ((Real.sqrt 5 - 1) / 2) / 2 = A * (7 - 3 * Real.sqrt 5) / 4 := by ring
      rw [harg, abs_of_pos (by positivity)]

theorem witness : ∃ ans : ℝ, BisectedCevianAreaSpec 15 ans ∧ ans = (105 - 45 * Real.sqrt 5) / 4 := by
  refine ⟨template_area 15, gold_solves 15 (by norm_num), ?_⟩
  unfold template_area; ring

theorem neg_control_negative_area : ¬ BisectedCevianAreaSpec 15 ((7 - 45 * Real.sqrt 5) / 4) := by
  intro h
  have hs5_gt : Real.sqrt 5 > 2 := by
    rw [gt_iff_lt, Real.lt_sqrt (by norm_num)]; norm_num
  linarith [h.2.1]

end PutnamAxiom.P18_Var_2001_A4
