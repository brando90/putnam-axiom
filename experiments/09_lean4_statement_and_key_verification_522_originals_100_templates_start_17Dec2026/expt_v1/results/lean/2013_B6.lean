import Mathlib

namespace PA

-- @@core

/-- Nearest empty space strictly left of `s` (spaces numbered `1..n`), as a singleton or `∅`. -/
noncomputable def leftStone (S : Finset ℕ) (s : ℕ) : Finset ℕ :=
  let E := (Finset.Icc 1 (s - 1)).filter (fun t => t ∉ S)
  if h : E.Nonempty then {E.max' h} else ∅

/-- Nearest empty space strictly right of `s`, as a singleton or `∅`. -/
noncomputable def rightStone (n : ℕ) (S : Finset ℕ) (s : ℕ) : Finset ℕ :=
  let E := (Finset.Icc (s + 1) n).filter (fun t => t ∉ S)
  if h : E.Nonempty then {E.min' h} else ∅

/-- One move from position `S` (set of occupied spaces) to position `T`. -/
def Move (n : ℕ) (S T : Finset ℕ) : Prop :=
  (∃ s ∈ Finset.Icc 1 n, s ∉ S ∧ T = insert s S) ∨
  (∃ s ∈ S, T = (S.erase s) ∪ leftStone S s ∪ rightStone n S s)

/- Game positions with history (head = current position). `Win` : the player to move
wins with optimal play; `Lose` : the player to move loses. Moves to previously occurring
positions are forbidden. The game is finite, so the inductive definitions are exact. -/
mutual
inductive Win (n : ℕ) : List (Finset ℕ) → Prop
  | intro (S : Finset ℕ) (h : List (Finset ℕ)) (T : Finset ℕ) :
      Move n S T → T ∉ S :: h → Lose n (T :: S :: h) → Win n (S :: h)
inductive Lose (n : ℕ) : List (Finset ℕ) → Prop
  | intro (S : Finset ℕ) (h : List (Finset ℕ)) :
      (∀ T, Move n S T → T ∉ S :: h → Win n (T :: S :: h)) → Lose n (S :: h)
end

noncomputable abbrev answer (n : ℕ) : ℕ := (n + 1) / 2

/-- Alice's first move to `T` is optimal (leaves Bob in a lost position) iff it is placing a
stone in space `(n+1)/2`. -/
theorem statement (n : ℕ) (hn1 : 1 ≤ n) (hodd : Odd n) :
    ∀ T, Move n ∅ T → (Lose n [T, ∅] ↔ T = {answer n}) := by
  sorry

-- @@nonvac

theorem nonvacuity : ∃ n : ℕ, 1 ≤ n ∧ Odd n ∧ ∃ T, Move n ∅ T := by
  refine ⟨1, le_refl _, ⟨0, rfl⟩, {1}, Or.inl ⟨1, by simp, by simp, by simp⟩⟩

end PA
