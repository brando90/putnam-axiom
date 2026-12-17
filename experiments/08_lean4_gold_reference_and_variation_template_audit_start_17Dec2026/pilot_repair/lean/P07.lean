import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic
import Mathlib.MeasureTheory.Measure.Lebesgue.VolumeOfBalls

namespace P07
open MeasureTheory
noncomputable section

-- Assume positive unequal radii, externally touching spheres and their external
-- common tangent cone. Orient the axis so the centers are at -r and R, with
-- origin at contact. A point (z,w) has axial coordinate z and transverse w ∈ ℂ.
def h (r R : ℝ) := 2*r*R/(r+R)
def coneSq (r R z : ℝ) := (2*r*R+(R-r)*z)^2/(4*r*R)

-- Between the tangency planes, inside the cone and outside both balls.
def ringRegion (r R : ℝ) : Set (ℝ × ℂ) :=
  {p | -h r R < p.1 ∧ p.1 < h r R ∧
       ‖p.2‖^2 < coneSq r R p.1 ∧
       r^2 < (p.1+r)^2+‖p.2‖^2 ∧ R^2 < (p.1-R)^2+‖p.2‖^2}

def Spec (r R a : ℝ) : Prop :=
  volume (ringRegion r R) ≠ ⊤ ∧ (volume (ringRegion r R)).toReal = a

def gold (r R : ℝ) := 4 * Real.pi / 3 * (R^2*r^2/(R+r))

-- Three-dimensional Lebesgue volume, excluding boundary surfaces.
def Claim : Prop := ∀ r R : ℝ, 0 < r → 0 < R → r ≠ R → Spec r R (gold r R)

-- Each radial gap has a double zero at the claimed contact plane.
theorem tangency (r R z : ℝ) (hr : 0 < r) (hR : 0 < R) :
    coneSq r R z - (r^2-(z+r)^2) = (r+R)^2*(z+h r R)^2/(4*r*R) ∧
    coneSq r R z - (R^2-(z-R)^2) = (r+R)^2*(z-h r R)^2/(4*r*R) := by
  have hs : r+R ≠ 0 := by positivity
  unfold coneSq h
  constructor <;> field_simp <;> ring

theorem witness : 0 < (1 : ℝ) ∧ 0 < (2 : ℝ) ∧ (1 : ℝ) ≠ 2 ∧
    ((0,1) : ℝ × ℂ) ∈ ringRegion 1 2 := by
  norm_num [ringRegion, coneSq, h]

theorem unique (r R a b : ℝ) (ha : Spec r R a) (hb : Spec r R b) : a = b :=
  ha.2.symm.trans hb.2

theorem negative (r R : ℝ) (hr : 0 < r) (hR : 0 < R) : ¬ Spec r R (-gold r R) := by
  intro ht
  have hp : 0 < gold r R := by unfold gold; positivity
  have ha := ENNReal.toReal_nonneg (a := volume (ringRegion r R))
  rw [ht.2] at ha
  linarith

theorem annulus (a b : ℝ) (ha : 0 ≤ a) (hab : a < b) :
    volume {w : ℂ | ‖w‖^2 < b ∧ a < ‖w‖^2} = ENNReal.ofReal (Real.pi * (b-a)) := by
  have hb := ha.trans hab.le
  have hs : {w : ℂ | ‖w‖^2 < b ∧ a < ‖w‖^2} =
      Metric.ball (0 : ℂ) (Real.sqrt b) \ Metric.closedBall 0 (Real.sqrt a) := by
    ext w
    simp only [Set.mem_setOf_eq, Set.mem_diff, Metric.mem_ball, Metric.mem_closedBall,
      dist_zero_right, not_le]
    have h1 := Real.sqrt_lt_sqrt_iff (x := ‖w‖^2) (y := b) (sq_nonneg _)
    have h2 := Real.sqrt_lt_sqrt_iff (x := a) (y := ‖w‖^2) ha
    rw [Real.sqrt_sq (norm_nonneg w)] at h1 h2
    exact and_congr h1.symm h2.symm
  have hd (x : ℝ) (hx : 0 ≤ x) :
      ENNReal.ofReal (Real.sqrt x) ^ 2 * (NNReal.pi : ENNReal) =
        ENNReal.ofReal (Real.pi * x) := by
    rw [← ENNReal.ofReal_pow (Real.sqrt_nonneg _), Real.sq_sqrt hx,
        mul_comm Real.pi, ENNReal.ofReal_mul hx, ← NNReal.coe_real_pi,
        ENNReal.ofReal_coe_nnreal]
  rw [hs, measure_diff (Metric.closedBall_subset_ball ((Real.sqrt_lt_sqrt_iff ha).mpr hab))
        measurableSet_closedBall.nullMeasurableSet measure_closedBall_lt_top.ne,
      Complex.volume_ball, Complex.volume_closedBall, hd _ hb, hd _ ha, mul_sub,
      ENNReal.ofReal_sub _ (mul_nonneg Real.pi_pos.le ha)]

def density (r R z : ℝ) :=
  (Real.pi * (r+R)^2 / (4*r*R)) * (h r R - |z|)^2

