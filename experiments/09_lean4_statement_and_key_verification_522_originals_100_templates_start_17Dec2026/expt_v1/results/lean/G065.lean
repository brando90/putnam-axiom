import Mathlib

namespace PA

-- @@core
def stepPoint (p : ℤ × ℤ) (k : ℕ) (len : ℤ) : ℤ × ℤ :=
  match k % 4 with
  | 0 => (p.1 + len, p.2)
  | 1 => (p.1, p.2 + len)
  | 2 => (p.1 - len, p.2)
  | _ => (p.1, p.2 - len)

def IsGrowingSpiral (m : ℕ) (P : ℕ → ℤ × ℤ) : Prop :=
  2 ≤ m ∧
  P 0 = (0, 0) ∧
  ∃ len : ℕ → ℤ,
    (∀ k : ℕ, k < m → 0 < len k) ∧
    (∀ i j : ℕ, i < j → j < m → len i < len j) ∧
    (∀ k : ℕ, k < m → P (k + 1) = stepPoint (P k) k (len k))

def IsGrowingSpiralEnd (p : ℤ × ℤ) : Prop :=
  ∃ (m : ℕ) (P : ℕ → ℤ × ℤ), IsGrowingSpiral m P ∧ P m = p

def Dom (n : ℕ) : Prop :=
  3 ≤ n ∧ n ≤ 5000

noncomputable abbrev answer (n : ℕ) : ℕ :=
  5 * n - 2

theorem statement (n : ℕ) (h : Dom n) :
    Set.ncard {p : ℤ × ℤ |
      0 ≤ p.1 ∧ p.1 ≤ (n : ℤ) ∧ 0 ≤ p.2 ∧ p.2 ≤ (n : ℤ) ∧ ¬ IsGrowingSpiralEnd p} =
    answer n := by
  sorry

-- @@inst_R1
example := statement 1289 (by norm_num [Dom])

-- @@key_R1
example : answer 1289 = 6443 := by norm_num

-- @@inst_R2
example := statement 617 (by norm_num [Dom])

-- @@key_R2
example : answer 617 = 3083 := by norm_num

-- @@inst_R3
example := statement 3693 (by norm_num [Dom])

-- @@key_R3
example : answer 3693 = 18463 := by norm_num

-- @@inst_R4
example := statement 2388 (by norm_num [Dom])

-- @@key_R4
example : answer 2388 = 11938 := by norm_num

-- @@inst_R5
example := statement 2319 (by norm_num [Dom])

-- @@key_R5
example : answer 2319 = 11593 := by norm_num

-- @@inst_D1
example := statement 477 (by norm_num [Dom])

-- @@key_D1
example : answer 477 = 2383 := by norm_num

-- @@inst_D2
example := statement 2922 (by norm_num [Dom])

-- @@key_D2
example : answer 2922 = 14608 := by norm_num

-- @@inst_D3
example := statement 3967 (by norm_num [Dom])

-- @@key_D3
example : answer 3967 = 19833 := by norm_num

-- @@inst_D4
example := statement 3819 (by norm_num [Dom])

-- @@key_D4
example : answer 3819 = 19093 := by norm_num

-- @@inst_D5
example := statement 2078 (by norm_num [Dom])

-- @@key_D5
example : answer 2078 = 10388 := by norm_num

-- @@inst_D6
example := statement 1897 (by norm_num [Dom])

-- @@key_D6
example : answer 1897 = 9483 := by norm_num

-- @@inst_D7
example := statement 3 (by norm_num [Dom])

-- @@key_D7
example : answer 3 = 13 := by norm_num

-- @@inst_D8
example := statement 5000 (by norm_num [Dom])

-- @@key_D8
example : answer 5000 = 24998 := by norm_num

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom n :=
  ⟨2011, by norm_num [Dom]⟩

end PA
