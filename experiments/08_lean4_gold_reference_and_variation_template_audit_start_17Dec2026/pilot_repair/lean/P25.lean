import Mathlib

namespace P25
open MeasureTheory Set
noncomputable section

-- Use the Cartesian coordinates in the order (y,x) for horizontal sections.
def R : Set (ℝ × ℝ) := {p | |p.2| - |p.1| ≤ 1 ∧ |p.1| ≤ 1}
def lo (y : ℝ) := -(1 + |y|)
def hi (y : ℝ) := 1 + |y|
def Spec (a : ℝ) : Prop := (volume R).toReal = a
def gold : ℝ := 6
def wrong : ℝ := 4

theorem sections :
    volume R = volume (regionBetween lo hi (Icc (-1) 1)) := by
  have hm : MeasurableSet R :=
    (measurableSet_le (measurable_snd.abs.sub measurable_fst.abs)
      measurable_const).inter (measurableSet_le measurable_fst.abs measurable_const)
  have hm' : MeasurableSet (regionBetween lo hi (Icc (-1) 1)) :=
    measurableSet_regionBetween (by unfold lo; fun_prop) (by unfold hi; fun_prop) measurableSet_Icc
  change (volume.prod volume) R = (volume.prod volume) _
  rw [Measure.prod_apply hm, Measure.prod_apply hm']
  apply lintegral_congr
  intro y
  by_cases hy : |y| ≤ 1
  · have hy' : y ∈ Icc (-1 : ℝ) 1 := abs_le.mp hy
    have he : Prod.mk y ⁻¹' R = Icc (lo y) (hi y) := by
      ext x
      simp [R, abs_le, lo, hi, hy'.1, hy'.2]
    have he' : Prod.mk y ⁻¹' regionBetween lo hi (Icc (-1) 1) = Ioo (lo y) (hi y) := by
      ext x
      simp only [regionBetween, mem_preimage, mem_setOf_eq, hy', true_and]
    rw [he, he', Real.volume_Icc, Real.volume_Ioo]
  · have hy' : y ∉ Icc (-1 : ℝ) 1 := fun h => hy (abs_le.mpr h)
    have he : Prod.mk y ⁻¹' R = ∅ := by ext x; simp [R, hy]
    have he' : Prod.mk y ⁻¹' regionBetween lo hi (Icc (-1) 1) = ∅ := by
      ext x
      simp only [regionBetween, mem_preimage, mem_setOf_eq, hy', false_and, notMem_empty]
    rw [he, he']

theorem width_integral : (∫ y in (-1 : ℝ)..1, |y|) = 1 := by
  rw [← intervalIntegral.integral_add_adjacent_intervals
    ((show Continuous (fun y : ℝ => |y|) from continuous_id.abs).intervalIntegrable (-1) 0) ((show Continuous (fun y : ℝ => |y|) from continuous_id.abs).intervalIntegrable 0 1)]
  have hl : (∫ y in (-1 : ℝ)..0, |y|) = ∫ y in (-1 : ℝ)..0, -y := by
    apply intervalIntegral.integral_congr
    intro y hy
    rw [uIcc_of_le (by norm_num : (-1 : ℝ) ≤ 0)] at hy
    exact abs_of_nonpos hy.2
  have hr : (∫ y in (0 : ℝ)..1, |y|) = ∫ y in (0 : ℝ)..1, y := by
    apply intervalIntegral.integral_congr
    intro y hy
    rw [uIcc_of_le (by norm_num : (0 : ℝ) ≤ 1)] at hy
    exact abs_of_nonneg hy.1
  rw [hl, hr, intervalIntegral.integral_neg, integral_id, integral_id]
  norm_num

theorem solves : Spec gold := by
  have hlo : Continuous lo := by unfold lo; fun_prop
  have hhi : Continuous hi := by unfold hi; fun_prop
  have hw : hi - lo = fun y : ℝ => 2 * (1 + |y|) := by
    ext y; simp only [Pi.sub_apply, lo, hi]; ring
  unfold Spec gold
  rw [sections]
  change ((volume.prod volume) (regionBetween lo hi (Icc (-1) 1))).toReal = 6
  rw [volume_regionBetween_eq_integral (μ := volume) (s := Icc (-1) 1)
    (hlo.integrableOn_Icc) (hhi.integrableOn_Icc) measurableSet_Icc
    (by intro y _; unfold lo hi; linarith [abs_nonneg y]), hw,
    integral_Icc_eq_integral_Ioc, ← intervalIntegral.integral_of_le (by norm_num : (-1 : ℝ) ≤ 1),
    intervalIntegral.integral_const_mul,
    intervalIntegral.integral_add intervalIntegrable_const ((show Continuous (fun y : ℝ => |y|) from continuous_id.abs).intervalIntegrable _ _),
    integral_one, width_integral, ENNReal.toReal_ofReal (by norm_num)]
  norm_num

theorem witness : ((0,0) : ℝ × ℝ) ∈ R := by simp [R]
theorem negative : ¬ Spec wrong := by
  unfold Spec wrong
  rw [show (volume R).toReal = gold from solves]
  norm_num [gold]

end
end P25
