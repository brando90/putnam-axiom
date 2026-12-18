import Mathlib

open MeasureTheory

namespace PA

-- @@core
abbrev Dom (a : ℤ) : Prop :=
  100 ≤ a ∧ a ≤ 3000

noncomputable abbrev answer (a : ℤ) : ℝ :=
  Real.sqrt Real.pi / Real.sqrt (a : ℝ) * Real.exp (-2 * (a : ℝ))

theorem statement (a : ℤ) (h : Dom a) :
    (∫ t in Set.Ioi (0 : ℝ), t ^ (-1 / 2 : ℝ) * Real.exp (-(a : ℝ) * (t + t⁻¹))) = answer a := by
  sorry

-- @@inst_R1
example := statement 992 (by norm_num [Dom])

-- @@key_R1
example : answer 992 = Real.sqrt Real.pi / Real.sqrt 992 * Real.exp (-1984) := by
  norm_num [answer]

-- @@inst_R2
example := statement 2004 (by norm_num [Dom])

-- @@key_R2
example : answer 2004 = Real.sqrt Real.pi / Real.sqrt 2004 * Real.exp (-4008) := by
  norm_num [answer]

-- @@inst_R3
example := statement 2965 (by norm_num [Dom])

-- @@key_R3
example : answer 2965 = Real.sqrt Real.pi / Real.sqrt 2965 * Real.exp (-5930) := by
  norm_num [answer]

-- @@inst_R4
example := statement 1149 (by norm_num [Dom])

-- @@key_R4
example : answer 1149 = Real.sqrt Real.pi / Real.sqrt 1149 * Real.exp (-2298) := by
  norm_num [answer]

-- @@inst_R5
example := statement 1610 (by norm_num [Dom])

-- @@key_R5
example : answer 1610 = Real.sqrt Real.pi / Real.sqrt 1610 * Real.exp (-3220) := by
  norm_num [answer]

-- @@inst_D1
example := statement 1067 (by norm_num [Dom])

-- @@key_D1
example : answer 1067 = Real.sqrt Real.pi / Real.sqrt 1067 * Real.exp (-2134) := by
  norm_num [answer]

-- @@inst_D2
example := statement 994 (by norm_num [Dom])

-- @@key_D2
example : answer 994 = Real.sqrt Real.pi / Real.sqrt 994 * Real.exp (-1988) := by
  norm_num [answer]

-- @@inst_D3
example := statement 2408 (by norm_num [Dom])

-- @@key_D3
example : answer 2408 = Real.sqrt Real.pi / Real.sqrt 2408 * Real.exp (-4816) := by
  norm_num [answer]

-- @@inst_D4
example := statement 2996 (by norm_num [Dom])

-- @@key_D4
example : answer 2996 = Real.sqrt Real.pi / Real.sqrt 2996 * Real.exp (-5992) := by
  norm_num [answer]

-- @@inst_D5
example := statement 342 (by norm_num [Dom])

-- @@key_D5
example : answer 342 = Real.sqrt Real.pi / Real.sqrt 342 * Real.exp (-684) := by
  norm_num [answer]

-- @@inst_D6
example := statement 2053 (by norm_num [Dom])

-- @@key_D6
example : answer 2053 = Real.sqrt Real.pi / Real.sqrt 2053 * Real.exp (-4106) := by
  norm_num [answer]

-- @@inst_D7
example := statement 100 (by norm_num [Dom])

-- @@key_D7
example : answer 100 = Real.sqrt Real.pi / Real.sqrt 100 * Real.exp (-200) := by
  norm_num [answer]

-- @@inst_D8
example := statement 3000 (by norm_num [Dom])

-- @@key_D8
example : answer 3000 = Real.sqrt Real.pi / Real.sqrt 3000 * Real.exp (-6000) := by
  norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ a : ℤ, Dom a :=
  ⟨1985, by norm_num [Dom]⟩

end PA
