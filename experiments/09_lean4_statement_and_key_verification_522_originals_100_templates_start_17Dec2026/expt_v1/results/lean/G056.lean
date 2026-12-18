import Mathlib

namespace PA

-- @@core
/-- Template answer: the smallest such n is 2a+1. -/
def answer (a : ℕ) : ℕ := 2 * a + 1

/-- Generator range for `a` (RandomInt(100, 3000)); the problem is well posed for all a ≥ 2. -/
def Dom (a : ℕ) : Prop := 100 ≤ a ∧ a ≤ 3000

/-- The set of positive integers n such that every integer m with 0 < m < a admits
an integer k with m/a < k/n < (m+1)/(a+1). -/
def Good (a : ℕ) : Set ℕ :=
  {n : ℕ | 0 < n ∧ ∀ m : ℤ, 0 < m → m < (a : ℤ) →
    ∃ k : ℤ, (m : ℚ) / (a : ℚ) < (k : ℚ) / (n : ℚ) ∧
      (k : ℚ) / (n : ℚ) < ((m : ℚ) + 1) / ((a : ℚ) + 1)}

theorem statement (a : ℕ) (h : Dom a) : IsLeast (Good a) (answer a) := by sorry

-- @@inst_R1
example := statement 2050 (by unfold Dom; norm_num)
-- @@key_R1
example : answer 2050 = 4101 := by norm_num [answer]
-- @@inst_R2
example := statement 1935 (by unfold Dom; norm_num)
-- @@key_R2
example : answer 1935 = 3871 := by norm_num [answer]
-- @@inst_R3
example := statement 1305 (by unfold Dom; norm_num)
-- @@key_R3
example : answer 1305 = 2611 := by norm_num [answer]
-- @@inst_R4
example := statement 1096 (by unfold Dom; norm_num)
-- @@key_R4
example : answer 1096 = 2193 := by norm_num [answer]
-- @@inst_R5
example := statement 1611 (by unfold Dom; norm_num)
-- @@key_R5
example : answer 1611 = 3223 := by norm_num [answer]
-- @@inst_D1
example := statement 1000 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 1000 = 2001 := by norm_num [answer]
-- @@inst_D2
example := statement 1022 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 1022 = 2045 := by norm_num [answer]
-- @@inst_D3
example := statement 2036 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 2036 = 4073 := by norm_num [answer]
-- @@inst_D4
example := statement 1487 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 1487 = 2975 := by norm_num [answer]
-- @@inst_D5
example := statement 454 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 454 = 909 := by norm_num [answer]
-- @@inst_D6
example := statement 2073 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 2073 = 4147 := by norm_num [answer]
-- @@inst_D7
example := statement 100 (by unfold Dom; norm_num)
-- @@key_D7
example : answer 100 = 201 := by norm_num [answer]
-- @@inst_D8
example := statement 3000 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 3000 = 6001 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ a : ℕ, Dom a := ⟨100, by unfold Dom; norm_num⟩

end PA
