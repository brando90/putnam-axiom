import Mathlib

namespace PA

-- @@core
/-- Spaces are numbered `1..n`; a position is the finset of occupied spaces. -/
def leftFill (n : ℕ) (p : Finset ℕ) (s : ℕ) : Finset ℕ :=
  let E := (Finset.Ico 1 s).filter (fun t => t ∉ p)
  if h : E.Nonempty then {E.max' h} else ∅

def rightFill (n : ℕ) (p : Finset ℕ) (s : ℕ) : Finset ℕ :=
  let E := (Finset.Ioc s n).filter (fun t => t ∉ p)
  if h : E.Nonempty then {E.min' h} else ∅

/-- One move from position `p` to position `q` (ignoring the repetition rule). -/
def Move (n : ℕ) (p q : Finset ℕ) : Prop :=
  (∃ s ∈ Finset.Icc 1 n, s ∉ p ∧ q = insert s p) ∨
  (∃ s ∈ p, q = (p.erase s) ∪ leftFill n p s ∪ rightFill n p s)

/-- `h` is the game history, most recent position first. A move to `q` is legal
iff it is a `Move` from the current position and `q` has not occurred before. -/
def Legal (n : ℕ) (h : List (Finset ℕ)) (q : Finset ℕ) : Prop :=
  ∃ p, h.head? = some p ∧ Move n p q ∧ q ∉ h

mutual
/-- The player to move (with history `h`) has a winning strategy. -/
inductive Win (n : ℕ) : List (Finset ℕ) → Prop
  | mk (h : List (Finset ℕ)) (q : Finset ℕ) : Legal n h q → Lose n (q :: h) → Win n h
/-- The player to move (with history `h`) loses against optimal play
(every legal move, possibly none, leads to a win for the opponent). -/
inductive Lose (n : ℕ) : List (Finset ℕ) → Prop
  | mk (h : List (Finset ℕ)) : (∀ q, Legal n h q → Win n (q :: h)) → Lose n h
end

/-- All template parameters (`n`, `s`) are rename-only letters. -/
def Dom : Prop := True

noncomputable abbrev answer (n : ℕ) : ℕ := (n + 1) / 2

/-- On an empty board Alice's only possible moves are placements; the winning
first moves are exactly placing a stone at space `answer n`. -/
theorem statement (hD : Dom) :
    ∀ n : ℕ, Odd n → 1 ≤ n →
      {s : ℕ | Legal n [∅] {s} ∧ Lose n [{s}, ∅]} = {answer n} ∧
      (∀ q, Legal n [∅] q → ∃ s ∈ Finset.Icc 1 n, q = {s}) := by
  sorry

-- @@nonvac
theorem nonvacuity : Dom ∧ ∃ n : ℕ, Odd n ∧ 1 ≤ n :=
  ⟨trivial, 1, ⟨0, by norm_num⟩, le_refl _⟩

end PA
