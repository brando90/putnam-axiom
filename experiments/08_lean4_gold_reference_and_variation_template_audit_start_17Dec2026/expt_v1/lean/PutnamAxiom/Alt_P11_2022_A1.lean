import Mathlib.Tactic
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic

namespace PutnamAxiom.Alt_P11_2022_A1

/-- Second formalization via trigonometric substitution a = sin θ (θ ∈ (-π/2, π/2) \ {0}):
    then r_+ = (1 + cos θ)/sin θ = cot(θ/2), r_- = (1 - cos θ)/sin θ = tan(θ/2),
    (1 + r_+^2)*(1 + r_-^2) = 4 / sin^2 θ = 4 / a^2, and sin θ * (r_+ + r_-) = 2! -/
theorem alt_accepts_gold (θ : ℝ) (hsin : Real.sin θ ≠ 0) :
    let a := Real.sin θ
    let rp := (1 + Real.cos θ) / Real.sin θ
    let rm := (1 - Real.cos θ) / Real.sin θ
    (Real.log (1 + rp ^ 2) - a * rp) + (Real.log (1 + rm ^ 2) - a * rm) =
      Real.log (4 / a ^ 2) - 2 := by
  dsimp only
  have hpos1 : 0 < 1 + ((1 + Real.cos θ) / Real.sin θ) ^ 2 := by positivity
  have hpos2 : 0 < 1 + ((1 - Real.cos θ) / Real.sin θ) ^ 2 := by positivity
  have hsc : Real.sin θ ^ 2 + Real.cos θ ^ 2 = 1 := Real.sin_sq_add_cos_sq θ
  have hprod : (1 + ((1 + Real.cos θ) / Real.sin θ) ^ 2) *
      (1 + ((1 - Real.cos θ) / Real.sin θ) ^ 2) = 4 / Real.sin θ ^ 2 := by
    field_simp
    have hpoly : (Real.sin θ ^ 2 + (1 + Real.cos θ) ^ 2) * (Real.sin θ ^ 2 + (1 - Real.cos θ) ^ 2) =
        (Real.sin θ ^ 2 + Real.cos θ ^ 2 + 1) ^ 2 - 4 * Real.cos θ ^ 2 := by ring
    rw [hpoly, hsc]
    have h1 : ((1 : ℝ) + 1) ^ 2 - 4 * Real.cos θ ^ 2 = 4 * (1 - Real.cos θ ^ 2) := by ring
    have h2 : 1 - Real.cos θ ^ 2 = Real.sin θ ^ 2 := by linarith [hsc]
    rw [h1, h2]
    ring
  have hsum : Real.sin θ * ((1 + Real.cos θ) / Real.sin θ) +
      Real.sin θ * ((1 - Real.cos θ) / Real.sin θ) = 2 := by
    field_simp
    ring
  have hlog := (Real.log_mul (ne_of_gt hpos1) (ne_of_gt hpos2)).symm
  linarith [hlog, congrArg Real.log hprod]

theorem alt_witness : Real.sin (Real.pi / 6) = 1 / 2 := Real.sin_pi_div_six

theorem alt_rejects_wrong :
    Real.log (4 / (1 / 2 : ℝ) ^ 2) - 2 ≠ 2 * Real.log (2 - 2 / (1 / 2 : ℝ)) - 2 := by
  intro h
  have h1 : (2 : ℝ) - 2 / (1 / 2) = -2 := by norm_num
  have h2 : (4 : ℝ) / (1 / 2) ^ 2 = 2 ^ 4 := by norm_num
  rw [h1, Real.log_neg_eq_log, h2, Real.log_pow] at h
  push_cast at h
  have hlog2 : Real.log 2 > 0 := Real.log_pos (by norm_num)
  linarith

end PutnamAxiom.Alt_P11_2022_A1
