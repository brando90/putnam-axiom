import Mathlib

namespace PA

-- @@core
def AllowedTerms : Set ℕ := {1, 2, 3, 4, 5, 6, 10}

def SeqSet (L M : ℕ) : Set (Fin L → ℕ) :=
  {s : Fin L → ℕ | (∀ i : Fin L, s i ∈ AllowedTerms) ∧
    Finset.sum (Finset.univ : Finset (Fin L)) s = M}

abbrev Dom (length total_sum : ℕ) : Prop :=
  100 ≤ length ∧ length ≤ 10000 ∧ 100 ≤ total_sum ∧ total_sum ≤ 10000

noncomputable abbrev answer (length total_sum : ℕ) : ℝ :=
  (2 : ℝ) ^ (length + total_sum) * ((2018 : ℝ) / 2048) ^ length

theorem statement (length total_sum : ℕ) (h : Dom length total_sum) :
    IsGreatest
      {n : ℝ | ∃ S : Set (Fin length → ℕ),
        S = SeqSet length (length + total_sum) ∧ n = (Set.ncard S : ℝ)}
      (answer length total_sum) := by
  sorry

-- @@inst_R1
example := statement 1221 3946 (by norm_num [Dom])

-- @@key_R1
example : answer 1221 3946 = (2 : ℝ) ^ 5167 * ((2018 : ℝ) / 2048) ^ 1221 := by
  dsimp only [answer]
  rw [show (1221 : ℕ) + 3946 = 5167 by norm_num]

-- @@inst_R2
example := statement 4808 3827 (by norm_num [Dom])

-- @@key_R2
example : answer 4808 3827 = (2 : ℝ) ^ 8635 * ((2018 : ℝ) / 2048) ^ 4808 := by
  dsimp only [answer]
  rw [show (4808 : ℕ) + 3827 = 8635 by norm_num]

-- @@inst_R3
example := statement 1580 7210 (by norm_num [Dom])

-- @@key_R3
example : answer 1580 7210 = (2 : ℝ) ^ 8790 * ((2018 : ℝ) / 2048) ^ 1580 := by
  dsimp only [answer]
  rw [show (1580 : ℕ) + 7210 = 8790 by norm_num]

-- @@inst_R4
example := statement 1746 7369 (by norm_num [Dom])

-- @@key_R4
example : answer 1746 7369 = (2 : ℝ) ^ 9115 * ((2018 : ℝ) / 2048) ^ 1746 := by
  dsimp only [answer]
  rw [show (1746 : ℕ) + 7369 = 9115 by norm_num]

-- @@inst_R5
example := statement 5006 574 (by norm_num [Dom])

-- @@key_R5
example : answer 5006 574 = (2 : ℝ) ^ 5580 * ((2018 : ℝ) / 2048) ^ 5006 := by
  dsimp only [answer]
  rw [show (5006 : ℕ) + 574 = 5580 by norm_num]

-- @@inst_D1
example := statement 3982 3708 (by norm_num [Dom])

-- @@key_D1
example : answer 3982 3708 = (2 : ℝ) ^ 7690 * ((2018 : ℝ) / 2048) ^ 3982 := by
  dsimp only [answer]
  rw [show (3982 : ℕ) + 3708 = 7690 by norm_num]

-- @@inst_D2
example := statement 6469 2061 (by norm_num [Dom])

-- @@key_D2
example : answer 6469 2061 = (2 : ℝ) ^ 8530 * ((2018 : ℝ) / 2048) ^ 6469 := by
  dsimp only [answer]
  rw [show (6469 : ℕ) + 2061 = 8530 by norm_num]

-- @@inst_D3
example := statement 3153 3311 (by norm_num [Dom])

-- @@key_D3
example : answer 3153 3311 = (2 : ℝ) ^ 6464 * ((2018 : ℝ) / 2048) ^ 3153 := by
  dsimp only [answer]
  rw [show (3153 : ℕ) + 3311 = 6464 by norm_num]

-- @@inst_D4
example := statement 9147 8041 (by norm_num [Dom])

-- @@key_D4
example : answer 9147 8041 = (2 : ℝ) ^ 17188 * ((2018 : ℝ) / 2048) ^ 9147 := by
  dsimp only [answer]
  rw [show (9147 : ℕ) + 8041 = 17188 by norm_num]

-- @@inst_D5
example := statement 5458 435 (by norm_num [Dom])

-- @@key_D5
example : answer 5458 435 = (2 : ℝ) ^ 5893 * ((2018 : ℝ) / 2048) ^ 5458 := by
  dsimp only [answer]
  rw [show (5458 : ℕ) + 435 = 5893 by norm_num]

-- @@inst_D6
example := statement 1573 3096 (by norm_num [Dom])

-- @@key_D6
example : answer 1573 3096 = (2 : ℝ) ^ 4669 * ((2018 : ℝ) / 2048) ^ 1573 := by
  dsimp only [answer]
  rw [show (1573 : ℕ) + 3096 = 4669 by norm_num]

-- @@inst_D7
example := statement 100 100 (by norm_num [Dom])

-- @@key_D7
example : answer 100 100 = (2 : ℝ) ^ 200 * ((2018 : ℝ) / 2048) ^ 100 := by
  dsimp only [answer]
  rw [show (100 : ℕ) + 100 = 200 by norm_num]

-- @@inst_D8
example := statement 10000 10000 (by norm_num [Dom])

-- @@key_D8
example : answer 10000 10000 = (2 : ℝ) ^ 20000 * ((2018 : ℝ) / 2048) ^ 10000 := by
  dsimp only [answer]
  rw [show (10000 : ℕ) + 10000 = 20000 by norm_num]

-- @@nonvac
theorem nonvacuity : ∃ length total_sum : ℕ, Dom length total_sum :=
  ⟨100, 100, by norm_num [Dom]⟩

end PA
