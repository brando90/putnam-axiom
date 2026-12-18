import Mathlib

namespace PA

-- @@core

-- Positive holdings in circular order, starting with the next player to act.
-- A singleton is terminal; removing the head represents that player leaving.
def pass (p : ℕ) : List ℕ → List ℕ
  | a :: b :: rest =>
      if p ≤ a then
        if a = p then (b + p) :: rest
        else (b + p) :: (rest ++ [a - p])
      else a :: b :: rest
  | s => s

def play (n : ℕ) : ℕ → List ℕ
  | 0 => List.replicate n 1
  | t + 1 => pass (if t % 2 = 0 then 1 else 2) (play n t)

-- Read the opening pass to player 2 as requiring at least two players.
def Wins (n : ℕ) : Prop :=
  2 ≤ n ∧ ∃ t : ℕ, play n t = [n]

noncomputable def firstTwenty : Set ℕ :=
  {n | Wins n ∧ Set.ncard {m : ℕ | Wins m ∧ m < n} < 20}

noncomputable abbrev answer : ℕ := 3098

theorem statement :
    firstTwenty.Finite ∧
    firstTwenty.ncard = 20 ∧
    (∑ᶠ n : firstTwenty, (n : ℕ)) = answer := by
  sorry

-- @@nonvac

example : True := trivial

theorem nonvacuity : ∃ n : ℕ, Wins n := by
  refine ⟨2, by decide, 1, ?_⟩
  rfl

end PA