theorem slice (r R z : ℝ) (hr : 0 < r) (hR : 0 < R) :
    volume (Prod.mk z ⁻¹' ringRegion r R) =
    (Set.Ioo (-h r R) (h r R)).indicator (fun t => ENNReal.ofReal (density r R t)) z := by
  by_cases hz : z ∈ Set.Ioo (-h r R) (h r R)
  · rw [Set.indicator_of_mem hz]
    let a := max (r^2-(z+r)^2) (R^2-(z-R)^2)
    have hs : 0 < r+R := by positivity
    have hb : 0 < h r R - |z| := sub_pos.mpr (abs_lt.mpr hz)
    have lower : h r R ≤ 2*r := by unfold h; apply (div_le_iff₀ hs).mpr; nlinarith
    have upper : h r R ≤ 2*R := by unfold h; apply (div_le_iff₀ hs).mpr; nlinarith
    have ha : 0 ≤ a := by
      rcases le_total z 0 with hneg | hpos
      · apply le_trans _ (le_max_left _ _)
        have hz' : 0 ≤ 2*r+z := by linarith [hz.1]
        nlinarith [mul_nonpos_of_nonpos_of_nonneg hneg hz']
      · apply le_trans _ (le_max_right _ _)
        have hz' : 0 ≤ 2*R-z := by linarith [hz.2]
        nlinarith [mul_nonneg hpos hz']
    have gap : coneSq r R z - a = (r+R)^2*(h r R - |z|)^2/(4*r*R) := by
      dsimp [a]
      rcases le_total z 0 with hneg | hpos
      · rw [max_eq_left (by nlinarith [mul_nonpos_of_nonneg_of_nonpos hs.le hneg]),
            abs_of_nonpos hneg, (tangency r R z hr hR).1]
        ring
      · rw [max_eq_right (by nlinarith [mul_nonneg hs.le hpos]),
            abs_of_nonneg hpos, (tangency r R z hr hR).2]
        ring
    have lt : a < coneSq r R z := sub_pos.mp (gap.symm ▸ (by positivity : 0 < (r+R)^2*(h r R - |z|)^2/(4*r*R)))
    have eq : Prod.mk z ⁻¹' ringRegion r R =
        {w : ℂ | ‖w‖^2 < coneSq r R z ∧ a < ‖w‖^2} := by
      ext w
      simp only [Set.mem_preimage, ringRegion, Set.mem_setOf_eq, hz.1, hz.2, true_and,
        a, max_lt_iff, sub_lt_iff_lt_add']
    rw [eq, annulus a _ ha lt, gap]
    unfold density
    congr 1
    ring
  · rw [Set.indicator_of_notMem hz]
    have empty : Prod.mk z ⁻¹' ringRegion r R = ∅ := by
      apply Set.eq_empty_iff_forall_notMem.mpr
      exact fun w hw => hz ⟨hw.1, hw.2.1⟩
    rw [empty, measure_empty]

theorem primitive (H : ℝ) (hH : 0 < H) :
    (∫ z in -H..H, (H-|z|)^2) = 2 * H^3/3 := by
  let f : ℝ → ℝ := fun z => (H-|z|)^2
  have hc : Continuous f := by unfold f; fun_prop
  have hr : (∫ z in (0:ℝ)..H, f z) = H^3/3 := by
    calc
      _ = ∫ z in (0:ℝ)..H, (H-z)^2 := by
        apply intervalIntegral.integral_congr
        intro z hz
        rw [Set.uIcc_of_le hH.le] at hz
        dsimp [f]
        rw [abs_of_nonneg hz.1]
      _ = ∫ z in H-H..H-0, z^2 := intervalIntegral.integral_comp_sub_left (fun z => z^2) H
      _ = _ := by rw [integral_pow]; norm_num
  have hl : (∫ z in -H..0, f z) = H^3/3 := by
    have he := intervalIntegral.integral_comp_neg (a := -H) (b := 0) f
    have even : (fun z => f (-z)) = f := by funext z; simp [f]
    rw [show (∫ z in -H..0, f z) = (∫ z in -H..0, f (-z)) from
      congrArg (fun g : ℝ → ℝ => ∫ z in -H..0, g z) even.symm, he, neg_zero, neg_neg, hr]
  change (∫ z in -H..H, f z) = _
  rw [← intervalIntegral.integral_add_adjacent_intervals (hc.intervalIntegrable (-H) 0)
        (hc.intervalIntegrable 0 H), hl, hr]
  ring

theorem solves : Claim := by
  intro r R hr hR _
  have meas : MeasurableSet (ringRegion r R) := by
    unfold ringRegion coneSq
    simp only [Set.setOf_and]
    repeat' first | apply MeasurableSet.inter | apply measurableSet_lt <;> fun_prop
  have H : 0 < h r R := by unfold h; positivity
  have hc : Continuous (density r R) := by unfold density; fun_prop
  have hInt : IntegrableOn (density r R) (Set.Ioo (-h r R) (h r R)) volume :=
    (hc.integrableOn_Icc).mono_set Set.Ioo_subset_Icc_self
  have hnn : 0 ≤ᵐ[volume.restrict (Set.Ioo (-h r R) (h r R))] density r R := by
    exact Filter.Eventually.of_forall (fun z => by change 0 ≤ density r R z; unfold density; positivity)
  have integral : (∫ z in Set.Ioo (-h r R) (h r R), density r R z) = gold r R := by
    rw [← integral_Ioc_eq_integral_Ioo, ← intervalIntegral.integral_of_le (by linarith : -h r R ≤ h r R)]
    unfold density
    rw [intervalIntegral.integral_const_mul, primitive _ H]
    unfold gold h
    have hp : 0 < r+R := by positivity
    rw [add_comm R r]
    field_simp
    ring
  have full : volume (ringRegion r R) = ENNReal.ofReal (gold r R) := by
    rw [Measure.volume_eq_prod, Measure.prod_apply meas]
    simp_rw [fun z => slice r R z hr hR]
    rw [lintegral_indicator measurableSet_Ioo, ← ofReal_integral_eq_lintegral_ofReal hInt hnn, integral]
  unfold Spec
  rw [full, ENNReal.toReal_ofReal (by unfold gold; positivity : 0 ≤ gold r R)]
  exact ⟨ENNReal.ofReal_ne_top, rfl⟩

end
end P07
