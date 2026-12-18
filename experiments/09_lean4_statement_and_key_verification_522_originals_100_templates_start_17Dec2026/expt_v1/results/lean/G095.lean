import Mathlib

namespace PA

-- @@core
def digitOneCount (k : ℕ) : ℕ :=
  List.count 1 (Nat.digits 3 k)

noncomputable def solSet (n : ℕ) : Set ℂ :=
  {z : ℂ | Finset.sum (Finset.range (3 ^ n))
    (fun k => (-2 : ℂ) ^ digitOneCount k * (z + (k : ℂ)) ^ (2 * n + 3)) = 0}

abbrev Dom (n : ℕ) : Prop :=
  1 ≤ n ∧ n ≤ 100000

noncomputable abbrev answer (n : ℕ) : ℂ :=
  -(((3 : ℂ) ^ (n + 1) - 3) / 2)

theorem statement (n : ℕ) (h : Dom n) :
    (solSet n).Finite ∧ (∑ᶠ z ∈ solSet n, z) = answer n := by
  sorry

-- @@inst_R1
example := statement 91984 (by decide)

-- @@key_R1
example : answer 91984 = -(((3 : ℂ) ^ 91985 - 3) / 2) := by rfl

-- @@inst_R2
example := statement 72265 (by decide)

-- @@key_R2
example : answer 72265 = -(((3 : ℂ) ^ 72266 - 3) / 2) := by rfl

-- @@inst_R3
example := statement 59187 (by decide)

-- @@key_R3
example : answer 59187 = -(((3 : ℂ) ^ 59188 - 3) / 2) := by rfl

-- @@inst_R4
example := statement 59442 (by decide)

-- @@key_R4
example : answer 59442 = -(((3 : ℂ) ^ 59443 - 3) / 2) := by rfl

-- @@inst_R5
example := statement 12464 (by decide)

-- @@key_R5
example : answer 12464 = -(((3 : ℂ) ^ 12465 - 3) / 2) := by rfl

-- @@inst_D1
example := statement 75302 (by decide)

-- @@key_D1
example : answer 75302 = -(((3 : ℂ) ^ 75303 - 3) / 2) := by rfl

-- @@inst_D2
example := statement 68601 (by decide)

-- @@key_D2
example : answer 68601 = -(((3 : ℂ) ^ 68602 - 3) / 2) := by rfl

-- @@inst_D3
example := statement 76264 (by decide)

-- @@key_D3
example : answer 76264 = -(((3 : ℂ) ^ 76265 - 3) / 2) := by rfl

-- @@inst_D4
example := statement 75039 (by decide)

-- @@key_D4
example : answer 75039 = -(((3 : ℂ) ^ 75040 - 3) / 2) := by rfl

-- @@inst_D5
example := statement 45160 (by decide)

-- @@key_D5
example : answer 45160 = -(((3 : ℂ) ^ 45161 - 3) / 2) := by rfl

-- @@inst_D6
example := statement 18825 (by decide)

-- @@key_D6
example : answer 18825 = -(((3 : ℂ) ^ 18826 - 3) / 2) := by rfl

-- @@inst_D7
example := statement 1 (by decide)

-- @@key_D7
example : answer 1 = -(((3 : ℂ) ^ 2 - 3) / 2) := by rfl

-- @@inst_D8
example := statement 100000 (by decide)

-- @@key_D8
example : answer 100000 = -(((3 : ℂ) ^ 100001 - 3) / 2) := by rfl

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom n :=
  ⟨1010, by decide⟩

end PA
