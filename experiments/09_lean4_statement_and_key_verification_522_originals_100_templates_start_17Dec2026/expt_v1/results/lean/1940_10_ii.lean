import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ → ℝ → ℝ → ℝ → ℝ :=
  fun R r E K => 8 * (R ^ 2 * E - (R ^ 2 - r ^ 2) * K)

theorem statement
    (R r m S K E : ℝ)
    (hr : 0 < r)
    (hR : 0 < R)
    (hrR : r ≤ R)
    (hm : m = r / R)
    (hS : S = 8 * r ^ 2 * (∫ v in (0 : ℝ)..(1 : ℝ),
      (1 - v ^ 2) / Real.sqrt ((1 - v ^ 2) * (1 - m ^ 2 * v ^ 2))))
    (hK : K = (∫ v in (0 : ℝ)..(1 : ℝ),
      1 / Real.sqrt ((1 - v ^ 2) * (1 - m ^ 2 * v ^ 2))))
    (hE : E = (∫ v in (0 : ℝ)..(1 : ℝ),
      Real.sqrt ((1 - m ^ 2 * v ^ 2) / (1 - v ^ 2)))) :
    S = answer R r E K := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ R r m S K E : ℝ,
      0 < r ∧
      0 < R ∧
      r ≤ R ∧
      m = r / R ∧
      S = 8 * r ^ 2 * (∫ v in (0 : ℝ)..(1 : ℝ),
        (1 - v ^ 2) / Real.sqrt ((1 - v ^ 2) * (1 - m ^ 2 * v ^ 2))) ∧
      K = (∫ v in (0 : ℝ)..(1 : ℝ),
        1 / Real.sqrt ((1 - v ^ 2) * (1 - m ^ 2 * v ^ 2))) ∧
      E = (∫ v in (0 : ℝ)..(1 : ℝ),
        Real.sqrt ((1 - m ^ 2 * v ^ 2) / (1 - v ^ 2))) := by
  exact ⟨(2 : ℝ), (1 : ℝ), (1 / 2 : ℝ),
    8 * (1 : ℝ) ^ 2 * (∫ v in (0 : ℝ)..(1 : ℝ),
      (1 - v ^ 2) / Real.sqrt ((1 - v ^ 2) * (1 - (1 / 2 : ℝ) ^ 2 * v ^ 2))),
    (∫ v in (0 : ℝ)..(1 : ℝ),
      1 / Real.sqrt ((1 - v ^ 2) * (1 - (1 / 2 : ℝ) ^ 2 * v ^ 2))),
    (∫ v in (0 : ℝ)..(1 : ℝ),
      Real.sqrt ((1 - (1 / 2 : ℝ) ^ 2 * v ^ 2) / (1 - v ^ 2))),
    by norm_num, by norm_num, by norm_num, by norm_num, rfl, rfl, rfl⟩

end PA
