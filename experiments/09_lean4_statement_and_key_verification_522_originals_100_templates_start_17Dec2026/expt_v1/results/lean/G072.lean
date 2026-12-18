import Mathlib

namespace PA

-- @@core
/-- The sequence a_0 = 1, a_1 = 2, a_n = 4 a_{n-1} - a_{n-2}. -/
def a : ℕ → ℤ
  | 0 => 1
  | 1 => 2
  | (n + 2) => 4 * a (n + 1) - a n

/-- Template key: the generator always outputs 181, whatever the value of num. -/
noncomputable abbrev answer (_num : ℕ) : ℕ := 181

/-- The generator draws num from 0..100 and asks about a_{5·num}. num = 0 gives a_0 = 1,
which has no prime factor, so it is excluded as ill-posed. -/
def Dom (num : ℕ) : Prop := 1 ≤ num ∧ num ≤ 100

/-- The smallest odd prime factor of a_{5·num} is `answer num`. -/
theorem statement (num : ℕ) (h : Dom num) :
    IsLeast {p : ℕ | p.Prime ∧ Odd p ∧ (p : ℤ) ∣ a (5 * num)} (answer num) := by
  sorry

-- @@inst_R1
example := statement 59 (by norm_num [Dom])
-- @@key_R1
example : answer 59 = 181 := by rfl
-- @@inst_R2
example := statement 23 (by norm_num [Dom])
-- @@key_R2
example : answer 23 = 181 := by rfl
-- @@inst_R3
example := statement 79 (by norm_num [Dom])
-- @@key_R3
example : answer 79 = 181 := by rfl
-- @@inst_R4
example := statement 83 (by norm_num [Dom])
-- @@key_R4
example : answer 83 = 181 := by rfl
-- @@inst_R5
example := statement 7 (by norm_num [Dom])
-- @@key_R5
example : answer 7 = 181 := by rfl
-- @@inst_D1
example := statement 69 (by norm_num [Dom])
-- @@key_D1
example : answer 69 = 181 := by rfl
-- @@inst_D2
example := statement 28 (by norm_num [Dom])
-- @@key_D2
example : answer 28 = 181 := by rfl
-- @@inst_D3
example := statement 68 (by norm_num [Dom])
-- @@key_D3
example : answer 68 = 181 := by rfl
-- @@inst_D4
example := statement 48 (by norm_num [Dom])
-- @@key_D4
example : answer 48 = 181 := by rfl
-- @@inst_D5
example := statement 82 (by norm_num [Dom])
-- @@key_D5
example : answer 82 = 181 := by rfl
-- @@inst_D6
example := statement 69 (by norm_num [Dom])
-- @@key_D6
example : answer 69 = 181 := by rfl
-- @@inst_D7
-- num = 0 is outside Dom: a_0 = 1 has no prime factor, so the question is ill-posed and Dom 0 is false.
-- @@key_D7
example : answer 0 = 181 := by rfl
-- @@inst_D8
example := statement 100 (by norm_num [Dom])
-- @@key_D8
example : answer 100 = 181 := by rfl

-- @@nonvac
theorem nonvacuity : ∃ num : ℕ, Dom num := ⟨1, by norm_num [Dom]⟩

end PA
