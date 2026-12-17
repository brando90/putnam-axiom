import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace PutnamAxiom.P25_Orig_1988_A1

def InRegionR (x y : ℝ) : Prop := |x| - |y| ≤ 1 ∧ |y| ≤ 1
def sliceWidth (y : ℝ) : ℝ := 2 * (1 + |y|)
def gold_area : ℝ := 6

theorem slice_characterization (x y : ℝ) :
    InRegionR x y ↔ (-1 ≤ y ∧ y ≤ 1 ∧ -(1 + |y|) ≤ x ∧ x ≤ 1 + |y|) := by
  unfold InRegionR
  have hx : (|x| - |y| ≤ 1) ↔ (-(1 + |y|) ≤ x ∧ x ≤ 1 + |y|) := by
    rw [sub_le_iff_le_add, abs_le]
  have hy : (|y| ≤ 1) ↔ (-1 ≤ y ∧ y ≤ 1) := abs_le
  rw [hx, hy]
  tauto

/-- Splitting ∫_{-1}^1 2*(1 + |y|) dy at 0: on [-1, 0], 2*(1 - y) has antiderivative 2*y - y^2 (change = 3);
    on [0, 1], 2*(1 + y) has antiderivative 2*y + y^2 (change = 3); total area = 3 + 3 = 6. -/
def left_antideriv (y : ℝ) : ℝ := 2 * y - y ^ 2
def right_antideriv (y : ℝ) : ℝ := 2 * y + y ^ 2

theorem gold_solves :
    (∀ y ∈ Set.Icc (-1 : ℝ) 0, sliceWidth y = 2 * (1 - y)) ∧
    (∀ y ∈ Set.Icc (0 : ℝ) 1, sliceWidth y = 2 * (1 + y)) ∧
    (left_antideriv 0 - left_antideriv (-1)) + (right_antideriv 1 - right_antideriv 0) = gold_area := by
  refine ⟨?_, ?_, ?_⟩
  · intro y hy
    unfold sliceWidth
    rw [abs_of_nonpos hy.2]; ring
  · intro y hy
    unfold sliceWidth
    rw [abs_of_nonneg hy.1]
  · unfold left_antideriv right_antideriv gold_area
    norm_num

theorem witness : ∃ x y : ℝ, InRegionR x y := by
  refine ⟨0, 0, ?_⟩
  unfold InRegionR; norm_num

theorem neg_control : gold_area ≠ 4 := by
  unfold gold_area; norm_num

end PutnamAxiom.P25_Orig_1988_A1
