import Mathlib

namespace PA

-- @@core
/-- Δ of the substring of `s` occupying positions `i, i+1, …, j-1` (X ↦ true, O ↦ false). -/
def delta {n : ℕ} (s : Fin n → Bool) (i j : ℕ) : ℤ :=
  ∑ k : Fin n, if i ≤ k.val ∧ k.val < j then (if s k then (1 : ℤ) else -1) else 0

/-- `s` is balanced: every substring of consecutive symbols has `-2 ≤ Δ ≤ 2`. -/
def Balanced {n : ℕ} (s : Fin n → Bool) : Prop :=
  ∀ i j : ℕ, i ≤ j → j ≤ n → -2 ≤ delta s i j ∧ delta s i j ≤ 2

noncomputable abbrev answer : ℕ → ℕ := fun n => 2 ^ ((n + 2) / 2) + 2 ^ ((n + 1) / 2) - 2

theorem statement (n : ℕ) :
    Nat.card {s : Fin n → Bool // Balanced s} = answer n := by sorry

-- @@nonvac
example : True := trivial

end PA
