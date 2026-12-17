import Mathlib.Analysis.SpecialFunctions.Integrals.Basic
import Mathlib.Tactic
import Mathlib.MeasureTheory.Measure.Lebesgue.VolumeOfBalls

namespace P03
open MeasureTheory
noncomputable section

-- Fixed circle center 0, radius 3r. Start at the contact point on the real axis.
-- In one radian the moving center travels 2r, so rolling without slipping
-- rotates the marked radius through -2 radians. Other initial phases rotate the trace.
def mark (r t : ℝ) : ℂ :=
  ((2*r : ℝ) : ℂ) * Complex.exp ((t : ℂ)*Complex.I) +
  (r : ℂ) * Complex.exp (((-2*t : ℝ) : ℂ)*Complex.I)

-- Enclosed area means the two-dimensional Lebesgue measure of the bounded
-- components of the complement of the actual trace, excluding its boundary.
def inside (r : ℝ) : Set ℂ :=
  {z | z ∉ Set.range (mark r) ∧
    Bornology.IsBounded (connectedComponentIn (Set.range (mark r))ᶜ z)}

def Spec (r a : ℝ) : Prop :=
  volume (inside r) ≠ ⊤ ∧ (volume (inside r)).toReal = a

def gold (r : ℝ) : ℝ := 2 * Real.pi * r^2

-- Open. The signed line integral still needs a bridge to the enclosed measure.
def Claim : Prop := ∀ r : ℝ, 0 < r → Spec r (gold r)

theorem witness : 0 < (1 : ℝ) ∧ mark 1 0 = 3 := by
  norm_num [mark]

theorem unique (r a b : ℝ) (ha : Spec r a) (hb : Spec r b) : a = b :=
  ha.2.symm.trans hb.2

theorem disk (r : ℝ) (hr : 0 < r) : inside r ⊆ Metric.closedBall 0 (3*r) := by
  have hmark (t : ℝ) : ‖mark r t‖ ≤ 3*r := by
    unfold mark
    refine le_trans (norm_add_le _ _) ?_
    rw [norm_mul, norm_mul, Complex.norm_exp_ofReal_mul_I, Complex.norm_exp_ofReal_mul_I,
        Complex.norm_real, Complex.norm_real, Real.norm_of_nonneg (by positivity : 0 ≤ 2*r),
        Real.norm_of_nonneg hr.le]
    linarith
  intro z hz
  rw [Metric.mem_closedBall, dist_zero_right]
  by_contra! h
  have hpos : 0 < ‖z‖ := by linarith
  let ray : Set ℂ := (fun t : ℝ => t • z) '' Set.Ici 1
  have conn : IsPreconnected ray :=
    isPreconnected_Ici.image _ (by fun_prop)
  have contains : z ∈ ray := ⟨(1 : ℝ), by simp, one_smul ℝ z⟩
  have sub : ray ⊆ (Set.range (mark r))ᶜ := by
    rintro _ ⟨t, ht, rfl⟩ ⟨u, hu⟩
    change 1 ≤ t at ht
    have bound := hmark u
    rw [hu, norm_smul, Real.norm_of_nonneg (by linarith : 0 ≤ t)] at bound
    nlinarith
  obtain ⟨C, hC⟩ := hz.2.exists_norm_le
  obtain ⟨t, ht⟩ := exists_gt (max 1 (C / ‖z‖))
  have h1 : 1 < t := lt_of_le_of_lt (le_max_left _ _) ht
  have h2 : C < t * ‖z‖ := (div_lt_iff₀ hpos).mp (lt_of_le_of_lt (le_max_right _ _) ht)
  have bound := hC (t • z) (conn.subset_connectedComponentIn contains sub ⟨t, h1.le, rfl⟩)
  rw [norm_smul, Real.norm_of_nonneg (by linarith : 0 ≤ t)] at bound
  exact h2.not_ge bound

-- The positive perturbation exceeds the entire fixed disk.
theorem negative (r : ℝ) (hr : 0 < r) : ¬ Spec r (10 * Real.pi * r^2) := by
  intro h
  have hle := measure_mono (μ := volume) (disk r hr)
  have htop : volume (Metric.closedBall (0 : ℂ) (3*r)) ≠ ⊤ :=
    measure_closedBall_lt_top.ne
  have bound := ENNReal.toReal_mono htop hle
  rw [h.2, Complex.volume_closedBall, ENNReal.toReal_mul, ENNReal.toReal_pow,
      ENNReal.toReal_ofReal (by positivity : 0 ≤ 3*r), ENNReal.coe_toReal, NNReal.coe_real_pi] at bound
  linarith [show 0 < Real.pi * r^2 by positivity]

