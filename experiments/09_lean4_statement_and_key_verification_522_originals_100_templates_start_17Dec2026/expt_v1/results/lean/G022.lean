import Mathlib

open Finset

namespace PA

-- @@core
/-- Entry `a_{ij} = i * j` of the order-`n` matrix, with 1-based indices `i = i'+1`, `j = j'+1`. -/
def entry (n : ℕ) (i j : Fin n) : ℤ := ((i : ℕ) + 1 : ℤ) * ((j : ℕ) + 1 : ℤ)

/-- The term of the Leibniz expansion of `det (a_{ij})` indexed by the permutation `σ`. -/
def term (n : ℕ) (σ : Equiv.Perm (Fin n)) : ℤ :=
  (Equiv.Perm.sign σ : ℤ) * ∏ i, entry n (σ i) i

/-- The generator draws a prime `p` in `[97, 419]`; the matrix has order `p - 1`. -/
def Dom (p : ℕ) : Prop := Nat.Prime p ∧ 97 ≤ p ∧ p ≤ 419

abbrev answer (_p : ℕ) : ℕ := 1

theorem statement (p : ℕ) (h : Dom p) :
    IsGreatest {r : ℕ | ∃ σ : Equiv.Perm (Fin (p - 1)), r = (term (p - 1) σ).natAbs % p}
      (answer p) := by sorry

-- @@inst_R1
example := statement 331 (by norm_num [Dom])
-- @@key_R1
example : answer 331 = 1 := rfl
-- @@inst_R3
example := statement 251 (by norm_num [Dom])
-- @@key_R3
example : answer 251 = 1 := rfl
-- @@inst_R4
example := statement 367 (by norm_num [Dom])
-- @@key_R4
example : answer 367 = 1 := rfl
-- @@inst_R5
example := statement 151 (by norm_num [Dom])
-- @@key_R5
example : answer 151 = 1 := rfl
-- @@inst_D1
example := statement 157 (by norm_num [Dom])
-- @@key_D1
example : answer 157 = 1 := rfl
-- @@inst_D2
example := statement 311 (by norm_num [Dom])
-- @@key_D2
example : answer 311 = 1 := rfl
-- @@inst_D3
example := statement 271 (by norm_num [Dom])
-- @@key_D3
example : answer 271 = 1 := rfl
-- @@inst_D4
example := statement 263 (by norm_num [Dom])
-- @@key_D4
example : answer 263 = 1 := rfl
-- @@inst_D5
example := statement 107 (by norm_num [Dom])
-- @@key_D5
example : answer 107 = 1 := rfl
-- @@inst_D6
example := statement 229 (by norm_num [Dom])
-- @@key_D6
example : answer 229 = 1 := rfl
-- @@inst_D7
example := statement 97 (by norm_num [Dom])
-- @@key_D7
example : answer 97 = 1 := rfl
-- @@inst_D8
example := statement 419 (by norm_num [Dom])
-- @@key_D8
example : answer 419 = 1 := rfl

-- @@nonvac
theorem nonvacuity : ∃ p : ℕ, Dom p := ⟨101, by norm_num [Dom]⟩

end PA
