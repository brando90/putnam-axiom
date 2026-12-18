import Mathlib

namespace PA

-- @@core
/-- An ordering of `1, …, n` is encoded as a bijection `σ : Fin n ≃ Fin n`, where position `i`
holds the integer `(σ i).val + 1`. The condition: every entry except the first differs by 1
from some entry to its left. -/
def Good (n : ℕ) (σ : Equiv.Perm (Fin n)) : Prop :=
  ∀ i : Fin n, i.val ≠ 0 →
    ∃ j : Fin n, j < i ∧ ((σ j).val + 1 = (σ i).val ∨ (σ i).val + 1 = (σ j).val)

noncomputable abbrev answer : ℕ → ℕ := fun n => 2 ^ (n - 1)

theorem statement (n : ℕ) (hn : 0 < n) :
    Nat.card {σ : Equiv.Perm (Fin n) // Good n σ} = answer n := by sorry

-- @@nonvac
theorem nonvacuity : ∃ n : ℕ, 0 < n := ⟨1, Nat.one_pos⟩

end PA
