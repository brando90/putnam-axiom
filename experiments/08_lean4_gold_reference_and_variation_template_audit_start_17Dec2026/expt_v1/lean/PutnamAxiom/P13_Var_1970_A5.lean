import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace PutnamAxiom.P13_Var_1970_A5

def template_ans (_s1 s2 _s3 : ℝ) : ℝ := s2

def OnEllipsoid (s1 s2 s3 x y z : ℝ) : Prop :=
  x ^ 2 / s1 ^ 2 + y ^ 2 / s2 ^ 2 + z ^ 2 / s3 ^ 2 = 1

theorem witness : ∃ s1 s2 s3 : ℝ, s1 > s2 ∧ s2 > s3 ∧ s3 > 0 ∧ template_ans s1 s2 s3 = 3 := by
  refine ⟨5, 3, 2, by norm_num, by norm_num, by norm_num, rfl⟩

/-- Explicit circle γ(θ) of radius s2 lying entirely on the ellipsoid x^2/s1^2 + y^2/s2^2 + z^2/s3^2 = 1. -/
theorem circle_of_radius_s2_exists (s1 s2 s3 : ℝ) (h12 : s1 > s2) (h23 : s2 > s3) (h3 : s3 > 0) (θ : ℝ) :
    let ux := s1 * Real.sqrt ((s2 ^ 2 - s3 ^ 2) / (s1 ^ 2 - s3 ^ 2))
    let uz := s3 * Real.sqrt ((s1 ^ 2 - s2 ^ 2) / (s1 ^ 2 - s3 ^ 2))
    let x := ux * Real.cos θ
    let y := s2 * Real.sin θ
    let z := uz * Real.cos θ
    x ^ 2 + y ^ 2 + z ^ 2 = (template_ans s1 s2 s3) ^ 2 ∧ OnEllipsoid s1 s2 s3 x y z := by
  have hs2 : s2 > 0 := by linarith
  have hs1 : s1 > 0 := by linarith
  have hden : s1 ^ 2 - s3 ^ 2 > 0 := by nlinarith
  have hn1 : 0 ≤ (s2 ^ 2 - s3 ^ 2) / (s1 ^ 2 - s3 ^ 2) := div_nonneg (by nlinarith) (le_of_lt hden)
  have hn2 : 0 ≤ (s1 ^ 2 - s2 ^ 2) / (s1 ^ 2 - s3 ^ 2) := div_nonneg (by nlinarith) (le_of_lt hden)
  dsimp only
  unfold OnEllipsoid template_ans
  have hsq1 : (s1 * Real.sqrt ((s2 ^ 2 - s3 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ) ^ 2 =
      s1 ^ 2 * ((s2 ^ 2 - s3 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ ^ 2 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt hn1]
  have hsq2 : (s3 * Real.sqrt ((s1 ^ 2 - s2 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ) ^ 2 =
      s3 ^ 2 * ((s1 ^ 2 - s2 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ ^ 2 := by
    rw [mul_pow, mul_pow, Real.sq_sqrt hn2]
  have hsc : Real.sin θ ^ 2 + Real.cos θ ^ 2 = 1 := Real.sin_sq_add_cos_sq θ
  constructor
  · rw [hsq1, hsq2]
    field_simp [ne_of_gt hden]
    have hpoly : s1 ^ 2 * (s2 ^ 2 - s3 ^ 2) * Real.cos θ ^ 2 + (s2 * Real.sin θ) ^ 2 * (s1 ^ 2 - s3 ^ 2) +
        s3 ^ 2 * (s1 ^ 2 - s2 ^ 2) * Real.cos θ ^ 2 =
        s2 ^ 2 * (s1 ^ 2 - s3 ^ 2) * (Real.sin θ ^ 2 + Real.cos θ ^ 2) := by ring
    rw [hpoly, hsc]; ring
  · rw [hsq1, hsq2]
    have hxz : s1 ^ 2 * ((s2 ^ 2 - s3 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ ^ 2 / s1 ^ 2 +
        s3 ^ 2 * ((s1 ^ 2 - s2 ^ 2) / (s1 ^ 2 - s3 ^ 2)) * Real.cos θ ^ 2 / s3 ^ 2 = Real.cos θ ^ 2 := by
      field_simp [ne_of_gt hs1, ne_of_gt h3, ne_of_gt hden]
      ring
    have hy_term : (s2 * Real.sin θ) ^ 2 / s2 ^ 2 = Real.sin θ ^ 2 := by
      field_simp [ne_of_gt hs2]; ring
    linarith [hxz, hy_term, hsc]

theorem yz_plane_obstruction (s1 s2 s3 y z : ℝ) (_h12 : s1 > s2) (h23 : s2 > s3) (h3 : s3 > 0)
    (h_on : OnEllipsoid s1 s2 s3 0 y z) :
    y ^ 2 + z ^ 2 ≤ (template_ans s1 s2 s3) ^ 2 := by
  unfold OnEllipsoid template_ans at *
  have hs2 : s2 > 0 := by linarith
  have hs22 : s2 ^ 2 > s3 ^ 2 := by nlinarith
  have hx0 : (0 : ℝ) ^ 2 / s1 ^ 2 = 0 := by norm_num
  rw [hx0, zero_add] at h_on
  have hz_le : z ^ 2 / s2 ^ 2 ≤ z ^ 2 / s3 ^ 2 :=
    div_le_div_of_nonneg_left (sq_nonneg z) (by positivity) (le_of_lt hs22)
  have hsum : (y ^ 2 + z ^ 2) / s2 ^ 2 ≤ 1 := by
    rw [add_div]
    linarith
  exact (div_le_one (by positivity)).mp hsum

/-- Negative control: smallest semi-axis s3 (main's variable-switched key) is strictly smaller than the true max radius s2. -/
theorem neg_control (s1 s2 s3 : ℝ) (_h12 : s1 > s2) (h23 : s2 > s3) :
    template_ans s1 s2 s3 ≠ s3 := by
  unfold template_ans
  linarith

end PutnamAxiom.P13_Var_1970_A5
