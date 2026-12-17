import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Log.Basic

namespace PutnamAxiom.P32_Orig_2022_A1

noncomputable def r_plus (a : ℝ) : ℝ := (1 + Real.sqrt (1 - a ^ 2)) / a
noncomputable def r_minus (a : ℝ) : ℝ := (1 - Real.sqrt (1 - a ^ 2)) / a

noncomputable def thresh_b (a r : ℝ) : ℝ := Real.log (1 + r ^ 2) - a * r
noncomputable def gold_sum (a : ℝ) : ℝ := Real.log (4 / a ^ 2) - 2
noncomputable def buggy_main_sum (a : ℝ) : ℝ := 2 * Real.log (2 - 2 / a) - 2

/-- For 0 < |a| < 1, the two tangent slopes 2*r/(1+r^2) = a satisfy a*r^2 - 2*r + a = 0,
    with r_+ + r_- = 2/a, r_+ * r_- = 1, (1 + r_+^2)*(1 + r_-^2) = 4/a^2, so b_+ + b_- = ln(4/a^2) - 2. -/
theorem gold_solves (a : ℝ) (ha0 : a ≠ 0) (ha1 : |a| < 1) :
    thresh_b a (r_plus a) + thresh_b a (r_minus a) = gold_sum a := by
  have ha2 : a ^ 2 < 1 := by
    have hsq : |a| ^ 2 < 1 ^ 2 := sq_lt_sq.mpr (by simpa using ha1)
    simpa [sq_abs] using hsq
  have h1ma2 : 0 ≤ 1 - a ^ 2 := by linarith
  have hsq_rt : Real.sqrt (1 - a ^ 2) ^ 2 = 1 - a ^ 2 := Real.sq_sqrt h1ma2
  unfold thresh_b gold_sum
  have hpos1 : 0 < 1 + (r_plus a) ^ 2 := by positivity
  have hpos2 : 0 < 1 + (r_minus a) ^ 2 := by positivity
  have hprod : (1 + (r_plus a) ^ 2) * (1 + (r_minus a) ^ 2) = 4 / a ^ 2 := by
    unfold r_plus r_minus
    field_simp
    set s := Real.sqrt (1 - a ^ 2)
    have hpoly : (a ^ 2 + (1 + s) ^ 2) * (a ^ 2 + (1 - s) ^ 2) = (a ^ 2 + 1 + s ^ 2) ^ 2 - 4 * s ^ 2 := by ring
    rw [hpoly, hsq_rt]
    ring
  have hsum_r : a * (r_plus a) + a * (r_minus a) = 2 := by
    unfold r_plus r_minus
    field_simp
    ring
  have hlog : Real.log (1 + (r_plus a) ^ 2) + Real.log (1 + (r_minus a) ^ 2) =
      Real.log ((1 + (r_plus a) ^ 2) * (1 + (r_minus a) ^ 2)) :=
    (Real.log_mul (ne_of_gt hpos1) (ne_of_gt hpos2)).symm
  linarith [hlog, congrArg Real.log hprod]

theorem witness : ∃ a : ℝ, a ≠ 0 ∧ |a| < 1 ∧
    thresh_b a (r_plus a) + thresh_b a (r_minus a) = gold_sum a := by
  have hhalf : |(1 / 2 : ℝ)| < 1 := by rw [abs_of_pos (by norm_num)]; norm_num
  exact ⟨1 / 2, by norm_num, hhalf, gold_solves (1 / 2) (by norm_num) hhalf⟩

/-- At a = 1/2: 2 - 2/a = -2 < 0 (not even in the real log domain!), and under Real.log(-2) = Real.log(2),
    2*ln(2) - 2 != ln(16) - 2 = 4*ln(2) - 2. -/
theorem neg_control_main_wrong_at_half :
    2 - 2 / (1 / 2 : ℝ) < 0 ∧ buggy_main_sum (1 / 2) ≠ gold_sum (1 / 2) := by
  constructor
  · norm_num
  · unfold buggy_main_sum gold_sum
    have h1 : (2 : ℝ) - 2 / (1 / 2) = -2 := by norm_num
    have h2 : (4 : ℝ) / (1 / 2) ^ 2 = 2 ^ 4 := by norm_num
    rw [h1, Real.log_neg_eq_log, h2, Real.log_pow]
    push_cast
    have hlog2 : Real.log 2 > 0 := Real.log_pos (by norm_num)
    linarith

end PutnamAxiom.P32_Orig_2022_A1
