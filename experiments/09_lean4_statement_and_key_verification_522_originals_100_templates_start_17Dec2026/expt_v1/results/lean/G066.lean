import Mathlib
open Finset

namespace PA

-- @@core
/-- The sequence rules of the problem, on positive integers (value at 0 unconstrained). -/
def Rules (c : ℕ → ℤ) : Prop :=
  c 1 = 1 ∧ (∀ n : ℕ, 1 ≤ n → c (2 * n) = c n) ∧
    (∀ n : ℕ, 1 ≤ n → c (2 * n + 1) = (-1) ^ n * c n)

/-- Generator parameter `lim` = L; the displayed upper limit is 2L+1. -/
def Dom (L : ℕ) : Prop := 3 ≤ L ∧ L ≤ 2500

noncomputable abbrev answer (L : ℕ) : ℤ := -1

theorem statement (L : ℕ) (h : Dom L) :
    ∀ c : ℕ → ℤ, Rules c →
      (∑ n ∈ Finset.Icc 1 (2 * L + 1), c n * c (n + 2)) = answer L := by sorry

-- @@inst_R1
example := statement 1086 (by norm_num [Dom])
-- @@key_R1
example : answer 1086 = -1 := by norm_num
-- @@inst_R2
example := statement 2418 (by norm_num [Dom])
-- @@key_R2
example : answer 2418 = -1 := by norm_num
-- @@inst_R3
example := statement 1744 (by norm_num [Dom])
-- @@key_R3
example : answer 1744 = -1 := by norm_num
-- @@inst_R4
example := statement 923 (by norm_num [Dom])
-- @@key_R4
example : answer 923 = -1 := by norm_num
-- @@inst_R5
example := statement 1091 (by norm_num [Dom])
-- @@key_R5
example : answer 1091 = -1 := by norm_num
-- @@inst_D1
example := statement 2451 (by norm_num [Dom])
-- @@key_D1
example : answer 2451 = -1 := by norm_num
-- @@inst_D2
example := statement 349 (by norm_num [Dom])
-- @@key_D2
example : answer 349 = -1 := by norm_num
-- @@inst_D3
example := statement 2043 (by norm_num [Dom])
-- @@key_D3
example : answer 2043 = -1 := by norm_num
-- @@inst_D4
example := statement 181 (by norm_num [Dom])
-- @@key_D4
example : answer 181 = -1 := by norm_num
-- @@inst_D5
example := statement 94 (by norm_num [Dom])
-- @@key_D5
example : answer 94 = -1 := by norm_num
-- @@inst_D6
example := statement 926 (by norm_num [Dom])
-- @@key_D6
example : answer 926 = -1 := by norm_num
-- @@inst_D7
example := statement 3 (by norm_num [Dom])
-- @@key_D7
example : answer 3 = -1 := by norm_num
-- @@inst_D8
example := statement 2500 (by norm_num [Dom])
-- @@key_D8
example : answer 2500 = -1 := by norm_num

-- @@nonvac
def cw : ℕ → ℤ
  | 0 => 1
  | 1 => 1
  | (n + 2) => if (n + 2) % 2 = 0 then cw ((n + 2) / 2)
      else (-1) ^ ((n + 2) / 2) * cw ((n + 2) / 2)
decreasing_by all_goals omega

theorem nonvacuity : ∃ L : ℕ, ∃ c : ℕ → ℤ, Dom L ∧ Rules c := by
  refine ⟨1006, cw, by norm_num [Dom], ?_, ?_, ?_⟩
  · rw [cw]
  · intro n hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have h1 : 2 * (m + 1) = 2 * m + 2 := by ring
    rw [h1, cw]
    have h2 : (2 * m + 2) % 2 = 0 := by omega
    have h3 : (2 * m + 2) / 2 = m + 1 := by omega
    rw [if_pos h2, h3]
  · intro n hn
    obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
    have h1 : 2 * (m + 1) + 1 = (2 * m + 1) + 2 := by ring
    rw [h1, cw]
    have h2 : ¬ ((2 * m + 1) + 2) % 2 = 0 := by omega
    have h3 : ((2 * m + 1) + 2) / 2 = m + 1 := by omega
    rw [if_neg h2, h3]

end PA
