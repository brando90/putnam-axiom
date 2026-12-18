import Mathlib

namespace PA

-- @@core
/-- `r num n` = min of `|c - d * √(num^2 - 1)|` over nonnegative integers `c, d` with `c + d = n`. -/
noncomputable def r (num : ℕ) (n : ℕ) : ℝ :=
  sInf {x : ℝ | ∃ c d : ℕ, c + d = n ∧ x = |(c : ℝ) - (d : ℝ) * Real.sqrt ((num : ℝ) ^ 2 - 1)|}

noncomputable abbrev answer (num : ℕ) : ℝ := (1 + Real.sqrt ((num : ℝ) ^ 2 - 1)) / 2

def Dom (num : ℕ) : Prop := 2 ≤ num ∧ num ≤ 100

theorem statement (num : ℕ) (h : Dom num) :
    IsLeast {g : ℝ | 0 < g ∧ ∀ n : ℕ, 0 < n → r num n ≤ g} (answer num) := by sorry

-- @@inst_R1
example := statement 27 (by unfold Dom; norm_num)
-- @@key_R1
example : answer 27 = (1 + Real.sqrt 728) / 2 := by unfold answer; norm_num
-- @@inst_R2
example := statement 33 (by unfold Dom; norm_num)
-- @@key_R2
example : answer 33 = (1 + Real.sqrt 1088) / 2 := by unfold answer; norm_num
-- @@inst_R3
example := statement 78 (by unfold Dom; norm_num)
-- @@key_R3
example : answer 78 = (1 + Real.sqrt 6083) / 2 := by unfold answer; norm_num
-- @@inst_R4
example := statement 46 (by unfold Dom; norm_num)
-- @@key_R4
example : answer 46 = (1 + Real.sqrt 2115) / 2 := by unfold answer; norm_num
-- @@inst_R5
example := statement 10 (by unfold Dom; norm_num)
-- @@key_R5
example : answer 10 = (1 + Real.sqrt 99) / 2 := by unfold answer; norm_num
-- @@inst_D1
example := statement 42 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 42 = (1 + Real.sqrt 1763) / 2 := by unfold answer; norm_num
-- @@inst_D2
example := statement 29 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 29 = (1 + Real.sqrt 840) / 2 := by unfold answer; norm_num
-- @@inst_D3
example := statement 37 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 37 = (1 + Real.sqrt 1368) / 2 := by unfold answer; norm_num
-- @@inst_D4
example := statement 27 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 27 = (1 + Real.sqrt 728) / 2 := by unfold answer; norm_num
-- @@inst_D5
example := statement 72 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 72 = (1 + Real.sqrt 5183) / 2 := by unfold answer; norm_num
-- @@inst_D6
example := statement 53 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 53 = (1 + Real.sqrt 2808) / 2 := by unfold answer; norm_num
-- @@inst_D8
example := statement 100 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 100 = (1 + Real.sqrt 9999) / 2 := by unfold answer; norm_num

-- @@nonvac
theorem nonvacuity : ∃ num : ℕ, Dom num := ⟨2, by unfold Dom; norm_num⟩

end PA
