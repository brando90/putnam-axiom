import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace PutnamAxiom.P14_Var_1970_A6

noncomputable def survival_prob (L1 L2 L3 t : ℝ) : ℝ :=
  (L1 - t) * (L2 - t) * (L3 - t) / (L1 * L2 * L3)

noncomputable def antideriv (L1 L2 L3 t : ℝ) : ℝ :=
  (L1 * L2 * L3 * t - (L1 * L2 + L1 * L3 + L2 * L3) * (t ^ 2 / 2) +
   (L1 + L2 + L3) * (t ^ 3 / 3) - t ^ 4 / 4) / (L1 * L2 * L3)

noncomputable def template_ans (L1 L2 L3 : ℝ) : ℝ :=
  L1 / 2 - L1 ^ 2 * (L2 + L3) / (6 * L2 * L3) + L1 ^ 3 / (12 * L2 * L3)

noncomputable def buggy_main_ans (L1 L2 L3 : ℝ) : ℝ :=
  (1 / 2) * L1 ^ 2 * L2 * L3 - (1 / 6) * L1 ^ 3 * (L2 + L3) + (1 / 12) * L1 ^ 4

/-- Exact antiderivative evaluation from t = 0 to t = L1 gives template_ans and satisfies 0 < E[min] <= L1. -/
theorem gold_solves (L1 L2 L3 : ℝ) (h1 : 0 < L1) (h12 : L1 ≤ L2) (h23 : L2 ≤ L3) :
    antideriv L1 L2 L3 L1 - antideriv L1 L2 L3 0 = template_ans L1 L2 L3 ∧
    0 < template_ans L1 L2 L3 ∧ template_ans L1 L2 L3 ≤ L1 := by
  have h2 : 0 < L2 := lt_of_lt_of_le h1 h12
  have h3 : 0 < L3 := lt_of_lt_of_le h2 h23
  refine ⟨?_, ?_, ?_⟩
  · unfold antideriv template_ans
    field_simp
    ring
  · unfold template_ans
    have hden : 0 < 12 * L2 * L3 := by positivity
    have hnum : 0 < L1 * (6 * L2 * L3 - 2 * L1 * (L2 + L3) + L1 ^ 2) := by
      apply mul_pos h1
      nlinarith
    have hrew : L1 / 2 - L1 ^ 2 * (L2 + L3) / (6 * L2 * L3) + L1 ^ 3 / (12 * L2 * L3) =
        L1 * (6 * L2 * L3 - 2 * L1 * (L2 + L3) + L1 ^ 2) / (12 * L2 * L3) := by
      field_simp; ring
    rw [hrew]
    exact div_pos hnum hden
  · unfold template_ans
    have hden : 0 < 12 * L2 * L3 := by positivity
    have hrew : L1 - (L1 / 2 - L1 ^ 2 * (L2 + L3) / (6 * L2 * L3) + L1 ^ 3 / (12 * L2 * L3)) =
        L1 * (6 * L2 * L3 + 2 * L1 * (L2 + L3) - L1 ^ 2) / (12 * L2 * L3) := by
      field_simp; ring
    have hdiff_nn : 0 ≤ L1 * (6 * L2 * L3 + 2 * L1 * (L2 + L3) - L1 ^ 2) / (12 * L2 * L3) := by
      apply div_nonneg _ (le_of_lt hden)
      apply mul_nonneg (le_of_lt h1)
      nlinarith
    linarith

theorem v5_instance_1_2_3 : template_ans 1 2 3 = 3 / 8 := by
  unfold template_ans
  norm_num

theorem witness : ∃ L1 L2 L3 : ℝ, 0 < L1 ∧ L1 ≤ L2 ∧ L2 ≤ L3 ∧ template_ans L1 L2 L3 = 3 / 8 :=
  ⟨1, 2, 3, by norm_num, by norm_num, by norm_num, v5_instance_1_2_3⟩

/-- Negative control: main's unnormalized key for L=(1, 2, 3) gives 9/4 = 2.25 > L1 = 1, impossible for min <= 1! -/
theorem neg_control_main_exceeds_max : buggy_main_ans 1 2 3 > 1 := by
  unfold buggy_main_ans
  norm_num

end PutnamAxiom.P14_Var_1970_A6
