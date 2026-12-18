import Mathlib

namespace PA

-- @@core
def repunit1998 : ℕ :=
  Finset.sum (Finset.range 1998) (fun k => (10 : ℕ) ^ k)

noncomputable def nthDecimalDigit (x : ℝ) (i : ℕ) : ℕ :=
  Nat.floor ((10 : ℝ) ^ i * x) % 10

abbrev Dom (i : ℕ) : Prop :=
  100 ≤ i ∧ i ≤ 1000

noncomputable abbrev answer (i : ℕ) : ℕ :=
  if i = 1000 then 1 else 3

theorem statement (i : ℕ) (h : Dom i) :
    nthDecimalDigit (Real.sqrt (repunit1998 : ℝ)) i = answer i := by
  sorry

-- @@inst_R1
example := statement 687 (by norm_num [Dom])

-- @@key_R1
example : answer 687 = 3 := by norm_num [answer]

-- @@inst_R2
example := statement 580 (by norm_num [Dom])

-- @@key_R2
example : answer 580 = 3 := by norm_num [answer]

-- @@inst_R3
example := statement 551 (by norm_num [Dom])

-- @@key_R3
example : answer 551 = 3 := by norm_num [answer]

-- @@inst_R4
example := statement 288 (by norm_num [Dom])

-- @@key_R4
example : answer 288 = 3 := by norm_num [answer]

-- @@inst_R5
example := statement 358 (by norm_num [Dom])

-- @@key_R5
example : answer 358 = 3 := by norm_num [answer]

-- @@inst_D1
example := statement 521 (by norm_num [Dom])

-- @@key_D1
example : answer 521 = 3 := by norm_num [answer]

-- @@inst_D2
example := statement 608 (by norm_num [Dom])

-- @@key_D2
example : answer 608 = 3 := by norm_num [answer]

-- @@inst_D3
example := statement 343 (by norm_num [Dom])

-- @@key_D3
example : answer 343 = 3 := by norm_num [answer]

-- @@inst_D4
example := statement 447 (by norm_num [Dom])

-- @@key_D4
example : answer 447 = 3 := by norm_num [answer]

-- @@inst_D5
example := statement 531 (by norm_num [Dom])

-- @@key_D5
example : answer 531 = 3 := by norm_num [answer]

-- @@inst_D6
example := statement 992 (by norm_num [Dom])

-- @@key_D6
example : answer 992 = 3 := by norm_num [answer]

-- @@inst_D7
example := statement 100 (by norm_num [Dom])

-- @@key_D7
example : answer 100 = 3 := by norm_num [answer]

-- @@inst_D8
example := statement 1000 (by norm_num [Dom])

-- @@key_D8
example : answer 1000 = 1 := by norm_num [answer]

-- @@nonvac
theorem nonvacuity : ∃ i : ℕ, Dom i := by
  exact ⟨1000, by norm_num [Dom]⟩

end PA
