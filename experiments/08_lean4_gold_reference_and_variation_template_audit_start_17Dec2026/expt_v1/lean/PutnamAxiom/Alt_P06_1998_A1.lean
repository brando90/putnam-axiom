import Mathlib.Tactic
import Mathlib.Data.Real.Sqrt

namespace PutnamAxiom.Alt_P06_1998_A1

/-- Second formalization in 3D coordinates: top corner (±s/2, ±s/2, s) lies on cone boundary sqrt(x^2+y^2)/R + z/H = 1. -/
def OnConeBoundary3D (R H x y z : ℝ) : Prop :=
  Real.sqrt (x ^ 2 + y ^ 2) / R + z / H = 1

theorem alt_accepts_gold (R H : ℝ) (hR : R > 0) (hH : H > 0) :
    let s := 2 * R * H / (2 * R + Real.sqrt 2 * H)
    OnConeBoundary3D R H (s / 2) (s / 2) s := by
  dsimp only
  unfold OnConeBoundary3D
  have hs2 : Real.sqrt 2 > 0 := Real.sqrt_pos.mpr (by norm_num)
  have hs_pos : 2 * R * H / (2 * R + Real.sqrt 2 * H) > 0 := by positivity
  set s := 2 * R * H / (2 * R + Real.sqrt 2 * H)
  have hrad : Real.sqrt ((s / 2) ^ 2 + (s / 2) ^ 2) = s * Real.sqrt 2 / 2 := by
    have h1 : (s / 2) ^ 2 + (s / 2) ^ 2 = (s / 2) ^ 2 * 2 := by ring
    rw [h1, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by linarith)]
    ring
  rw [hrad]
  simp only [s]
  field_simp
  ring

theorem alt_witness : OnConeBoundary3D 1 3 (((9 * Real.sqrt 2 - 6) / 7) / 2) (((9 * Real.sqrt 2 - 6) / 7) / 2) ((9 * Real.sqrt 2 - 6) / 7) := by
  have heq : 2 * (1 : ℝ) * 3 / (2 * 1 + Real.sqrt 2 * 3) = (9 * Real.sqrt 2 - 6) / 7 := by
    have hs2 : Real.sqrt 2 > 0 := Real.sqrt_pos.mpr (by norm_num)
    rw [div_eq_div_iff (ne_of_gt (by positivity)) (by norm_num)]
    have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
    nlinarith
  rw [← heq]
  exact alt_accepts_gold 1 3 (by norm_num) (by norm_num)

theorem alt_rejects_wrong :
    let sw := (784 * Real.sqrt 2 - 15904) / (-160528)
    ¬ OnConeBoundary3D 284 28 (sw / 2) (sw / 2) sw := by
  dsimp only
  unfold OnConeBoundary3D
  intro h
  set sw := (784 * Real.sqrt 2 - 15904) / (-160528)
  have hs_lt : Real.sqrt 2 < 2 := by rw [Real.sqrt_lt' (by norm_num)]; norm_num
  have hs_gt : Real.sqrt 2 > 1 := by rw [gt_iff_lt, Real.lt_sqrt (by norm_num)]; norm_num
  have hsw_pos : sw > 0 := by simp only [sw]; linarith
  have hrad : Real.sqrt ((sw / 2) ^ 2 + (sw / 2) ^ 2) = sw * Real.sqrt 2 / 2 := by
    have h1 : (sw / 2) ^ 2 + (sw / 2) ^ 2 = (sw / 2) ^ 2 * 2 := by ring
    rw [h1, Real.sqrt_mul (sq_nonneg _), Real.sqrt_sq (by linarith)]
    ring
  rw [hrad] at h
  simp only [sw] at h
  have hsq : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
  nlinarith

end PutnamAxiom.Alt_P06_1998_A1
