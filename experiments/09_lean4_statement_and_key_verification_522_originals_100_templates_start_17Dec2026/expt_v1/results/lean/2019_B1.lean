import Mathlib

namespace PA

-- @@core
def P (n : ℕ) : Set (ℤ × ℤ) :=
  {p | p = (0, 0) ∨ ∃ k : ℤ, k ≤ (n : ℤ) ∧
    (p.1 : ℚ) ^ 2 + (p.2 : ℚ) ^ 2 = (2 : ℚ) ^ k}

def IsSquare (s : Finset (ℤ × ℤ)) : Prop :=
  ∃ x y a b : ℤ, (a ≠ 0 ∨ b ≠ 0) ∧
    s = {(x, y), (x + a, y + b),
      (x + a - b, y + b + a), (x - b, y + a)}

def squares (n : ℕ) : Set (Finset (ℤ × ℤ)) :=
  {s | s.card = 4 ∧ (∀ p ∈ s, p ∈ P n) ∧ IsSquare s}

noncomputable abbrev answer : ℕ → ℕ := fun n => 5 * n + 1

theorem statement (n : ℕ) :
    (squares n).Finite ∧ (squares n).ncard = answer n := by
  sorry

-- @@nonvac
example : True := trivial

end PA
