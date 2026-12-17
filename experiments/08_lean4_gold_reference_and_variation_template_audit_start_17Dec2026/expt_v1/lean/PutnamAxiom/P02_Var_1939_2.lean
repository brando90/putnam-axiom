import Mathlib.Tactic

namespace PutnamAxiom.P02_Var_1939_2

def slope_cubic (x : ℝ) : ℝ := 3 * x ^ 2
def template_ratio (r : ℕ) : ℝ := (4 : ℝ) ^ r

def TangentMeetsAgain (x0 x1 : ℝ) : Prop :=
  x0 ≠ 0 ∧ x1 ≠ x0 ∧ x1 ^ 3 - x0 ^ 3 = slope_cubic x0 * (x1 - x0)

def SolvesRatioOneStep (ratio : ℝ) : Prop :=
  ∀ x0 x1 : ℝ, TangentMeetsAgain x0 x1 → slope_cubic x1 = ratio * slope_cubic x0

theorem witness : ∃ x0 x1 : ℝ, TangentMeetsAgain x0 x1 := by
  refine ⟨1, -2, ?_⟩
  unfold TangentMeetsAgain slope_cubic
  norm_num

theorem gold_solves : SolvesRatioOneStep (template_ratio 1) := by
  intro x0 x1 ⟨_, hx1, htan⟩
  unfold slope_cubic template_ratio at *
  have hfac : (x1 - x0) ^ 2 * (x1 + 2 * x0) = 0 := by linarith
  have hneq : (x1 - x0) ^ 2 ≠ 0 := pow_ne_zero 2 (sub_ne_zero.mpr hx1)
  have hsum : x1 + 2 * x0 = 0 := (mul_eq_zero.mp hfac).resolve_left hneq
  have hx1_eq : x1 = -2 * x0 := by linarith
  rw [hx1_eq]
  ring

theorem iterated_solves (r : ℕ) (x0 : ℝ) :
    slope_cubic (((-2 : ℝ) ^ r) * x0) = template_ratio r * slope_cubic x0 := by
  unfold slope_cubic template_ratio
  have h4 : (4 : ℝ) ^ r = ((-2 : ℝ) ^ r) ^ 2 := by
    rw [← pow_mul, mul_comm r 2, pow_mul]
    norm_num
  rw [h4]
  ring

theorem neg_control : ¬ SolvesRatioOneStep 2 := by
  intro h
  have h12 : TangentMeetsAgain 1 (-2) := by unfold TangentMeetsAgain slope_cubic; norm_num
  have heq := h 1 (-2) h12
  unfold slope_cubic at heq
  norm_num at heq

end PutnamAxiom.P02_Var_1939_2
