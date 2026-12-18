import Mathlib

namespace PA

-- @@core
abbrev Triple := ℕ × ℕ × ℕ

def S : Set Triple :=
  {t | Nat.Prime t.1 ∧ Nat.Prime t.2.1 ∧ Nat.Prime t.2.2 ∧
    ∃ x : ℚ, (t.1 : ℚ) * x ^ 2 + (t.2.1 : ℚ) * x +
      (t.2.2 : ℚ) = 0}

def validPrimes : Set ℕ :=
  {ℓ | Nat.Prime ℓ ∧ ∃ F : Finset Triple, 7 ≤ F.card ∧
    ∀ t ∈ F, t ∈ S ∧ (t.1 = ℓ ∨ t.2.1 = ℓ ∨ t.2.2 = ℓ)}

noncomputable abbrev answer : ℕ := 10

theorem statement :
    validPrimes.Finite ∧
      (∏ᶠ ℓ : {n : ℕ // n ∈ validPrimes}, (ℓ : ℕ)) = answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
