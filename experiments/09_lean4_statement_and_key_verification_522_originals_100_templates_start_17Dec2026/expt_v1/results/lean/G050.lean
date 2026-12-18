import Mathlib

namespace PA

-- @@core
/-- Generator semantics: the upper endpoint is `a + b` (the generator sets `b := a + b`). -/
def Dom (a b : ℕ) : Prop := 2 ≤ a ∧ a ≤ 50 ∧ 1 ≤ b ∧ b ≤ 50

/-- Feasible set: `x^4 + a^2 (a+b)^2 ≤ (a^2 + (a+b)^2) x^2`. -/
def S (a b : ℕ) : Set ℝ :=
  {x : ℝ | x ^ 4 + (a : ℝ) ^ 2 * ((a : ℝ) + b) ^ 2 ≤ ((a : ℝ) ^ 2 + ((a : ℝ) + b) ^ 2) * x ^ 2}

/-- Generator key: `max(f(-a), f(a+b))`, which equals `f(a+b)` on the domain. -/
noncomputable abbrev answer (a b : ℕ) : ℝ :=
  max ((-(a : ℝ)) ^ 3 - 3 * (-(a : ℝ))) (((a : ℝ) + b) ^ 3 - 3 * ((a : ℝ) + b))

theorem statement (a b : ℕ) (h : Dom a b) :
    IsGreatest ((fun x : ℝ => x ^ 3 - 3 * x) '' S a b) (answer a b) := by sorry

-- @@inst_R1
example := statement 40 48 (by unfold Dom; norm_num)
-- @@key_R1
example : answer 40 48 = 681208 := by norm_num [answer]
-- @@inst_R2
example := statement 47 8 (by unfold Dom; norm_num)
-- @@key_R2
example : answer 47 8 = 166210 := by norm_num [answer]
-- @@inst_R3
example := statement 12 20 (by unfold Dom; norm_num)
-- @@key_R3
example : answer 12 20 = 32672 := by norm_num [answer]
-- @@inst_R4
example := statement 8 38 (by unfold Dom; norm_num)
-- @@key_R4
example : answer 8 38 = 97198 := by norm_num [answer]
-- @@inst_R5
example := statement 3 20 (by unfold Dom; norm_num)
-- @@key_R5
example : answer 3 20 = 12098 := by norm_num [answer]
-- @@inst_D1
example := statement 32 2 (by unfold Dom; norm_num)
-- @@key_D1
example : answer 32 2 = 39202 := by norm_num [answer]
-- @@inst_D2
example := statement 28 29 (by unfold Dom; norm_num)
-- @@key_D2
example : answer 28 29 = 185022 := by norm_num [answer]
-- @@inst_D3
example := statement 49 24 (by unfold Dom; norm_num)
-- @@key_D3
example : answer 49 24 = 388798 := by norm_num [answer]
-- @@inst_D4
example := statement 36 42 (by unfold Dom; norm_num)
-- @@key_D4
example : answer 36 42 = 474318 := by norm_num [answer]
-- @@inst_D5
example := statement 50 38 (by unfold Dom; norm_num)
-- @@key_D5
example : answer 50 38 = 681208 := by norm_num [answer]
-- @@inst_D6
example := statement 39 35 (by unfold Dom; norm_num)
-- @@key_D6
example : answer 39 35 = 405002 := by norm_num [answer]
-- @@inst_D8
example := statement 50 50 (by unfold Dom; norm_num)
-- @@key_D8
example : answer 50 50 = 999700 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ a b : ℕ, Dom a b := ⟨2, 1, by unfold Dom; norm_num⟩

end PA
