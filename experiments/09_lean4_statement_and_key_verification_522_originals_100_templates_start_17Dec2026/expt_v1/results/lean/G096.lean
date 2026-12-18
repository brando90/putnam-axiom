import Mathlib
open Classical

namespace PA

-- @@core
/-- Number of turns `k` (1-based) on which the number `k` was chosen. -/
def fixedCount (l : List ℕ) : ℕ :=
  ((List.range l.length).filter (fun i => l[i]? = some (i + 1))).length

/-- `BobWinsFrom q goal m l`: from the position where the numbers in `l` have been chosen
(in order, `l.length` turns played) and `m` turns remain, Bob (with declared parity `goal`,
0 = even, 1 = odd) can force a win. Alice moves on odd turns (when `l.length` is even). -/
def BobWinsFrom (q goal : ℕ) : ℕ → List ℕ → Prop
  | 0, l => fixedCount l % 2 = goal
  | m + 1, l =>
    if l.length % 2 = 0 then
      ∀ a ∈ Finset.Icc 1 q, a ∉ l → BobWinsFrom q goal m (l ++ [a])
    else
      ∃ b ∈ Finset.Icc 1 q, b ∉ l ∧ BobWinsFrom q goal m (l ++ [b])

/-- Bob has a winning strategy in the game played with the integers `1..q`. -/
def BobHasWin (q : ℕ) : Prop :=
  ∃ goal ∈ ({0, 1} : Finset ℕ), BobWinsFrom q goal q []

def Dom (n : ℕ) : Prop := 1 ≤ n

noncomputable abbrev answer (n : ℕ) : ℚ := ((n : ℚ) ^ 2 + n) / 2

theorem statement (n : ℕ) (h : Dom n) :
    ((∑ q ∈ (Finset.Icc 1 n).filter (fun q => BobHasWin q), q : ℕ) : ℚ) = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, Dom n := ⟨1, le_refl 1⟩

end PA
