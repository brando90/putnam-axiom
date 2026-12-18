import Mathlib

namespace PA

-- @@core
-- Coordinates are shifted down by one in each direction.
abbrev Point (n : ℕ) := Fin n × Fin 3

def UnitAdjacent {n : ℕ} (p q : Point n) : Prop :=
  (p.2 = q.2 ∧ (p.1.val + 1 = q.1.val ∨ q.1.val + 1 = p.1.val)) ∨
  (p.1 = q.1 ∧ (p.2.val + 1 = q.2.val ∨ q.2.val + 1 = p.2.val))

def IsRookTour (n : ℕ) (p : Fin (3 * n) → Point n) : Prop :=
  Function.Bijective p ∧
  (∀ i : Fin (3 * n), i.val = 0 →
    (p i).1.val = 0 ∧ (p i).2.val = 0) ∧
  (∀ i : Fin (3 * n), i.val + 1 = 3 * n →
    (p i).1.val + 1 = n ∧ (p i).2.val = 0) ∧
  (∀ i j : Fin (3 * n), i.val + 1 = j.val →
    UnitAdjacent (p i) (p j))

noncomputable abbrev answer (n : ℕ) : ℕ := 2 ^ (n - 2)

-- Qualification explicitly imposed by the stored solution.
theorem statement (n : ℕ) (hn : 2 ≤ n) :
    Nat.card {p : Fin (3 * n) → Point n // IsRookTour n p} =
      answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 2 ≤ n := by
  exact ⟨2, le_rfl⟩

end PA
