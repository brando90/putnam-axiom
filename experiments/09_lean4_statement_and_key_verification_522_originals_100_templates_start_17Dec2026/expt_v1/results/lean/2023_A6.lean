import Mathlib
open scoped BigOperators

namespace PA

-- @@core

-- Arguments: moves remaining, next turn, unused numbers, fixed-point count.
-- Alice moves on odd turns; Bob moves on even turns.
def CanForce (goal : Fin 2) : ℕ → ℕ → Finset ℕ → ℕ → Prop
  | 0, _, _, fixed => fixed % 2 = goal.val
  | moves + 1, turn, unused, fixed =>
      if turn % 2 = 1 then
        ∀ x ∈ unused,
          CanForce goal moves (turn + 1) (unused.erase x)
            (fixed + if x = turn then 1 else 0)
      else
        ∃ x ∈ unused,
          CanForce goal moves (turn + 1) (unused.erase x)
            (fixed + if x = turn then 1 else 0)

-- Bob chooses the goal before play: 0 means even and 1 means odd.
def BobWins (q : ℕ) : Prop :=
  ∃ goal : Fin 2, CanForce goal q 1 (Finset.Icc 1 q) 0

noncomputable def winningSizes (n : ℕ) : Finset ℕ := by
  classical
  exact (Finset.Icc 1 n).filter BobWins

noncomputable abbrev answer (n : ℕ) : ℕ := (n ^ 2 + n) / 2

theorem statement (n : ℕ) (hn : 1 ≤ n) :
    (∑ q ∈ winningSizes n, q) = answer n := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 ≤ n := by
  exact ⟨1, le_rfl⟩

end PA
