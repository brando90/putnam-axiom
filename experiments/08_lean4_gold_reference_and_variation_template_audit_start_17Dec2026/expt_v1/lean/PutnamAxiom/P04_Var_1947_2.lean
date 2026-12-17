import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Pow.Real

namespace PutnamAxiom.P04_Var_1947_2

noncomputable def template_fn (fc c x : ℝ) : ℝ := fc ^ ((x / c) ^ 2)

def SatisfiesEqAndAnchor (fc c : ℝ) (f : ℝ → ℝ) : Prop :=
  fc > 0 ∧ c > 0 ∧ f c = fc ∧
  ∀ u v : ℝ, f (Real.sqrt (u ^ 2 + v ^ 2)) = f u * f v

theorem gold_solves (fc c : ℝ) (hfc : fc > 0) (hc : c > 0) :
    SatisfiesEqAndAnchor fc c (template_fn fc c) := by
  refine ⟨hfc, hc, ?_, ?_⟩
  · unfold template_fn
    rw [div_self (ne_of_gt hc)]
    norm_num
  · intro u v
    unfold template_fn
    have hnn : 0 ≤ u ^ 2 + v ^ 2 := by positivity
    have hsq : (Real.sqrt (u ^ 2 + v ^ 2) / c) ^ 2 = (u / c) ^ 2 + (v / c) ^ 2 := by
      rw [div_pow, Real.sq_sqrt hnn]
      field_simp
    rw [hsq, Real.rpow_add hfc]

theorem witness : ∃ f : ℝ → ℝ, SatisfiesEqAndAnchor 2 15 f :=
  ⟨template_fn 2 15, gold_solves 2 15 (by norm_num) (by norm_num)⟩

theorem neg_control : ¬ SatisfiesEqAndAnchor 2 1 (fun x : ℝ => (2 : ℝ) ^ x) := by
  intro h
  have hfe := h.2.2.2 3 4
  have h34 : Real.sqrt ((3 : ℝ) ^ 2 + 4 ^ 2) = 5 := by
    have h25 : (3 : ℝ) ^ 2 + 4 ^ 2 = 5 ^ 2 := by norm_num
    rw [h25, Real.sqrt_sq (by norm_num)]
  rw [h34] at hfe
  have hlhs : (2 : ℝ) ^ (5 : ℝ) = 32 := by norm_num
  have hrhs : (2 : ℝ) ^ (3 : ℝ) * (2 : ℝ) ^ (4 : ℝ) = 128 := by norm_num
  linarith

end PutnamAxiom.P04_Var_1947_2
