import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.P16_Var_1993_A1

/-- Equal shaded areas <=> net integral ∫_0^b ((α x - β x^3) - v) dx = 0 with v = α b - β b^3 (b > 0),
    which evaluates to α b^2 / 2 - β b^4 / 4 - v b = 0. -/
noncomputable def net_area (α β b v : ℝ) : ℝ :=
  α * b ^ 2 / 2 - β * b ^ 4 / 4 - v * b

noncomputable def template_b (α β : ℝ) : ℝ := Real.sqrt (2 * α / (3 * β))
noncomputable def template_v (α β : ℝ) : ℝ := (α / 3) * Real.sqrt (2 * α / (3 * β))

def EqualAreaSpec (α β b v : ℝ) : Prop :=
  α > 0 ∧ β > 0 ∧ b > 0 ∧ v = α * b - β * b ^ 3 ∧ net_area α β b v = 0

theorem gold_solves (α β : ℝ) (hα : α > 0) (hβ : β > 0) :
    EqualAreaSpec α β (template_b α β) (template_v α β) := by
  have hfrac : 2 * α / (3 * β) > 0 := by positivity
  have hb_sq : (template_b α β) ^ 2 = 2 * α / (3 * β) := Real.sq_sqrt (le_of_lt hfrac)
  refine ⟨hα, hβ, ?_, ?_, ?_⟩
  · unfold template_b; exact Real.sqrt_pos.mpr hfrac
  · have hpow3 : (template_b α β) ^ 3 = (template_b α β) * (template_b α β) ^ 2 := by ring
    rw [hpow3, hb_sq]
    unfold template_v template_b
    field_simp
    ring
  · unfold net_area
    have hpow3 : (template_b α β) ^ 3 = (template_b α β) * (template_b α β) ^ 2 := by ring
    have hpow4 : (template_b α β) ^ 4 = ((template_b α β) ^ 2) ^ 2 := by ring
    have hv_eq : template_v α β = (α / 3) * template_b α β := rfl
    rw [hv_eq, hpow4]
    have hmul : template_b α β * template_b α β = (template_b α β) ^ 2 := by ring
    have hlin : α * template_b α β ^ 2 / 2 - β * (template_b α β ^ 2) ^ 2 / 4 - α / 3 * template_b α β * template_b α β =
        α * (template_b α β ^ 2) / 6 - β * (template_b α β ^ 2) ^ 2 / 4 := by ring
    rw [hlin, hb_sq]
    field_simp
    ring

theorem orig_2_3 : template_v 2 3 = 4 / 9 := by
  unfold template_v
  have h1 : (2 * (2 : ℝ) / (3 * 3)) = (2 / 3 : ℝ) ^ 2 := by norm_num
  rw [h1, Real.sqrt_sq (by norm_num)]
  norm_num

theorem var1_63_28 : (template_v 63 28) ^ 2 = (21 * Real.sqrt 6 / 2) ^ 2 := by
  unfold template_v
  have h1 : 2 * (63 : ℝ) / (3 * 28) = 3 / 2 := by norm_num
  rw [h1, mul_pow, Real.sq_sqrt (by norm_num), div_pow, div_pow, mul_pow, Real.sq_sqrt (by norm_num)]
  norm_num

theorem witness : ∃ b v : ℝ, EqualAreaSpec 2 3 b v ∧ v = 4 / 9 :=
  ⟨template_b 2 3, template_v 2 3, gold_solves 2 3 (by norm_num) (by norm_num), orig_2_3⟩

theorem neg_control_float_inexact : (2761676392789957 : ℝ) / 100000000000000 ≠ 21 * Real.sqrt 6 / 2 := by
  intro h
  have h2 : ((2761676392789957 : ℝ) / 100000000000000) ^ 2 = (21 * Real.sqrt 6 / 2) ^ 2 :=
    congrArg (fun u => u ^ 2) h
  rw [div_pow, div_pow, mul_pow, Real.sq_sqrt (by norm_num)] at h2
  norm_num at h2

end PutnamAxiom.P16_Var_1993_A1
