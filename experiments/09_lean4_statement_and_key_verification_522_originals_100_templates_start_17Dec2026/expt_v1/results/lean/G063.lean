import Mathlib

namespace PA

-- @@core
/-- `dist k j` = probability of exactly `j` hits among the first `k + 2` shots.
Shot 1 is a hit, shot 2 a miss; afterwards, with `j` hits among `k + 2` shots taken,
the next shot is a hit with probability `j / (k + 2)`. -/
noncomputable def dist : ℕ → ℕ → ℝ
  | 0, j => if j = 1 then 1 else 0
  | k + 1, 0 => dist k 0 * (1 - (0 : ℝ) / ((k : ℝ) + 2))
  | k + 1, j + 1 =>
      dist k j * ((j : ℝ) / ((k : ℝ) + 2)) +
      dist k (j + 1) * (1 - ((j : ℝ) + 1) / ((k : ℝ) + 2))

/-- Parameters: `m` hits, `n` misses, `m + n` shots in total. -/
def Dom (m n : ℕ) : Prop := 1 ≤ m ∧ 1 ≤ n

noncomputable abbrev answer (m n : ℕ) : ℝ := 1 / ((m : ℝ) + n - 1)

theorem statement (m n : ℕ) (h : Dom m n) : dist (m + n - 2) m = answer m n := by sorry

-- @@inst_R1
example := statement 4611 2490 (by norm_num [Dom])

-- @@key_R1
example : answer 4611 2490 = 1 / 7100 := by norm_num [answer]

-- @@inst_R2
example := statement 698 2034 (by norm_num [Dom])

-- @@key_R2
example : answer 698 2034 = 1 / 2731 := by norm_num [answer]

-- @@inst_R3
example := statement 971 4572 (by norm_num [Dom])

-- @@key_R3
example : answer 971 4572 = 1 / 5542 := by norm_num [answer]

-- @@inst_R4
example := statement 3410 4967 (by norm_num [Dom])

-- @@key_R4
example : answer 3410 4967 = 1 / 8376 := by norm_num [answer]

-- @@inst_R5
example := statement 4884 1849 (by norm_num [Dom])

-- @@key_R5
example : answer 4884 1849 = 1 / 6732 := by norm_num [answer]

-- @@inst_D1
example := statement 1588 869 (by norm_num [Dom])

-- @@key_D1
example : answer 1588 869 = 1 / 2456 := by norm_num [answer]

-- @@inst_D2
example := statement 3928 2825 (by norm_num [Dom])

-- @@key_D2
example : answer 3928 2825 = 1 / 6752 := by norm_num [answer]

-- @@inst_D3
example := statement 1244 2497 (by norm_num [Dom])

-- @@key_D3
example : answer 1244 2497 = 1 / 3740 := by norm_num [answer]

-- @@inst_D4
example := statement 973 2166 (by norm_num [Dom])

-- @@key_D4
example : answer 973 2166 = 1 / 3138 := by norm_num [answer]

-- @@inst_D5
example := statement 4985 3903 (by norm_num [Dom])

-- @@key_D5
example : answer 4985 3903 = 1 / 8887 := by norm_num [answer]

-- @@inst_D6
example := statement 2817 3605 (by norm_num [Dom])

-- @@key_D6
example : answer 2817 3605 = 1 / 6421 := by norm_num [answer]

-- @@inst_D7
example := statement 1 1 (by norm_num [Dom])

-- @@key_D7
example : answer 1 1 = 1 / 1 := by norm_num [answer]

-- @@inst_D8
example := statement 5000 5000 (by norm_num [Dom])

-- @@key_D8
example : answer 5000 5000 = 1 / 9999 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ m n : ℕ, Dom m n := ⟨1, 1, by norm_num [Dom]⟩

end PA