-- A fixed material phase θ on the moving circumference, with θ=0
-- designating the marked point. The center has orbital radius 2r.
def x (r θ t : ℝ) := 2*r * Real.cos t + r * Real.cos (θ-2*t)
def y (r θ t : ℝ) := 2*r * Real.sin t + r * Real.sin (θ-2*t)

theorem mark_re (r : ℝ) : (fun t => (mark r t).re) = x r 0 := by
  funext t
  simp only [mark, Complex.add_re, Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, sub_zero, Complex.exp_ofReal_mul_I_re, x, zero_sub, neg_mul]

theorem mark_im (r : ℝ) : (fun t => (mark r t).im) = y r 0 := by
  funext t
  simp only [mark, Complex.add_im, Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im,
    zero_mul, add_zero, Complex.exp_ofReal_mul_I_im, y, zero_sub, neg_mul]

theorem dx (r θ t : ℝ) :
    HasDerivAt (x r θ) (-2*r*Real.sin t + 2*r*Real.sin (θ-2*t)) t := by
  have h := ((hasDerivAt_id' t).const_mul 2).const_sub θ
  convert ((Real.hasDerivAt_cos t).const_mul (2*r)).add (h.cos.const_mul r) using 1 <;> ring

theorem dy (r θ t : ℝ) :
    HasDerivAt (y r θ) (2*r*Real.cos t - 2*r*Real.cos (θ-2*t)) t := by
  have h := ((hasDerivAt_id' t).const_mul 2).const_sub θ
  convert ((Real.hasDerivAt_sin t).const_mul (2*r)).add (h.sin.const_mul r) using 1 <;> ring

-- The point in contact at time t has fixed material phase 3t.
-- Its instantaneous velocity is zero when that phase is held fixed.
theorem no_slip (r t : ℝ) :
    x r (3*t) t = 3*r*Real.cos t ∧ y r (3*t) t = 3*r*Real.sin t ∧
    HasDerivAt (x r (3*t)) 0 t ∧ HasDerivAt (y r (3*t)) 0 t := by
  have eq : 3*t-2*t = t := by ring
  refine ⟨?_,?_,?_,?_⟩
  · unfold x; rw [eq]; ring
  · unfold y; rw [eq]; ring
  · convert dx r (3*t) t using 1; rw [eq]; ring
  · convert dy r (3*t) t using 1; rw [eq]; ring

def density (r t : ℝ) : ℝ :=
  ((mark r t).re * deriv (fun u => (mark r u).im) t -
   (mark r t).im * deriv (fun u => (mark r u).re) t) / 2

theorem density_eq (r t : ℝ) : density r t = r^2 * (1 - Real.cos (3*t)) := by
  unfold density
  rw [mark_re, mark_im, (dx r 0 t).deriv, (dy r 0 t).deriv]
  rw [show (mark r t).re = x r 0 t from congrFun (mark_re r) t,
      show (mark r t).im = y r 0 t from congrFun (mark_im r) t]
  unfold x y
  rw [show 3*t = t+2*t by ring, Real.cos_add]
  simp only [zero_sub, Real.sin_neg, Real.cos_neg]
  linear_combination 2*r^2 * Real.sin_sq_add_cos_sq t - r^2 * Real.sin_sq_add_cos_sq (2*t)

theorem nonnegative (r t : ℝ) : 0 ≤ density r t := by
  rw [density_eq]
  exact mul_nonneg (sq_nonneg _) (sub_nonneg.mpr (Real.cos_le_one _))

def signedArea (r : ℝ) := ∫ t in (0:ℝ)..(2*Real.pi), density r t

theorem signed_integral (r : ℝ) : signedArea r = gold r := by
  let primitive := fun t : ℝ => r^2 * (t - Real.sin (3*t)/3)
  have hd (t : ℝ) : HasDerivAt primitive (density r t) t := by
    rw [density_eq]
    have h := (hasDerivAt_id' t).const_mul 3
    convert ((hasDerivAt_id' t).sub (h.sin.div_const 3)).const_mul (r^2) using 1 <;> ring
  have hc : Continuous (density r) := by
    rw [show density r = (fun t => r^2 * (1-Real.cos (3*t))) from funext (density_eq r)]
    fun_prop
  unfold signedArea
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt (fun t _ => hd t) (hc.intervalIntegrable _ _)]
  have hs : Real.sin (3*(2*Real.pi)) = 0 := by
    rw [show 3*(2*Real.pi) = ((6:ℕ):ℝ)*Real.pi by norm_num; ring]
    exact Real.sin_nat_mul_pi 6
  dsimp only [primitive, gold]
  rw [hs, mul_zero, Real.sin_zero]
  ring

end
end P03
