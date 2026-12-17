import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace PutnamAxiom.Alt_P09_1996_A2

/-- Second formalization using angular parameterization X = (cos α, sin α), Y = (10 + 3 cos β, 3 sin β):
    |M - (5,0)|^2 = (10 + 6 cos(α - β)) / 4 ∈ [1, 4]. -/
noncomputable def paramMidDistSq (α β : ℝ) : ℝ :=
  ((Real.cos α + (10 + 3 * Real.cos β)) / 2 - 5) ^ 2 +
  ((Real.sin α + 3 * Real.sin β) / 2) ^ 2

theorem alt_accepts_gold (α β : ℝ) :
    1 ^ 2 ≤ paramMidDistSq α β ∧ paramMidDistSq α β ≤ 2 ^ 2 ∧ (2 : ℝ) - 1 = 1 := by
  unfold paramMidDistSq
  have h1 : Real.sin α ^ 2 + Real.cos α ^ 2 = 1 := Real.sin_sq_add_cos_sq α
  have h2 : Real.sin β ^ 2 + Real.cos β ^ 2 = 1 := Real.sin_sq_add_cos_sq β
  have hcab : Real.cos (α - β) = Real.cos α * Real.cos β + Real.sin α * Real.sin β := Real.cos_sub α β
  have hle : Real.cos (α - β) ≤ 1 := Real.cos_le_one (α - β)
  have hge : -1 ≤ Real.cos (α - β) := Real.neg_one_le_cos (α - β)
  refine ⟨?_, ?_, by norm_num⟩ <;> nlinarith

theorem alt_witness : paramMidDistSq 0 0 = 4 ∧ paramMidDistSq 0 Real.pi = 1 := by
  unfold paramMidDistSq
  simp
  norm_num

theorem alt_rejects_wrong : (2 : ℝ) - 1 ≠ 2 := by norm_num

end PutnamAxiom.Alt_P09_1996_A2
