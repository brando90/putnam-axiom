import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℝ := 1 / 3

-- Coordinates: A=(0,0), C=(1,0), D=(c,s), B=(1,s/c),
-- E=(1,e), F=(e*c/s,e). The angle at A is arccos c.
def Configuration (c s e : ℝ) : Prop :=
  0 < c ∧ c < 1 ∧ 0 < s ∧ c ^ 2 + s ^ 2 = 1 ∧
  0 ≤ e ∧ e ≤ s / c ∧
  Real.arccos
    (((1 - c) ^ 2 + s * (s - e)) /
      (Real.sqrt ((1 - c) ^ 2 + s ^ 2) *
       Real.sqrt ((1 - c) ^ 2 + (e - s) ^ 2))) = Real.arccos c

-- The epsilon-delta limit along all admissible configurations.
theorem statement :
    ∀ ε : ℝ, 0 < ε → ∃ δ : ℝ, 0 < δ ∧
      ∀ c s e : ℝ, Configuration c s e →
        0 < Real.arccos c → Real.arccos c < δ →
        abs (abs (1 - e * c / s) - answer) < ε := by
  sorry

-- @@nonvac
theorem nonvacuity :
    ∃ c s e : ℝ, Configuration c s e ∧ 0 < Real.arccos c := by
  refine ⟨1 / 2, Real.sqrt 3 / 2, Real.sqrt 3 / 2, ?_, ?_⟩
  · have hp : 0 < Real.sqrt (3 : ℝ) :=
      Real.sqrt_pos.2 (by norm_num)
    have hs : (Real.sqrt (3 : ℝ) / 2) ^ 2 = 3 / 4 := by
      rw [div_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 3)]
      norm_num
    unfold Configuration
    norm_num [hs, Real.sqrt_div]
    constructor <;> nlinarith
  · exact Real.arccos_pos.mpr (by norm_num)

end PA
