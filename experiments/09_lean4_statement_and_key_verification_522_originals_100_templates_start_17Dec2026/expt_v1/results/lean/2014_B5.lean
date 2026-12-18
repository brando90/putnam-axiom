import Mathlib

namespace PA

-- @@core
abbrev GameGroup (n p : ℕ) :=
  (Matrix (Fin n) (Fin n) (ZMod p))ˣ

-- A position is winning exactly when a legal move leaves a losing position.
def WinningPosition {G : Type*} [Mul G] : ℕ → List G → Prop
  | 0, _ => False
  | fuel + 1, played =>
      ∃ g : G, g ∉ played ∧
        (∀ h ∈ played, g * h = h * g) ∧
        ¬ WinningPosition fuel (g :: played)

-- For prime p, the group's cardinality bounds the total number of moves.
def PatnissWins (n p : ℕ) : Prop :=
  WinningPosition (Nat.card (GameGroup n p)) ([] : List (GameGroup n p))

noncomputable abbrev answer : ℕ := 6

theorem statement :
    ∀ n : ℕ, 0 < n →
      ∃ a b : ℕ,
        IsLeast {p : ℕ | Nat.Prime p ∧ PatnissWins n p} a ∧
        IsLeast {p : ℕ | Nat.Prime p ∧ ¬ PatnissWins n p} b ∧
        a * b = answer := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by decide⟩

end PA
