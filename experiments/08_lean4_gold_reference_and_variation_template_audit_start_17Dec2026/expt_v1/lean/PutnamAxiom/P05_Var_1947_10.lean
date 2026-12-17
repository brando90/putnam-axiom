import Mathlib.Tactic
import Mathlib.Data.Complex.Basic

namespace PutnamAxiom.P05_Var_1947_10

def UnitCircleSpec (r : ℝ) (a b : ℂ) : Prop :=
  r > 0 ∧ ∀ z : ℂ, Complex.normSq z = 1 → Complex.normSq ((r : ℂ) * z ^ 2 + a * z + b) = r ^ 2

def BuggyGeneratorSpec (r : ℝ) (a b : ℂ) : Prop :=
  r ≥ 2 ∧ ∀ z : ℂ, Complex.normSq z = r ^ 2 → Complex.normSq ((r : ℂ) * z ^ 2 + a * z + b) = r ^ 2

theorem witness : ∃ a b : ℂ, UnitCircleSpec 1 a b ∧ a + b = 0 := by
  refine ⟨0, 0, ⟨by norm_num, ?_⟩, by ring⟩
  intro z hz
  simp [hz]

lemma normSq_four_pts_unit (r ax ay bx by_ : ℝ) :
    ((r + ax + bx) ^ 2 + (ay + by_) ^ 2) +
    ((r - ax + bx) ^ 2 + (-ay + by_) ^ 2) +
    ((-r - ay + bx) ^ 2 + (ax + by_) ^ 2) +
    ((-r + ay + bx) ^ 2 + (-ax + by_) ^ 2) =
    4 * r ^ 2 + 4 * (ax ^ 2 + ay ^ 2) + 4 * (bx ^ 2 + by_ ^ 2) := by ring

lemma normSq_four_pts_rad (r ax ay bx by_ : ℝ) :
    ((r ^ 3 + r * ax + bx) ^ 2 + (r * ay + by_) ^ 2) +
    ((r ^ 3 - r * ax + bx) ^ 2 + (-r * ay + by_) ^ 2) +
    ((-r ^ 3 - r * ay + bx) ^ 2 + (r * ax + by_) ^ 2) +
    ((-r ^ 3 + r * ay + bx) ^ 2 + (-r * ax + by_) ^ 2) =
    4 * r ^ 6 + 4 * ((r * ax) ^ 2 + (r * ay) ^ 2) + 4 * (bx ^ 2 + by_ ^ 2) := by ring

theorem gold_solves (r : ℝ) (a b : ℂ) (h : UnitCircleSpec r a b) : a + b = 0 := by
  rcases h with ⟨_, hcircle⟩
  have h1 : (r + a.re + b.re) ^ 2 + (a.im + b.im) ^ 2 = r ^ 2 := by
    have := hcircle 1 (by simp); simp [pow_two, Complex.normSq_apply] at this; linarith
  have hm1 : (r - a.re + b.re) ^ 2 + (-a.im + b.im) ^ 2 = r ^ 2 := by
    have := hcircle (-1) (by simp); simp [pow_two, Complex.normSq_apply] at this; linarith
  have hi : (-r - a.im + b.re) ^ 2 + (a.re + b.im) ^ 2 = r ^ 2 := by
    have := hcircle Complex.I (by simp); simp [pow_two, Complex.normSq_apply] at this; linarith
  have hmi : (-r + a.im + b.re) ^ 2 + (-a.re + b.im) ^ 2 = r ^ 2 := by
    have := hcircle (-Complex.I) (by simp); simp [pow_two, Complex.normSq_apply] at this; linarith
  have hid := normSq_four_pts_unit r a.re a.im b.re b.im
  have hzero : 4 * (a.re ^ 2 + a.im ^ 2) + 4 * (b.re ^ 2 + b.im ^ 2) = 0 := by linarith
  have ha_re : a.re = 0 := by nlinarith [sq_nonneg a.re, sq_nonneg a.im, sq_nonneg b.re, sq_nonneg b.im]
  have ha_im : a.im = 0 := by nlinarith [sq_nonneg a.re, sq_nonneg a.im, sq_nonneg b.re, sq_nonneg b.im]
  have hb_re : b.re = 0 := by nlinarith [sq_nonneg a.re, sq_nonneg a.im, sq_nonneg b.re, sq_nonneg b.im]
  have hb_im : b.im = 0 := by nlinarith [sq_nonneg a.re, sq_nonneg a.im, sq_nonneg b.re, sq_nonneg b.im]
  apply Complex.ext <;> simp [ha_re, ha_im, hb_re, hb_im]

theorem vacuous_generator_r_ge_2 (r : ℝ) (hr : r ≥ 2) : ¬ ∃ a b : ℂ, BuggyGeneratorSpec r a b := by
  rintro ⟨a, b, _, hcircle⟩
  have h1 : (r ^ 3 + r * a.re + b.re) ^ 2 + (r * a.im + b.im) ^ 2 = r ^ 2 := by
    have := hcircle (r : ℂ) (by simp [Complex.normSq_ofReal]; ring)
    simp [pow_two, Complex.normSq_apply] at this; nlinarith
  have hm1 : (r ^ 3 - r * a.re + b.re) ^ 2 + (-r * a.im + b.im) ^ 2 = r ^ 2 := by
    have := hcircle (-(r : ℂ)) (by simp [Complex.normSq_ofReal]; ring)
    simp [pow_two, Complex.normSq_apply] at this; nlinarith
  have hi : (-r ^ 3 - r * a.im + b.re) ^ 2 + (r * a.re + b.im) ^ 2 = r ^ 2 := by
    have := hcircle ((r : ℂ) * Complex.I) (by simp [Complex.normSq_mul, Complex.normSq_ofReal]; ring)
    simp [pow_two, Complex.normSq_apply] at this; nlinarith
  have hmi : (-r ^ 3 + r * a.im + b.re) ^ 2 + (-r * a.re + b.im) ^ 2 = r ^ 2 := by
    have := hcircle (-((r : ℂ) * Complex.I)) (by simp [Complex.normSq_mul, Complex.normSq_ofReal]; ring)
    simp [pow_two, Complex.normSq_apply] at this; nlinarith
  have hid := normSq_four_pts_rad r a.re a.im b.re b.im
  have hr2 : r ^ 2 ≥ 4 := by nlinarith
  have hr4 : r ^ 4 ≥ 16 := by
    have : r ^ 4 = (r ^ 2) ^ 2 := by ring
    nlinarith
  have hr6 : r ^ 6 > r ^ 2 := by
    have : r ^ 6 = r ^ 4 * r ^ 2 := by ring
    nlinarith
  have hnn1 : 0 ≤ (r * a.re) ^ 2 + (r * a.im) ^ 2 := by positivity
  have hnn2 : 0 ≤ b.re ^ 2 + b.im ^ 2 := by positivity
  linarith

theorem neg_control : ¬ (∃ a b : ℂ, UnitCircleSpec 1 a b ∧ a + b = 1) := by
  rintro ⟨a, b, hspec, hsum⟩
  rw [gold_solves 1 a b hspec] at hsum
  exact zero_ne_one hsum

end PutnamAxiom.P05_Var_1947_10
