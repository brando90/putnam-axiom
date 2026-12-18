import Mathlib

namespace PA

-- @@core

-- A position contains exactly the uncovered squares.
def LegalMove (s : Finset ℕ) (i : ℕ) : Prop :=
  i ∈ s ∧ i + 1 ∈ s

def play (s : Finset ℕ) (i : ℕ) : Finset ℕ :=
  (s.erase i).erase (i + 1)

-- Alice can guarantee at least k uncovered squares.
-- The Boolean is true on Alice's turn and false on Bob's turn.
inductive CanEnsure (k : ℕ) : Bool → Finset ℕ → Prop
  | terminal (turn : Bool) (s : Finset ℕ)
      (finished : ∀ i, ¬ LegalMove s i)
      (score : k ≤ s.card) : CanEnsure k turn s
  | alice (s : Finset ℕ) (i : ℕ)
      (legal : LegalMove s i)
      (continuation : CanEnsure k false (play s i)) :
      CanEnsure k true s
  | bob (s : Finset ℕ)
      (canMove : ∃ i, LegalMove s i)
      (continuation : ∀ i, LegalMove s i → CanEnsure k true (play s i)) :
      CanEnsure k false s

noncomputable abbrev answer : ℕ := 290

theorem statement :
    IsGreatest {k : ℕ | CanEnsure k true (Finset.range 2022)} answer := by
  sorry

-- @@nonvac
example : True := trivial

end PA
