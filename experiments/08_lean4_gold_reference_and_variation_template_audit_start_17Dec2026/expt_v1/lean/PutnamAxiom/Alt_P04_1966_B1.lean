import Mathlib.Tactic

namespace PutnamAxiom.Alt_P04_1966_B1

/-- Second formalization via IsLeastUpperBound over axis-aligned rectangle polygons [0, w] x [0, h] ⊆ [0, L]^2. -/
def RectSideSqSum (w h : ℝ) : ℝ := 2 * w ^ 2 + 2 * h ^ 2

def IsRectLUB (L ub : ℝ) : Prop :=
  (∀ w h : ℝ, 0 ≤ w → w ≤ L → 0 ≤ h → h ≤ L → RectSideSqSum w h ≤ ub) ∧
  (∃ w h : ℝ, 0 ≤ w ∧ w ≤ L ∧ 0 ≤ h ∧ h ≤ L ∧ RectSideSqSum w h = ub)

theorem alt_accepts_gold (L : ℝ) (hL : L > 0) : IsRectLUB L (4 * L ^ 2) := by
  constructor
  · intro w h hw0 hwL hh0 hhL
    unfold RectSideSqSum
    nlinarith
  · refine ⟨L, L, le_of_lt hL, le_rfl, le_of_lt hL, le_rfl, ?_⟩
    unfold RectSideSqSum; ring

theorem alt_witness : IsRectLUB 46 8464 := by
  convert alt_accepts_gold 46 (by norm_num) using 1
  norm_num

theorem alt_rejects_wrong : ¬ IsRectLUB 46 184 := by
  intro h
  have hle := h.1 46 46 (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  unfold RectSideSqSum at hle
  norm_num at hle

end PutnamAxiom.Alt_P04_1966_B1
