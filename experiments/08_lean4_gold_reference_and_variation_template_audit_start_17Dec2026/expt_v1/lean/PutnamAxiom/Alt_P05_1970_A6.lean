import Mathlib.Tactic
import Mathlib.MeasureTheory.Integral.IntervalIntegral.FundThmCalculus

namespace PutnamAxiom.Alt_P05_1970_A6

/-- Second formalization using Mathlib's actual `intervalIntegral` over [0, L1] for L=(1, 2, 3)! -/
theorem alt_accepts_gold :
    (∫ t in (0 : ℝ)..1, (1 - t) * (2 - t) * (3 - t) / (1 * 2 * 3)) = (3 : ℝ) / 8 := by
  have hexp : ∀ t : ℝ, (1 - t) * (2 - t) * (3 - t) / (1 * 2 * 3) =
      (1 : ℝ) - (11 / 6 : ℝ) * t + t ^ 2 - (1 / 6 : ℝ) * t ^ 3 := by
    intro t; ring
  simp_rw [hexp]
  have hd : ∀ t ∈ Set.uIcc (0 : ℝ) 1,
      HasDerivAt (fun x : ℝ => x - (11 / 12) * x ^ 2 + (1 / 3) * x ^ 3 - (1 / 24) * x ^ 4)
        ((1 : ℝ) - (11 / 6 : ℝ) * t + t ^ 2 - (1 / 6 : ℝ) * t ^ 3) t := by
    intro t _
    convert (((hasDerivAt_id t).sub (((hasDerivAt_pow 2 t).const_mul (11 / 12 : ℝ)))).add
      ((hasDerivAt_pow 3 t).const_mul (1 / 3 : ℝ))).sub ((hasDerivAt_pow 4 t).const_mul (1 / 24 : ℝ)) using 1
    ring
  rw [intervalIntegral.integral_eq_sub_of_hasDerivAt hd]
  · norm_num
  · apply Continuous.intervalIntegrable
    continuity

theorem alt_witness : (3 : ℝ) / 8 > 0 ∧ (3 : ℝ) / 8 < 1 := by norm_num

theorem alt_rejects_wrong :
    (∫ t in (0 : ℝ)..1, (1 - t) * (2 - t) * (3 - t) / (1 * 2 * 3)) ≠ (9 : ℝ) / 4 := by
  rw [alt_accepts_gold]
  norm_num

end PutnamAxiom.Alt_P05_1970_A6
