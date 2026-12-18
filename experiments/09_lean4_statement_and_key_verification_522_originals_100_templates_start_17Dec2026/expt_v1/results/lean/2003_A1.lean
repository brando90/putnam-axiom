import Mathlib

namespace PA

-- @@core
noncomputable abbrev answer : ℕ → ℕ := fun n => n

def admissible (n : ℕ) (a : List ℕ) : Prop :=
  a ≠ [] ∧
  (∀ x ∈ a, 0 < x) ∧
  a.Pairwise (fun x y => x ≤ y) ∧
  (∀ x ∈ a, ∀ y ∈ a, x ≤ y + 1) ∧
  a.sum = n

theorem statement (n : ℕ) (hn : 0 < n) :
    Set.Finite {a : List ℕ | admissible n a} ∧
    Nat.card {a : List ℕ // admissible n a} = answer n := by
  sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := by
  exact ⟨1, by decide⟩

end PA
