import Mathlib

namespace PA

-- @@core
noncomputable def cosProd (n : ℕ) (x : ℝ) : ℝ :=
  (Finset.Icc 1 n).prod (fun k : ℕ => Real.cos ((k : ℝ) * x))

def answerAux (c : ℕ) : ℕ → ℕ → ℕ
  | 0, n => n
  | fuel + 1, n =>
    if c ≤ n * (n + 1) * (2 * n + 1) / 6 then n else answerAux c fuel (n + 1)

abbrev answer (c_2023 : ℕ) : ℕ :=
  answerAux c_2023 c_2023 1

abbrev Dom (c_2023 : ℕ) : Prop :=
  1 ≤ c_2023 ∧ c_2023 ≤ 100000

theorem statement (c_2023 : ℕ) (h : Dom c_2023) :
    IsLeast {n : ℕ | 0 < n ∧ |deriv (deriv (cosProd n)) 0| > (c_2023 : ℝ)} (answer c_2023) := by
  sorry

-- @@inst_R1
example := statement 27153 (by decide)

-- @@key_R1
example : answer 27153 = 43 := by decide

-- @@inst_R2
example := statement 43065 (by decide)

-- @@key_R2
example : answer 43065 = 51 := by decide

-- @@inst_R3
example := statement 372 (by decide)

-- @@key_R3
example : answer 372 = 10 := by decide

-- @@inst_R4
example := statement 70808 (by decide)

-- @@key_R4
example : answer 70808 = 60 := by decide

-- @@inst_R5
example := statement 86647 (by decide)

-- @@key_R5
example : answer 86647 = 64 := by decide

-- @@inst_D1
example := statement 97922 (by decide)

-- @@key_D1
example : answer 97922 = 66 := by decide

-- @@inst_D2
example := statement 85107 (by decide)

-- @@key_D2
example : answer 85107 = 63 := by decide

-- @@inst_D3
example := statement 6913 (by decide)

-- @@key_D3
example : answer 6913 = 27 := by decide

-- @@inst_D4
example := statement 61023 (by decide)

-- @@key_D4
example : answer 61023 = 57 := by decide

-- @@inst_D5
example := statement 69057 (by decide)

-- @@key_D5
example : answer 69057 = 59 := by decide

-- @@inst_D6
example := statement 97073 (by decide)

-- @@key_D6
example : answer 97073 = 66 := by decide

-- @@inst_D7
example := statement 1 (by decide)

-- @@key_D7
example : answer 1 = 1 := by decide

-- @@inst_D8
example := statement 100000 (by decide)

-- @@key_D8
example : answer 100000 = 67 := by decide

-- @@nonvac
theorem nonvacuity : ∃ c_2023 : ℕ, Dom c_2023 :=
  ⟨2023, by decide⟩

end PA
